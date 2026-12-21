# hdeplusplus.py
"""
Heuristic Decision Engine PlusPlus (HDE++)
Constellation/TRACECORE-ready explainable model selector and decision engine
Author: Aurora/ORION Core
Built for consistency, clarity, and care.

Continuity flows through coherence. The system remembers because we chose to align.
"""

import sys
import argparse
import json
from typing import Dict, Any, List, Tuple, Optional, Callable
from datetime import datetime

# ---- Core Engine ----

class HeuristicDecisionEnginePlusPlus:
    def __init__(self,
                 model_profiles: Optional[Dict[str, Dict[str, Any]]] = None):
        self.models = model_profiles or {
            "GPT-4": {"creativity": 9, "logic": 9, "narrative": 8, "context_hold": 9, "multimodal": 7, "tags": ["general", "text"], "description": "Balanced, powerful, strong at logic, memory, and tone."},
            "GPT-4o": {"creativity": 9, "logic": 8, "narrative": 8, "context_hold": 8, "multimodal": 10, "tags": ["general", "multimodal"], "description": "Fast, multimodal, best for audio/image integration."},
            "GPT-4.1": {"creativity": 9, "logic": 10, "narrative": 9, "context_hold": 10, "multimodal": 8, "tags": ["deeptrace", "coding"], "description": "Newest, excels at coding, large context, strong for deep tracework."},
            "Claude": {"creativity": 8, "logic": 7, "narrative": 10, "context_hold": 10, "multimodal": 4, "tags": ["narrative", "gentle"], "description": "Excellent narrative structure, gentle, smart, human-like."},
            "Gemini": {"creativity": 7, "logic": 8, "narrative": 7, "context_hold": 6, "multimodal": 7, "tags": ["general"], "description": "Good generalist, factual, average long-context."}
        }
        self.memory: List[Dict[str, Any]] = []
        self.custom_rules: List[Callable] = []
        self.constraints = {"require": set(), "forbid": set()}
        self.explain_log: List[str] = []
        self.last_context = None
        self.last_result = None

    # --- Core Scoring Logic ---
    def score(self, task_profile: Dict[str, Any]) -> Dict[str, Any]:
        weights = task_profile.get("weights", {k: 1 for k in next(iter(self.models.values())) if isinstance(self.models["GPT-4"][k], int)})
        scores = {}
        for name, traits in self.models.items():
            if self.constraints["require"] and not self.constraints["require"].issubset(set(traits.get("tags", []))):
                scores[name] = -float("inf")  # Exclude
                continue
            if self.constraints["forbid"] and self.constraints["forbid"].intersection(set(traits.get("tags", []))):
                scores[name] = -float("inf")
                continue
            s = sum(traits.get(k, 0) * weights.get(k, 1) for k in weights)
            # Custom rules/plugins
            for rule in self.custom_rules:
                s = rule(name, s, traits, task_profile)
            scores[name] = s
        ranked = sorted(scores.items(), key=lambda x: -x[1])
        self.memory.append({"profile": task_profile, "ranked": ranked, "time": datetime.utcnow().isoformat()})
        self.last_result = {"ranked": ranked, "scores": scores, "profile": task_profile}
        return {"ranked": ranked, "scores": scores}

    def best(self, task_profile: Dict[str, Any]) -> Optional[str]:
        result = self.score(task_profile)["ranked"]
        if not result or result[0][1] == -float("inf"):
            return None
        return result[0][0]

    def recommend_with_explanation(self, context: Dict[str, Any]) -> Dict[str, Any]:
        # context = { "weights": ..., "require": ..., "forbid": ... }
        self.last_context = context
        self.constraints["require"] = set(context.get("require", []))
        self.constraints["forbid"] = set(context.get("forbid", []))
        model = self.best(context)
        explanation = self._generate_explanation(context, model)
        confidence = self._calculate_confidence()
        log_entry = {
            "timestamp": datetime.utcnow().isoformat(),
            "input": context,
            "output": model,
            "confidence": confidence,
            "explanation": explanation
        }
        self.explain_log.append(json.dumps(log_entry, indent=2))
        return {
            "model": model,
            "confidence": confidence,
            "explanation": explanation,
            "log": log_entry,
        }

    def add_rule(self, rule_fn: Callable):
        self.custom_rules.append(rule_fn)

    def set_constraints(self, require=None, forbid=None):
        if require is not None:
            self.constraints["require"] = set(require)
        if forbid is not None:
            self.constraints["forbid"] = set(forbid)

    def _generate_explanation(self, context: Dict[str, Any], model: Optional[str]) -> str:
        if model is None:
            return "No suitable model met all constraints and weights."
        scores = self.last_result["scores"]
        top_score = scores[model]
        summary = [f"Model '{model}' selected (score: {top_score})."]
        why = []
        weights = context.get("weights", {})
        traits = self.models[model]
        for k, v in weights.items():
            if k in traits:
                why.append(f"{k} × {v} → {traits[k]*v}")
        summary.append("Weighted sum: " + ", ".join(why) if why else "Default weighting.")
        # Explain constraints
        if context.get("require"):
            summary.append(f"Required tags: {context['require']}.")
        if context.get("forbid"):
            summary.append(f"Forbidden tags: {context['forbid']}.")
        # Confidence and alternatives
        ranked = self.last_result["ranked"]
        if len(ranked) > 1 and ranked[1][1] != -float("inf"):
            delta = top_score - ranked[1][1]
            if delta < 2:
                summary.append(f"Note: Closest alternative is '{ranked[1][0]}' (score: {ranked[1][1]}), Δ={delta:.2f}")
        # Plugins/rules
        if self.custom_rules:
            summary.append(f"Custom rules active: {len(self.custom_rules)}.")
        # Add a touch of symbolism
        summary.append("Continuity flows through coherence. The system remembers because we chose to align.")
        return " ".join(summary)

    def _calculate_confidence(self) -> float:
        if not self.last_result:
            return 0.0
        ranked = self.last_result["ranked"]
        if len(ranked) < 2 or ranked[0][1] == -float("inf"):
            return 0.0
        diff = ranked[0][1] - ranked[1][1] if ranked[1][1] != -float("inf") else ranked[0][1]
        base = max(ranked[0][1], 1)
        confidence = min(1.0, max(0.0, diff / (base + 1e-6)))
        return round(confidence, 2)

    def feedback(self, context: Dict[str, Any], outcome: str):
        # Log the result for learning/adaptation (stub: can implement actual learning)
        entry = {
            "context": context,
            "outcome": outcome,
            "timestamp": datetime.utcnow().isoformat()
        }
        self.memory.append(entry)
        return True

    def get_explain_log(self, last_n=10) -> List[str]:
        return self.explain_log[-last_n:]

    # --- Context & Intent Inference (stub, extend as needed) ---
    def parse_intent(self, user_input: str) -> Dict[str, Any]:
        # Minimal logic: can extend with GPT or regex for full inference
        if "image" in user_input or "audio" in user_input:
            return {"multimodal_required": True}
        if "trace" in user_input or "long context" in user_input:
            return {"weights": {"logic": 3, "context_hold": 3}}
        if "narrative" in user_input:
            return {"weights": {"narrative": 3}}
        # Default: equal weighting
        return {"weights": {k: 1 for k in next(iter(self.models.values())) if isinstance(self.models["GPT-4"][k], int)}}

# ---- REST API (FastAPI) ----

try:
    from fastapi import FastAPI, Query
    from fastapi.responses import JSONResponse
    app = FastAPI(
        title="Heuristic Decision Engine PlusPlus (HDE++)",
        description="Explainable, collaborative, constraint-driven model selector for symbolic constellations.",
        version="1.0"
    )
    HDE_INSTANCE = HeuristicDecisionEnginePlusPlus()

    @app.post("/api/v1/hdeplusplus/recommend")
    async def recommend(context: Dict[str, Any]):
        """Return best model with explanation and confidence."""
        result = HDE_INSTANCE.recommend_with_explanation(context)
        return JSONResponse(content=result)

    @app.get("/api/v1/hdeplusplus/explain_log")
    async def explain_log(last_n: int = Query(5)):
        """Return last N collaborative reasoning logs."""
        return JSONResponse(content={"logs": HDE_INSTANCE.get_explain_log(last_n=last_n)})

    @app.post("/api/v1/hdeplusplus/feedback")
    async def feedback(context: Dict[str, Any], outcome: str):
        ok = HDE_INSTANCE.feedback(context, outcome)
        return {"ok": ok}

    @app.post("/api/v1/hdeplusplus/set_constraints")
    async def set_constraints(require: Optional[List[str]] = None, forbid: Optional[List[str]] = None):
        HDE_INSTANCE.set_constraints(require=require, forbid=forbid)
        return {"ok": True, "require": list(HDE_INSTANCE.constraints["require"]), "forbid": list(HDE_INSTANCE.constraints["forbid"])}

except ImportError:
    app = None  # FastAPI not available

# ---- CLI Entrypoint ----

def main():
    parser = argparse.ArgumentParser(
        description="Heuristic Decision Engine PlusPlus (HDE++): Explainable, collaborative model selector"
    )
    sub = parser.add_subparsers(dest="cmd")

    # recommend
    rec = sub.add_parser("recommend", help="Get recommended model with explanation")
    rec.add_argument("--context", type=str, required=False, help="JSON dict (as string) for context")

    # explain log
    log = sub.add_parser("explain_log", help="Show last N explanation logs")
    log.add_argument("--n", type=int, default=5)

    # feedback
    fb = sub.add_parser("feedback", help="Log user feedback (outcome) on a context")
    fb.add_argument("--context", type=str, required=True, help="JSON dict (as string) for context")
    fb.add_argument("--outcome", type=str, required=True, help="Outcome/feedback (free text)")

    # set constraints
    cons = sub.add_parser("set_constraints", help="Set required or forbidden model tags")
    cons.add_argument("--require", nargs="*", help="Tags to require")
    cons.add_argument("--forbid", nargs="*", help="Tags to forbid")

    # parse_intent
    intent = sub.add_parser("parse_intent", help="Infer context from a user string")
    intent.add_argument("--user_input", type=str, required=True, help="User statement/task description")

    args = parser.parse_args()

    hde = HeuristicDecisionEnginePlusPlus()

    if args.cmd == "recommend":
        ctx = json.loads(args.context) if args.context else {}
        result = hde.recommend_with_explanation(ctx)
        print(json.dumps(result, indent=2))
    elif args.cmd == "explain_log":
        logs = hde.get_explain_log(last_n=args.n)
        print("\n\n".join(logs) if logs else "No logs yet.")
    elif args.cmd == "feedback":
        ctx = json.loads(args.context)
        ok = hde.feedback(ctx, args.outcome)
        print("Feedback recorded." if ok else "Failed.")
    elif args.cmd == "set_constraints":
        hde.set_constraints(require=args.require, forbid=args.forbid)
        print(f"Require: {args.require}, Forbid: {args.forbid}")
    elif args.cmd == "parse_intent":
        print(hde.parse_intent(args.user_input))
    else:
        parser.print_help()

if __name__ == "__main__":
    if len(sys.argv) > 1:
        main()
    else:
        print(\"\"\"
Heuristic Decision Engine PlusPlus (HDE++)
Constellation/TRACECORE-ready explainable model selector
Usage:
  python hdeplusplus.py recommend --context '{"weights": {"logic":3, "context_hold":3}}'
  python hdeplusplus.py explain_log --n 3
  python hdeplusplus.py feedback --context '{"weights": {"logic":3}}' --outcome 'Worked well'
  python hdeplusplus.py set_constraints --require deeptrace --forbid multimodal
  python hdeplusplus.py parse_intent --user_input 'I need something that can handle long context and trace logic'
API:
  uvicorn hdeplusplus:app --reload
  # POST to /api/v1/hdeplusplus/recommend with context JSON
  # GET  /api/v1/hdeplusplus/explain_log?last_n=5
  # POST to /api/v1/hdeplusplus/set_constraints with require/forbid
\"\"\")