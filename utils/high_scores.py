import json
import os

_SCRIPT_DIR = os.path.dirname(os.path.abspath(__file__))
HIGH_SCORES_FILE = os.path.join(_SCRIPT_DIR, "..", "high_scores.json")

def load_high_scores():
    if not os.path.exists(HIGH_SCORES_FILE):
        return [{"name": "---", "score": (10 - i) * 100, "level": 1} for i in range(10)]
    
    try:
        with open(HIGH_SCORES_FILE, "r") as f:
            return json.load(f)
    except:
        return [{"name": "---", "score": (10 - i) * 100, "level": 1} for i in range(10)]

def save_high_scores(scores):
    with open(HIGH_SCORES_FILE, "w") as f:
        json.dump(scores, f)

def check_high_score(score, scores):
    if len(scores) < 10:
        return True
    return score > scores[-1]["score"]

def add_high_score(name, score, level, scores):
    scores.append({"name": name, "score": score, "level": level})
    scores.sort(key=lambda x: x["score"], reverse=True)
    return scores[:10]
