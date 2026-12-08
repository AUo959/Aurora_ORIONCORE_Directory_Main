#!/usr/bin/env python3
"""
runtime.py — minimal host-agnostic runner for a 7-file agent capsule.

Goals:
- zero non-stdlib deps (CNS spec stored as JSON inside cns.yaml; JSON is valid YAML 1.2)
- validate integrity via manifest.json (SHA-256)
- compile a prompt-pack (system + user) for any LLM host
- optionally update state.bin with bounded drift

Usage:
  python runtime.py validate
  python runtime.py compile --query "..." [--topk 6]
  python runtime.py state --show
  python runtime.py state --nudge mood:+0.1
"""
from __future__ import annotations

import argparse, json, hashlib, os, sys
from typing import Dict, Any, List, Tuple

CAPSULE_FILES = [
  "identity.json",
  "traits.json",
  "knowledge.jsonl",
  "cns.yaml",
  "state.bin",
  "manifest.json",
  "runtime.py",
]

def sha256_bytes(b: bytes) -> str:
    h = hashlib.sha256()
    h.update(b)
    return h.hexdigest()

def sha256_file(path: str) -> str:
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1024 * 1024), b""):
            h.update(chunk)
    return h.hexdigest()

def load_json(path: str) -> Any:
    with open(path, "r", encoding="utf-8") as f:
        return json.load(f)

def load_jsonl(path: str) -> List[Dict[str, Any]]:
    out = []
    with open(path, "r", encoding="utf-8") as f:
        for line in f:
            line = line.strip()
            if not line:
                continue
            out.append(json.loads(line))
    return out

def load_state_vec(path: str, dims: int) -> List[float]:
    # float16 decoding without numpy: use Python's half-float via struct? not in stdlib.
    # So we store float16 but decode via int->float using a small converter.
    # This is enough for the 4 axes we expose.
    import struct
    with open(path, "rb") as f:
        raw = f.read()
    if len(raw) != dims * 2:
        raise ValueError(f"state.bin length mismatch: expected {dims*2} bytes, got {len(raw)}")

    def half_to_float(h: int) -> float:
        s = (h >> 15) & 0x0001
        e = (h >> 10) & 0x001F
        f = h & 0x03FF
        if e == 0:
            if f == 0:
                return -0.0 if s else 0.0
            # subnormal
            return ((-1)**s) * (f / 2**10) * 2**(-14)
        if e == 31:
            if f == 0:
                return float("-inf") if s else float("inf")
            return float("nan")
        return ((-1)**s) * (1 + f / 2**10) * 2**(e - 15)

    vec = []
    for i in range(0, len(raw), 2):
        (h,) = struct.unpack("<H", raw[i:i+2])
        vec.append(float(half_to_float(h)))
    return vec

def float_to_half_bits(x: float) -> int:
    # minimal float -> float16 bits converter (no numpy).
    # Based on IEEE 754 conversion; adequate for bounded small values.
    import math
    if math.isnan(x):
        return 0x7E00
    if math.isinf(x):
        return 0xFC00 if x < 0 else 0x7C00
    s = 1 if math.copysign(1.0, x) < 0 else 0
    x = abs(x)
    if x == 0.0:
        return s << 15
    # frexp: x = m * 2**e, m in [0.5, 1)
    m, e = math.frexp(x)
    # normalize to [1,2)
    m *= 2
    e -= 1
    # float16 exponent bias 15
    exp = e + 15
    if exp <= 0:
        # subnormal
        # value = f * 2**(-24) approx
        f = int(round(x / 2**(-24)))
        f = min(f, 0x03FF)
        return (s << 15) | f
    if exp >= 31:
        return (s << 15) | 0x7C00
    frac = int(round((m - 1.0) * (2**10)))
    if frac == 1024:
        # rounding overflow
        exp += 1
        frac = 0
        if exp >= 31:
            return (s << 15) | 0x7C00
    return (s << 15) | (exp << 10) | (frac & 0x03FF)

def save_state_vec(path: str, vec: List[float]) -> None:
    import struct
    bits = [float_to_half_bits(v) for v in vec]
    raw = b"".join(struct.pack("<H", b) for b in bits)
    with open(path, "wb") as f:
        f.write(raw)

def summarize_state(cns: Dict[str, Any], vec: List[float]) -> Dict[str, float]:
    # expose canonical axes
    mood = max(-1.0, min(1.0, vec[0]))
    arousal = max(0.0, min(1.0, vec[1]))
    novelty = max(0.0, min(1.0, vec[2]))
    certainty = max(0.0, min(1.0, vec[3]))
    return {"mood": mood, "arousal": arousal, "novelty_seek": novelty, "certainty_bias": certainty}

def validate_capsule(root: str) -> Tuple[bool, List[str]]:
    msgs: List[str] = []
    for f in CAPSULE_FILES:
        p = os.path.join(root, f)
        if not os.path.exists(p):
            msgs.append(f"missing required file: {f}")
    if msgs:
        return False, msgs

    manifest = load_json(os.path.join(root, "manifest.json"))
    files = manifest.get("files", {})
    # manifest.json is treated as the trust root (its own hash is provided by the outer bundle manifest).
    expected = set(CAPSULE_FILES) - {"manifest.json"}
    covered = set(files.keys())
    if expected != covered:
        msgs.append(f"manifest file set mismatch: expected {sorted(expected)}, got {sorted(covered)}")

    for rel, meta in files.items():
        p = os.path.join(root, rel)
        got = sha256_file(p)
        exp = meta.get("sha256")
        if got != exp:
            msgs.append(f"hash mismatch: {rel}: expected {exp}, got {got}")

    ok = len(msgs) == 0
    if ok:
        msgs.append("validate: PASS")
    return ok, msgs

def retrieve_kb(kb: List[Dict[str, Any]], query: str, top_k: int) -> List[Dict[str, Any]]:
    # very cheap retrieval: overlap between query tokens and tags/text tokens
    q = query.lower()
    qtoks = set(t for t in "".join(ch if ch.isalnum() else " " for ch in q).split() if t)
    scored = []
    for item in kb:
        tags = set((item.get("tags") or []))
        text = (item.get("text") or "").lower()
        score = 0
        for t in tags:
            if t in qtoks:
                score += 3
        for t in list(qtoks)[:25]:
            if t and t in text:
                score += 1
        if score > 0:
            scored.append((score, item))
    scored.sort(key=lambda x: (-x[0], x[1].get("id","")))
    return [it for _, it in scored[:top_k]]

def compile_prompt(root: str, query: str, top_k: int) -> Dict[str, Any]:
    identity = load_json(os.path.join(root, "identity.json"))
    traits = load_json(os.path.join(root, "traits.json"))
    kb = load_jsonl(os.path.join(root, "knowledge.jsonl"))
    cns = load_json(os.path.join(root, "cns.yaml"))  # JSON stored in YAML file
    dims = int(cns["state_vector"]["dims"])
    vec = load_state_vec(os.path.join(root, "state.bin"), dims)
    st = summarize_state(cns, vec)

    hits = retrieve_kb(kb, query, top_k=top_k)
    knowledge_block = "\n".join(f"- ({h['id']}) {h['text']}" for h in hits) if hits else "- (none)"
    working_memory_block = "- (none; this prototype keeps working memory ephemeral)"

    system = cns["prompt_assembly"]["system_template"].format(
        display_name=identity["display_name"],
        identity_json=json.dumps(identity, ensure_ascii=False),
        traits_json=json.dumps(traits, ensure_ascii=False),
        mood=st["mood"],
        arousal=st["arousal"],
        novelty_seek=st["novelty_seek"],
        certainty_bias=st["certainty_bias"],
        knowledge_block=knowledge_block,
        working_memory_block=working_memory_block,
    )
    user = cns["prompt_assembly"]["user_template"].format(user_input=query)

    return {
        "capsule_id": identity["capsule_id"],
        "system": system,
        "user": user,
        "tool_policy": cns.get("tool_policy", {}),
        "state_summary": st,
        "retrieved_kb_ids": [h["id"] for h in hits],
    }

def apply_nudge(vec: List[float], nudge: str) -> List[float]:
    # nudge format: "<axis>:+0.1" where axis in {mood, arousal, novelty, certainty}
    axis_map = {"mood":0, "arousal":1, "novelty":2, "certainty":3}
    if ":" not in nudge:
        raise ValueError("nudge must look like axis:+0.1")
    axis, delta_s = nudge.split(":", 1)
    axis = axis.strip().lower()
    if axis not in axis_map:
        raise ValueError(f"unknown axis {axis}; use {sorted(axis_map)}")
    delta = float(delta_s)
    i = axis_map[axis]
    vec[i] = vec[i] + delta
    # clip
    if i == 0:
        vec[i] = max(-1.0, min(1.0, vec[i]))
    else:
        vec[i] = max(0.0, min(1.0, vec[i]))
    return vec

def main() -> int:
    ap = argparse.ArgumentParser()
    ap.add_argument("cmd", choices=["validate", "compile", "state"])
    ap.add_argument("--root", default=os.path.dirname(os.path.abspath(__file__)))
    ap.add_argument("--query", default="")
    ap.add_argument("--topk", type=int, default=6)
    ap.add_argument("--show", action="store_true")
    ap.add_argument("--nudge", default="")
    args = ap.parse_args()

    root = args.root

    if args.cmd == "validate":
        ok, msgs = validate_capsule(root)
        for m in msgs:
            print(m)
        return 0 if ok else 2

    if args.cmd == "compile":
        if not args.query:
            print("compile requires --query")
            return 2
        ok, msgs = validate_capsule(root)
        if not ok:
            for m in msgs:
                print(m, file=sys.stderr)
            return 2
        pack = compile_prompt(root, args.query, args.topk)
        print(json.dumps(pack, indent=2, ensure_ascii=False))
        return 0

    if args.cmd == "state":
        cns = load_json(os.path.join(root, "cns.yaml"))
        dims = int(cns["state_vector"]["dims"])
        vec = load_state_vec(os.path.join(root, "state.bin"), dims)
        if args.nudge:
            vec = apply_nudge(vec, args.nudge)
            save_state_vec(os.path.join(root, "state.bin"), vec)
        st = summarize_state(cns, vec)
        print(json.dumps(st, indent=2, ensure_ascii=False))
        return 0

    return 0

if __name__ == "__main__":
    raise SystemExit(main())
