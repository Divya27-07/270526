"""
Campus Health – Analytics
All statistics computed dynamically from the DataFrame.
"""
from __future__ import annotations
import numpy as np
import pandas as pd
from data_generator import get_students, _health_score, _risk, _bmi_status


# ── Campus-wide ──────────────────────────────────────────────────────────────

def campus_stats(df: pd.DataFrame | None = None) -> dict:
    if df is None: df = get_students()
    return dict(
        total        = len(df),
        avgHealth    = round(float(df["score"].mean()), 1),
        avgSleep     = round(float(df["sleep"].mean()), 1),
        exerciseRate = round(float((df["exercise"] >= 3).mean() * 100), 1),
        highStress   = round(float((df["stress"] >= 7).mean() * 100), 1),
        atRisk       = int((df["score"] < 50).sum()),
    )


# ── Distributions ─────────────────────────────────────────────────────────────

def bmi_distribution(df: pd.DataFrame | None = None) -> list[dict]:
    if df is None: df = get_students()
    total  = len(df)
    colors = {"Underweight":"#3b82f6","Normal":"#10b981","Overweight":"#f97316","Obese":"#ef4444"}
    return [{"label": lbl, "value": round(float((df["bmi_status"]==lbl).sum()/total*100),1),
             "color": colors[lbl]}
            for lbl in ["Underweight","Normal","Overweight","Obese"]]


def stress_distribution(df: pd.DataFrame | None = None) -> list[dict]:
    if df is None: df = get_students()
    total = len(df)
    low  = int((df["stress"] <= 3).sum())
    mod  = int(((df["stress"] >= 4) & (df["stress"] <= 6)).sum())
    high = int((df["stress"] >= 7).sum())
    return [
        {"label":"Low",      "value": round(low /total*100,1), "color":"#10b981"},
        {"label":"Moderate", "value": round(mod /total*100,1), "color":"#f59e0b"},
        {"label":"High",     "value": round(high/total*100,1), "color":"#f97316"},
    ]


def sleep_distribution(df: pd.DataFrame | None = None) -> list[dict]:
    if df is None: df = get_students()
    bins = [
        ("<5",   df["sleep"] < 5),
        ("5–6",  (df["sleep"]>=5) & (df["sleep"]<6)),
        ("6–7",  (df["sleep"]>=6) & (df["sleep"]<7)),
        ("7–8",  (df["sleep"]>=7) & (df["sleep"]<8)),
        (">8",   df["sleep"]>=8),
    ]
    return [{"hrs":lbl,"students":int(mask.sum())} for lbl,mask in bins]


# ── Department ────────────────────────────────────────────────────────────────

def dept_avg_scores(df: pd.DataFrame | None = None) -> dict[str,float]:
    if df is None: df = get_students()
    return {d: round(float(g["score"].mean()),1) for d,g in df.groupby("dept")}


def dept_stats(df: pd.DataFrame | None = None) -> dict[str,dict]:
    if df is None: df = get_students()
    result = {}
    for dept, g in df.groupby("dept"):
        result[dept] = dict(
            avgHealth  = round(float(g["score"].mean()),1),
            avgSleep   = round(float(g["sleep"].mean()),1),
            highStress = round(float((g["stress"]>=7).mean()*100),1),
            atRisk     = int((g["score"]<50).sum()),
            total      = len(g),
        )
    return result


# ── Trend (simulated monthly) ─────────────────────────────────────────────────

def health_trend_2025(df: pd.DataFrame | None = None) -> list[float]:
    if df is None: df = get_students()
    base = float(df["score"].mean())
    rng  = np.random.default_rng(7)
    return [round(base + rng.normal(i*0.4, 1.2), 1) for i in range(-2,4)]


def health_trend_2024(df: pd.DataFrame | None = None) -> list[float]:
    if df is None: df = get_students()
    base = float(df["score"].mean()) - 7
    rng  = np.random.default_rng(3)
    return [round(base + rng.normal(i*0.3, 1.0), 1) for i in range(-2,4)]


def student_trend(score: int) -> list[float]:
    """Simulate 6-month personal trend ending at current score."""
    rng = np.random.default_rng(score)
    vals = [max(20, score - rng.integers(8,20) + rng.integers(0, i*2)) for i in range(6)]
    vals[-1] = score
    return [float(v) for v in vals]


# ── Survey → Analysis ─────────────────────────────────────────────────────────

def analyse_survey(ans: dict) -> dict:
    bmi   = ans["weight"] / ((ans["height"]/100)**2)
    score = _health_score(bmi, ans.get("sleep",6), int(ans.get("stress",5)),
                          int(ans.get("exercise",3)),
                          bool(ans.get("smoking",False)), bool(ans.get("alcohol",False)))
    bmi_cat = _bmi_status(bmi)
    return {"score": score, "risk": _risk(score),
            "bmi": round(bmi,1), "bmiStatus": bmi_cat}


# ── Recommendations ───────────────────────────────────────────────────────────

ALL_RECS = [
    dict(icon="😴", title="Improve Sleep Quality",
         desc="Aim for 7–8 hours of quality sleep every night.", impact="High", color="#3b82f6"),
    dict(icon="🧘", title="Reduce Stress",
         desc="Practice meditation, deep breathing, and mindfulness.", impact="High", color="#8b5cf6"),
    dict(icon="🏃", title="Exercise Regularly",
         desc="At least 30 minutes of moderate activity daily.", impact="High", color="#10b981"),
    dict(icon="🥦", title="Healthy Nutrition",
         desc="Eat balanced meals with fresh fruits and vegetables.", impact="Medium", color="#f59e0b"),
    dict(icon="📵", title="Reduce Screen Time",
         desc="Limit screens to less than 3 hours per day.", impact="Medium", color="#ef4444"),
    dict(icon="💧", title="Stay Hydrated",
         desc="Drink 8–10 glasses of water daily.", impact="Medium", color="#06b6d4"),
]

def get_recommendations(student: dict | None = None) -> list[dict]:
    if student is None: return ALL_RECS
    recs = []
    if student.get("sleep", 7) < 7:    recs.append(ALL_RECS[0])
    if student.get("stress", 5) >= 6:  recs.append(ALL_RECS[1])
    if student.get("exercise", 3) < 3: recs.append(ALL_RECS[2])
    recs += [ALL_RECS[3], ALL_RECS[5]]
    if student.get("score", 70) < 60:  recs.append(ALL_RECS[4])
    seen = []
    for r in recs:
        if r not in seen: seen.append(r)
    return seen or ALL_RECS