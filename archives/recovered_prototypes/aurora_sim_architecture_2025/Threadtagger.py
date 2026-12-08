import re
import json
from typing import Dict, List, Tuple

# ------------------------------------------------------------------
# Configurable constants (priority thresholds / fallback settings)
# ------------------------------------------------------------------
PRIORITY_THRESHOLDS = {"high": 3, "medium": 1}  # >3, >1 keyword matches
DEFAULT_RESULT = {
    "folder": "Unsorted",
    "priority": "low",
    "reason": "No content or keywords matched"
}

# ------------------------------------------------------------------
# Symbolic categories and (pre-lower-cased) keyword lists
# ------------------------------------------------------------------
PROJECT_CATEGORIES: Dict[str, List[str]] = {
    "SymbolicOps": ["threadcore", "symbolic", "anchor", "drift", "vector", "reflect", "seal"],
    "GitOps": ["github", "commit", "repo", "branch", "merge", "pr"],
    "SiteBuilder": ["html", "css", "website", "page", "image", "lafinca"],
    "SecurityCore": ["encryption", "key", "decrypt", "auth", "secure", "session"],
    "DataFlow": ["vector index", "dataset", "cloudsync", "memory", "export"],
    "RitualUX": ["ritual", "arch", "scroll", "map", "invocation", "resilience"],
    "AutomationEngine": ["bot", "agent", "automation", "api", "workflow", "routine"],
    "Diagnostics": ["error", "bug", "trace", "status", "log", "issue"]
}


def _word_boundary_search(text: str, keyword: str) -> bool:
    """True if keyword appears as a whole word (case-insensitive)."""
    return re.search(rf"\b{re.escape(keyword)}\b", text) is not None


def tag_thread_context(content: str) -> Dict[str, str]:
    """Return folder, priority, and reason based on keyword matches."""
    # -------- guard clause for empty / non-string ----------
    if not isinstance(content, str) or not content.strip():
        return DEFAULT_RESULT.copy()

    content_lower = content.lower()
    scores: Dict[str, int] = {cat: 0 for cat in PROJECT_CATEGORIES}

    # -------- tally keyword hits using word-boundary search ----------
    for category, keywords in PROJECT_CATEGORIES.items():
        for kw in keywords:
            if _word_boundary_search(content_lower, kw):
                scores[category] += 1

    # -------- identify top categories (handle ties) ----------
    max_score = max(scores.values())
    if max_score == 0:
        return DEFAULT_RESULT.copy()

    tied_cats = [cat for cat, sc in scores.items() if sc == max_score]
    chosen_cat = sorted(tied_cats)[0]  # simple alpha tie-breaker

    # -------- assign priority ----------
    if max_score >= PRIORITY_THRESHOLDS["high"]:
        priority = "high"
    elif max_score >= PRIORITY_THRESHOLDS["medium"]:
        priority = "medium"
    else:
        priority = "low"

    return {
        "folder": chosen_cat,
        "priority": priority,
        "reason": f"Matched {max_score} keyword(s) for category '{chosen_cat}'"
    }


# Example interactive use
if __name__ == "__main__":
    sample = "ThreadCORE drift detected; anchor vector misaligned. Commit fixes to GitHub repo."
    print(json.dumps(tag_thread_context(sample), indent=2))