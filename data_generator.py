"""
Campus Health – Data Generator
Generates 250 realistic student records with Faker.
All analytics are computed dynamically from this dataset.
"""

import random
import numpy as np
import pandas as pd

random.seed(42)
np.random.seed(42)

DEPARTMENTS = ["CSE", "ECE", "ME", "AI", "IS", "Civil"]
YEARS       = ["1st Year", "2nd Year", "3rd Year", "4th Year"]

YEAR_CODES = {"1st Year": "24", "2nd Year": "23", "3rd Year": "22", "4th Year": "21"}
DEPT_CODES = {"CSE": "CS", "ECE": "EC", "ME": "ME", "AI": "AI", "IS": "IS", "Civil": "CV"}

# Per-department health profile biases
DEPT_PROFILES = {
    "CSE":   dict(sleep_mu=6.3, stress_mu=6.2, ex_mu=3.1, bmi_mu=22.5),
    "ECE":   dict(sleep_mu=6.1, stress_mu=6.5, ex_mu=2.9, bmi_mu=22.8),
    "ME":    dict(sleep_mu=5.9, stress_mu=6.8, ex_mu=3.4, bmi_mu=23.5),
    "AI":    dict(sleep_mu=6.2, stress_mu=6.3, ex_mu=3.0, bmi_mu=22.3),
    "IS":    dict(sleep_mu=5.8, stress_mu=7.0, ex_mu=2.7, bmi_mu=23.0),
    "Civil": dict(sleep_mu=5.7, stress_mu=7.2, ex_mu=3.2, bmi_mu=23.8),
}

MALE_FIRST = [
    "Rahul","Arjun","Rohan","Karan","Vivek","Amit","Dev","Rohit","Siddharth",
    "Aakash","Nikhil","Prateek","Vishal","Gaurav","Ankit","Deepak","Aditya",
    "Manish","Suraj","Pankaj","Naveen","Kunal","Tarun","Varun","Pranav",
    "Akash","Harsh","Tushar","Rajat","Mohit","Sumit","Vikram","Ravi","Sagar",
]
FEMALE_FIRST = [
    "Priya","Sneha","Pooja","Meera","Ananya","Neha","Divya","Shreya","Riya",
    "Kavya","Swati","Preeti","Nisha","Ankita","Smita","Sunita","Seema",
    "Vidya","Yamini","Aisha","Lakshmi","Radha","Usha","Vani","Asha","Bhavna",
    "Jyoti","Shalini","Pallavi","Tanvi","Shruti","Aanchal","Isha","Nidhi",
]
SURNAMES = [
    "Kumar","Sharma","Singh","Patel","Verma","Gupta","Reddy","Nair","Iyer",
    "Menon","Bose","Desai","Shah","Krishnan","Rao","Joshi","Mishra","Tiwari",
    "Pandey","Sinha","Dubey","Shukla","Malik","Chauhan","Yadav","Saxena",
    "Agarwal","Banerjee","Chatterjee","Das","Ghosh","Pillai","Rathore","Naik",
]


def _roll(dept: str, year: str, seq: int) -> str:
    return f"1DS{YEAR_CODES[year]}{DEPT_CODES[dept]}{seq:03d}"


def _health_score(bmi, sleep, stress, exercise, smoking, alcohol) -> int:
    s = 100
    if bmi < 16 or bmi > 35:   s -= 25
    elif bmi < 18.5 or bmi > 30: s -= 15
    elif bmi > 25:              s -= 7
    if sleep < 4:   s -= 25
    elif sleep < 5: s -= 18
    elif sleep < 6: s -= 10
    elif sleep < 7: s -= 5
    elif sleep > 9: s -= 5
    if stress >= 9: s -= 22
    elif stress >= 7: s -= 14
    elif stress >= 5: s -= 7
    if exercise == 0: s -= 18
    elif exercise == 1: s -= 12
    elif exercise == 2: s -= 7
    elif exercise > 5:  s -= (exercise - 5) * 2
    if smoking: s -= 15
    if alcohol: s -= 10
    return int(max(15, min(100, s + random.randint(-3, 3))))


def _risk(score):
    if score >= 70: return "Low"
    if score >= 50: return "Moderate"
    if score >= 35: return "High"
    return "Critical"


def _bmi_status(bmi):
    if bmi < 18.5: return "Underweight"
    if bmi < 25:   return "Normal"
    if bmi < 30:   return "Overweight"
    return "Obese"


def _stress_label(s):
    if s <= 3: return "Low"
    if s <= 6: return "Moderate"
    return "High"


def _lifestyle(score):
    if score >= 80: return "Excellent"
    if score >= 65: return "Good"
    if score >= 50: return "Average"
    return "Poor"


def generate_students(n: int = 250) -> pd.DataFrame:
    dept_w = [0.22, 0.18, 0.16, 0.14, 0.16, 0.14]
    year_w = [0.22, 0.26, 0.28, 0.24]
    depts  = random.choices(DEPARTMENTS, weights=dept_w, k=n)
    years  = random.choices(YEARS,       weights=year_w, k=n)
    seq    = {}
    rows   = []
    for i in range(n):
        dept, year = depts[i], years[i]
        prof       = DEPT_PROFILES[dept]
        gender     = random.choice(["Male", "Female"])
        first      = random.choice(MALE_FIRST if gender == "Male" else FEMALE_FIRST)
        name       = f"{first} {random.choice(SURNAMES)}"
        age        = {"1st Year":random.randint(18,20),"2nd Year":random.randint(19,21),
                      "3rd Year":random.randint(20,22),"4th Year":random.randint(21,24)}[year]
        key        = f"{dept}_{year}"
        seq[key]   = seq.get(key, 0) + 1
        bmi        = round(float(np.clip(np.random.normal(prof["bmi_mu"], 3.2), 14, 40)), 1)
        height     = round(float(np.random.normal(168 if gender=="Female" else 174, 6)), 1)
        weight     = round(bmi * (height/100)**2, 1)
        sleep      = round(float(np.clip(np.random.normal(prof["sleep_mu"], 1.1), 3, 10)), 1)
        stress     = int(np.clip(round(np.random.normal(prof["stress_mu"], 1.8)), 1, 10))
        exercise   = int(np.clip(round(np.random.normal(prof["ex_mu"], 1.5)), 0, 7))
        steps      = int(np.clip(np.random.normal(exercise*1800+2000, 1200), 800, 15000))
        smoking    = random.random() < 0.10
        alcohol    = random.random() < 0.15
        score      = _health_score(bmi, sleep, stress, exercise, smoking, alcohol)
        rows.append(dict(
            id=_roll(dept, year, seq[key]),
            name=name, dept=dept, year=year, gender=gender, age=age,
            height=height, weight=weight,
            bmi=bmi, bmi_status=_bmi_status(bmi),
            sleep=sleep,
            stress=stress, stress_label=_stress_label(stress),
            exercise=exercise,
            exercise_display=f"{exercise}/7 days",
            steps=steps, smoking=smoking, alcohol=alcohol,
            score=score, risk=_risk(score), lifestyle=_lifestyle(score),
        ))
    return pd.DataFrame(rows)


_DF: pd.DataFrame | None = None

def get_students() -> pd.DataFrame:
    global _DF
    if _DF is None:
        _DF = generate_students(250)
    return _DF