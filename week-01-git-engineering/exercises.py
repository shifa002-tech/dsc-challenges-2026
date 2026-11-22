"""Week 0: Beginner Practice Tasks."""

import csv
import json
from typing import Dict, List, Tuple, Any

def evaluate_attendance_status(attended: int, total: int) -> str:
    if total <= 0:
        return "NO_SESSIONS"
    percentage = (attended / total) * 100
    if percentage >= 75:
        return "ELIGIBLE"
    elif percentage >= 65:
        return "WARNING"
    else:
        return "SHORTAGE"
def safe_parse_float(raw_value: Any, default: float = 0.0) -> float:
    
    try:
        return float(raw_value)
    except (ValueError, TypeError):
        return default
def analyze_pod_scores(records: List[Tuple[str, str, float]]) -> Dict[str, Any]:
    unique_usns = {usn for usn, pod, score in records}
    high_scorers = [
        usn for usn, pod, score in records
        if score >= 80
    ]
    pod_scores = {}
    for usn, pod, score in records:
        if pod not in pod_scores:
            pod_scores[pod] = []
        pod_scores[pod].append(score)
    pod_averages = {
        pod: round(sum(scores) / len(scores), 2)
        for pod, scores in pod_scores.items()
    }
    return {
        "unique_student_count": len(unique_usns),
        "high_scorers": high_scorers,
        "pod_averages": pod_averages
    }
def summarize_csv_to_json(csv_path: str, json_path: str) -> Dict[str, Any]:
    with open(csv_path, "r", newline="", encoding="utf-8") as file:
        reader = csv.DictReader(file)
        records = list(reader)
    if not records:
        summary = {
            "total_students": 0,
            "branches": [],
            "average_score": 0.0
        }
    else:
        headers = records[0].keys()
        branch_column = next(
            (key for key in headers if "branch" in key.lower()),
            None
        )
        score_column = next(
            (
                key for key in headers
                if "score" in key.lower() or "marks" in key.lower()
            ),
            None
        )
        if branch_column is None or score_column is None:
            raise ValueError("CSV must contain branch and score columns.")
        branches = sorted({
            row[branch_column].strip()
            for row in records
        })
        scores = [
            float(row[score_column])
            for row in records
        ]
        average_score = round(sum(scores) / len(scores), 2)
        summary = {
            "total_students": len(records),
            "branches": branches,
            "average_score": average_score
        }
    with open(json_path, "w", encoding="utf-8") as file:
        json.dump(summary, file, indent=4)
    return summary
class StudentRecord:
    def __init__(self, usn: str, name: str):
        
        self.usn = usn.upper()
        self.name = name
        self.scores = []
    def add_score(self, score: float) -> None:
        if not 0 <= score <= 100:
            raise ValueError("Score must be between 0 and 100.")
        self.scores.append(score)
    def average(self) -> float:
        if len(self.scores) == 0:
            return 0.0
        return round(sum(self.scores) / len(self.scores), 2)
    def is_passing(self, threshold: float = 50.0) -> bool:
        return self.average() >= threshold
