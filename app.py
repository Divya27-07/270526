
"""
Campus Health Check-up & Analysis System
Main Streamlit application – mirrors the original JS app UI exactly.
"""

import io
import math
import streamlit as st
import pandas as pd
import plotly.graph_objects as go
import plotly.express as px

# ── Local imports ─────────────────────────────────────────────────────────────
import styles
from data_generator import get_students, DEPARTMENTS, YEARS
from analytics import (
    campus_stats, bmi_distribution, stress_distribution,
    sleep_distribution, dept_avg_scores, dept_stats,
    health_trend_2025, health_trend_2024, student_trend,
    analyse_survey, get_recommendations, ALL_RECS,
)
from ui_helpers import (
    score_color, risk_class, draw_donut, draw_sparkline,
    score_gauge, page_header, stat_card, risk_badge,
    alert_box, card, donut_card, bar_chart_html, indicator_bar,
)

# ── Page config ───────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Campus Health – Check-up & Analysis System",
    page_icon="🏥",
    layout="wide",
    initial_sidebar_state="expanded",
)
styles.inject()

# ── Session state init ────────────────────────────────────────────────────────
def ss(key, default=None):
    if key not in st.session_state:
        st.session_state[key] = default
    return st.session_state[key]

ss("page", "landing")
ss("role", None)
ss("user", None)
ss("student_data", None)
ss("survey_step", 0)
ss("survey_answers", {})
ss("selected_student", None)

DF = get_students()


# ═══════════════════════════════════════════════════════════════════════════════
# SIDEBAR
# ═══════════════════════════════════════════════════════════════════════════════

def sidebar():
    role = st.session_state.role
    user = st.session_state.user or {}
    sd   = st.session_state.student_data or user
    page = st.session_state.page

    if page in ("landing","student-login","admin-login"):
        return

    score = sd.get("score", 0) if sd else 0
    color = score_color(score)

    student_nav = [
        ("student-dashboard","📊","Dashboard",None),
        ("fill-survey",      "📝","Fill Survey",None),
        ("my-analysis",      "📈","My Analysis",None),
        ("recommendations",  "💡","Recommendations",None),
        ("my-reports",       "📁","My Reports",None),
        ("settings",         "⚙️","Settings",None),
    ]
    at_risk_count = int((DF["score"] < 50).sum())
    admin_nav = [
        ("admin-dashboard",    "🏠","Admin Dashboard",None),
        ("department-analysis","🏢","Department Analysis",None),
        ("at-risk-students",   "⚠️","At-Risk Students", str(at_risk_count)),
        ("student-search",     "🔍","Student Search",None),
        ("reports",            "📊","Reports & Exports",None),
        ("data-exports",       "📤","Data Exports",None),
        ("admin-settings",     "⚙️","Settings",None),
    ]
    nav = admin_nav if role == "admin" else student_nav

    with st.sidebar:
        # Header
        st.markdown(
            f'<div class="sb-header">'
            f'<div class="sb-logo">🏥</div>'
            f'<div class="sb-brand"><h3>Campus Health</h3><p>Check-up &amp; Analysis</p></div>'
            f'</div>', unsafe_allow_html=True
        )
        # User block
        avatar  = "👩‍⚕️" if role == "admin" else "🧑‍🎓"
        sub_txt = "Administrator" if role == "admin" else (user.get("id","") or "")
        health_badge = ""
        if role != "admin" and score:
            from analytics import ALL_RECS
            from ui_helpers import score_color
            health_badge = (f'<div class="sb-health">'
                            f'<span style="color:{color}">●</span> '
                            f'{score}/100</div>')
        st.markdown(
            f'<div class="sb-user">'
            f'<div class="sb-avatar">{avatar}</div>'
            f'<div class="sb-name">{user.get("name","User")}</div>'
            f'<div class="sb-sub">{sub_txt}</div>'
            f'{health_badge}</div>', unsafe_allow_html=True
        )
        # Nav label
        label = "Admin Portal" if role=="admin" else "Student Portal"
        st.markdown(f'<div class="sb-nav-label">{label}</div>', unsafe_allow_html=True)
        # Nav items
        for pid, icon, lbl, badge in nav:
            active_cls = "active" if page == pid else ""
            badge_html = f'<span class="sb-badge">{badge}</span>' if badge else ""
            clicked = st.button(
                f"{icon}  {lbl}" + (f"  ({badge})" if badge else ""),
                key=f"nav_{pid}",
                use_container_width=True,
            )
            if clicked:
                st.session_state.page = pid
                st.rerun()
        # Logout
        st.markdown('<div style="height:16px"></div>', unsafe_allow_html=True)
        st.markdown('<div style="border-top:1px solid #dae8e0;padding-top:8px;margin:0 8px;"></div>',
                    unsafe_allow_html=True)
        if st.button("🚪  Logout", key="logout_btn", use_container_width=True):
            st.session_state.page = "landing"
            st.session_state.role = None
            st.session_state.user = None
            st.session_state.student_data = None
            st.rerun()


# ═══════════════════════════════════════════════════════════════════════════════
# PAGES
# ═══════════════════════════════════════════════════════════════════════════════

# ── LANDING ──────────────────────────────────────────────────────────────────

def page_landing():
    # Full-page green gradient via HTML
    st.markdown("""
    <style>
    [data-testid="stAppViewContainer"]{
      background:linear-gradient(135deg,#0f2017 0%,#1a6b3c 50%,#22873e 100%)!important;
    }
    .main .block-container{padding:60px 20px!important;}
    [data-testid="stSidebar"]{display:none!important;}
    </style>
    """, unsafe_allow_html=True)

    st.markdown("""
    <div style="display:flex;flex-direction:column;align-items:center;min-height:80vh;justify-content:center;">
      <div style="display:flex;align-items:center;gap:18px;margin-bottom:48px;animation:slideIn .6s ease;">
        <div style="width:72px;height:72px;background:white;border-radius:20px;display:flex;align-items:center;
                    justify-content:center;font-size:40px;box-shadow:0 8px 32px rgba(0,0,0,.3);">🏥</div>
        <div>
          <div style="font-family:'Fraunces',serif;font-size:2.4rem;font-weight:700;color:white;line-height:1.1;">Campus Health</div>
          <div style="color:rgba(255,255,255,.7);font-size:.95rem;">Check-up &amp; Analysis System</div>
        </div>
      </div>
      <div style="text-align:center;margin-bottom:52px;">
        <div style="font-family:'Fraunces',serif;font-size:1.8rem;color:white;font-weight:400;">Choose Your Portal</div>
        <div style="color:rgba(255,255,255,.6);margin-top:8px;font-size:1rem;">Your Health. Our Priority.</div>
      </div>
    </div>
    """, unsafe_allow_html=True)

    c1, c2, c3 = st.columns([1, 2, 1])
    with c2:
        col_s, col_a = st.columns(2)
        with col_s:
            st.markdown("""
            <div class="portal-card student" style="height:280px;">
              <div class="card-icon" style="background:rgba(34,135,62,.3);">🎓</div>
              <h3>Student Portal</h3>
              <p>Access your health dashboard, fill survey and view personalized reports.</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Enter Student Portal", key="portal_student",
                         use_container_width=True, type="primary"):
                st.session_state.page = "student-login"
                st.rerun()
        with col_a:
            st.markdown("""
            <div class="portal-card admin" style="height:280px;">
              <div class="card-icon" style="background:rgba(59,130,246,.3);">👩‍⚕️</div>
              <h3>Admin / Faculty Portal</h3>
              <p>View campus analytics, department reports and manage student health data.</p>
            </div>
            """, unsafe_allow_html=True)
            if st.button("Enter Admin Portal", key="portal_admin",
                         use_container_width=True, type="primary"):
                st.session_state.page = "admin-login"
                st.rerun()


# ── AUTH ──────────────────────────────────────────────────────────────────────

def page_student_login():
    st.markdown("""
    <style>
    [data-testid="stAppViewContainer"]{background:linear-gradient(135deg,#0f2017 0%,#1a6b3c 100%)!important;}
    .main .block-container{padding:60px 20px!important;}
    [data-testid="stSidebar"]{display:none!important;}
    </style>
    """, unsafe_allow_html=True)

    _, col, _ = st.columns([1,1.2,1])
    with col:
        st.markdown("""
        <div class="auth-card">
          <div class="auth-icon-wrap">🎓</div>
          <div class="auth-title">Student Login</div>
          <div class="auth-sub">Login to access your dashboard</div>
        </div>
        """, unsafe_allow_html=True)

        roll = st.text_input("🪪  Roll Number", placeholder="1DS22CS001",
                             help="Format: 1DSYYDDNNN e.g. 1DS22CS001")
        name = st.text_input("👤  Your Name", placeholder="Enter your full name")

        st.caption("Demo: Roll Number = any from the dataset (e.g. 1DS22CS001) / Any name")

        if st.button("Login →", type="primary", use_container_width=True):
            roll_upper = roll.strip().upper()
            match = DF[DF["id"] == roll_upper]
            if not roll or not name:
                st.error("Please fill in all fields.")
            elif match.empty:
                st.error(f"No student found for roll number {roll_upper}. "
                         "Try any roll number from the generated dataset.")
            else:
                s = match.iloc[0].to_dict()
                s["name"] = name.strip()
                st.session_state.role = "student"
                st.session_state.user = s
                st.session_state.student_data = s
                st.session_state.page = "student-dashboard"
                st.rerun()

        st.markdown("---")
        if st.button("← Back to Home", key="back_home_s"):
            st.session_state.page = "landing"
            st.rerun()

        # Show sample roll numbers
        with st.expander("📋 Sample Roll Numbers"):
            sample = DF[["id","name","dept","year"]].head(8)
            st.dataframe(sample, hide_index=True, use_container_width=True)


def page_admin_login():
    st.markdown("""
    <style>
    [data-testid="stAppViewContainer"]{background:linear-gradient(135deg,#0f2017 0%,#1a6b3c 100%)!important;}
    .main .block-container{padding:60px 20px!important;}
    [data-testid="stSidebar"]{display:none!important;}
    </style>
    """, unsafe_allow_html=True)

    _, col, _ = st.columns([1,1.2,1])
    with col:
        st.markdown("""
        <div class="auth-card">
          <div class="auth-icon-wrap">👩‍⚕️</div>
          <div class="auth-title">Admin Login</div>
          <div class="auth-sub">Login to access admin dashboard</div>
        </div>
        """, unsafe_allow_html=True)

        uname = st.text_input("👤  Username", value="admin")
        pwd   = st.text_input("🔒  Password", type="password", value="admin123")
        st.caption("Demo credentials: admin / admin123")

        if st.button("Login →", type="primary", use_container_width=True):
            if uname == "admin" and pwd == "admin123":
                st.session_state.role = "admin"
                st.session_state.user = {"name":"Dr. Priya Admin","role":"Administrator"}
                st.session_state.page = "admin-dashboard"
                st.rerun()
            else:
                st.error("Invalid credentials. Use admin / admin123")

        st.markdown("---")
        if st.button("← Back to Home", key="back_home_a"):
            st.session_state.page = "landing"
            st.rerun()


# ── STUDENT DASHBOARD ────────────────────────────────────────────────────────

def page_student_dashboard():
    s     = st.session_state.student_data or st.session_state.user or {}
    score = s.get("score", 68)
    color = score_color(score)
    risk  = s.get("risk","Moderate")
    trend = student_trend(score)

    st.markdown(page_header(
        f"Welcome back, {s.get('name','Student')} 👋",
        "Stay healthy, stay happy! Here's your health overview."
    ), unsafe_allow_html=True)

    # ── Health Score + Trend ──
    col1, col2 = st.columns([2,1])
    with col1:
        gauge_svg  = score_gauge(score, 120)
        risk_html  = risk_badge(risk)
        bmi_pct    = min(100, (s.get("bmi",22)/30)*100)
        sleep_pct  = (s.get("sleep",6.5)/10)*100
        stress_pct = {"Low":30,"Moderate":60,"High":85}.get(s.get("stress_label","Moderate"),55)
        ex_pct     = min(100, s.get("exercise",3)/7*100)
        st.markdown(f"""
        <div class="health-score-display card" style="margin-bottom:20px;">
          <div style="flex-shrink:0;width:120px;">{gauge_svg}</div>
          <div style="flex:1;">
            <div style="font-size:.85rem;font-weight:600;color:#4b6358;margin-bottom:2px;">Health Score</div>
            <div style="font-family:'Fraunces',serif;font-size:1.3rem;font-weight:700;color:{color};">{risk} Risk</div>
            <p style="font-size:.78rem;color:#8ca99a;margin:4px 0 12px;">
              Complete your survey for updated personalized insights.
            </p>
          </div>
        </div>
        """, unsafe_allow_html=True)
        b1, b2 = st.columns(2)
        with b1:
            if st.button("📝 Fill Survey", type="primary", use_container_width=True):
                st.session_state.page = "fill-survey"; st.rerun()
        with b2:
            if st.button("📈 View Analysis", use_container_width=True):
                st.session_state.page = "my-analysis"; st.rerun()

    with col2:
        sparkline_svg = draw_sparkline(trend, 300, 80, color)
        months = "Jan Feb Mar Apr May Jun".split()
        months_html = "".join(f'<span>{m}</span>' for m in months)
        st.markdown(f"""
        <div class="card" style="margin-bottom:20px;">
          <div class="card-header"><h3>Health Trend</h3></div>
          <div class="card-body">
            {sparkline_svg}
            <div style="display:flex;justify-content:space-between;font-size:.72rem;color:#8ca99a;margin-top:4px;">
              {months_html}
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # ── Key Metrics ──
    c1, c2, c3, c4 = st.columns(4)
    with c1: st.markdown(stat_card("⚖️",s.get("bmi",22.2),"BMI","Normal","good","#1a6b3c"),unsafe_allow_html=True)
    with c2: st.markdown(stat_card("😴",f"{s.get('sleep',6.5)}","Sleep (hrs)","Moderate","moderate","#3b82f6"),unsafe_allow_html=True)
    with c3: st.markdown(stat_card("🧠",s.get("stress",6),"Stress (1-10)","Moderate","moderate","#f97316"),unsafe_allow_html=True)
    with c4: st.markdown(stat_card("👟",f"{s.get('steps',6500):,}","Steps Today","Good","good","#10b981"),unsafe_allow_html=True)

    # ── Health Overview + Quick Recs ──
    col_a, col_b = st.columns(2)
    with col_a:
        ind_html = "".join([
            indicator_bar("BMI",     f"{s.get('bmi',22.2)} / 30",  bmi_pct,   "good"),
            indicator_bar("Sleep",   f"{s.get('sleep',6.5)} / 10 hrs", sleep_pct, "moderate"),
            indicator_bar("Stress",  s.get("stress_label","Moderate"), stress_pct,"moderate"),
            indicator_bar("Exercise",f"{s.get('exercise',3)}/7 days", ex_pct,   "moderate"),
            indicator_bar("Lifestyle",s.get("lifestyle","Good"),70,   "good"),
        ])
        st.markdown(card("📋 Health Overview",
                         f'<div class="indicator-list">{ind_html}</div>'),
                    unsafe_allow_html=True)

    with col_b:
        recs_html = (
            f'{alert_box("😴 Improve sleep quality – Aim for 7–8 hrs nightly.","warning")}'
            f'{alert_box("🧘 Try 10 min meditation daily to reduce stress.","info")}'
            f'{alert_box("🏃 Keep up your exercise habit – great progress!","success")}'
            f'{alert_box("💧 Drink at least 8 glasses of water today.","warning")}'
        )
        st.markdown(card("💡 Quick Recommendations", recs_html), unsafe_allow_html=True)
        if st.button("View All Recommendations →", type="primary", use_container_width=True):
            st.session_state.page = "recommendations"; st.rerun()


# ── FILL SURVEY ───────────────────────────────────────────────────────────────

def page_fill_survey():
    step    = st.session_state.survey_step
    answers = st.session_state.survey_answers
    s       = st.session_state.user or {}
    STEPS   = ["Student Info","Health Measurements","Additional Info"]

    # Pre-fill
    if not answers.get("name"):     answers["name"]     = s.get("name","")
    if not answers.get("rollNo"):   answers["rollNo"]   = s.get("id","")
    if not answers.get("dept"):     answers["dept"]     = s.get("dept","CSE")
    if not answers.get("year"):     answers["year"]     = s.get("year","3rd Year")
    if not answers.get("age"):      answers["age"]      = int(s.get("age",21))
    if not answers.get("gender"):   answers["gender"]   = s.get("gender","Male")
    if not answers.get("height"):   answers["height"]   = 170
    if not answers.get("weight"):   answers["weight"]   = 68
    if not answers.get("sleep"):    answers["sleep"]    = float(s.get("sleep",6.5))
    if not answers.get("stress"):   answers["stress"]   = 5
    if not answers.get("exercise"): answers["exercise"] = 3

    st.markdown(page_header("📝 Health Survey",
                            "Fill in the details below for your personalized health analysis."),
                unsafe_allow_html=True)

    # Progress steps
    steps_html = "".join(
        f'<div class="survey-step {"done" if i<step else "active" if i==step else ""}"></div>'
        for i in range(len(STEPS))
    )
    labels_html = "".join(
        f'<div class="survey-step-label {"active" if i==step else ""}">{i+1}. {l}</div>'
        for i,l in enumerate(STEPS)
    )
    st.markdown(
        f'<div class="card"><div class="card-body">'
        f'<div class="survey-steps">{steps_html}</div>'
        f'<div class="survey-step-labels">{labels_html}</div>'
        f'</div></div>',
        unsafe_allow_html=True
    )

    with st.form("survey_form"):
        if step == 0:
            st.markdown('<div class="survey-section"><h3>👤 Student Information</h3></div>',
                        unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1: answers["rollNo"] = st.text_input("Roll Number", value=answers.get("rollNo",""))
            with c2: answers["name"]   = st.text_input("Full Name",   value=answers.get("name",""))
            c3, c4 = st.columns(2)
            with c3: answers["dept"]   = st.selectbox("Department", DEPARTMENTS,
                                            index=DEPARTMENTS.index(answers.get("dept","CSE")))
            with c4: answers["year"]   = st.selectbox("Year", YEARS,
                                            index=YEARS.index(answers.get("year","3rd Year")))
            c5, c6 = st.columns(2)
            with c5: answers["age"]    = st.number_input("Age", 17, 30, int(answers.get("age",21)))
            with c6: answers["gender"] = st.radio("Gender", ["Male","Female","Other"],
                                            index=["Male","Female","Other"].index(answers.get("gender","Male")),
                                            horizontal=True)

        elif step == 1:
            st.markdown('<div class="survey-section"><h3>📏 Health Measurements</h3></div>',
                        unsafe_allow_html=True)
            c1, c2 = st.columns(2)
            with c1: answers["height"]   = st.number_input("Height (cm)", 140, 210, int(answers.get("height",170)))
            with c2: answers["weight"]   = st.number_input("Weight (kg)", 35,  150, int(answers.get("weight",68)))
            answers["sleep"]    = st.slider("Average Sleep Hours / Night", 3.0, 12.0,
                                             float(answers.get("sleep",6.5)), 0.5)
            st.caption(f"💤 Ideal: 7–8 hours  |  Currently: **{answers['sleep']} hrs**")
            answers["stress"]   = st.slider("Stress Level (1 = Very Low, 10 = Very High)", 1, 10,
                                             int(answers.get("stress",5)))
            st.caption(f"🧠 Currently: **{answers['stress']}/10**")
            answers["exercise"] = st.slider("Exercise Days per Week", 0, 7,
                                             int(answers.get("exercise",3)))
            st.caption(f"🏃 Currently: **{answers['exercise']} days/week**")

        elif step == 2:
            st.markdown('<div class="survey-section"><h3>🌿 Additional Information</h3></div>',
                        unsafe_allow_html=True)
            answers["smoking"] = st.radio("Do you smoke?", ["No","Yes"]) == "Yes"
            answers["alcohol"] = st.radio("Do you consume alcohol?", ["No","Yes"]) == "Yes"
            st.multiselect("Current health symptoms:",
                           ["Headaches","Back Pain","Fatigue","Anxiety",
                            "Poor Concentration","Digestive Issues","Eye Strain","None"])
            answers["diet"]       = st.selectbox("Dietary preference",
                                                 ["Vegetarian","Non-Vegetarian","Vegan"])
            answers["conditions"] = st.text_input("Medications / Chronic conditions",
                                                  placeholder="E.g. Diabetes, Hypertension, None")

        # Nav buttons
        nc1, nc2, nc3 = st.columns([1,4,1])
        with nc1:
            prev = st.form_submit_button("← Previous" if step > 0 else "Cancel")
        with nc3:
            if step < len(STEPS)-1:
                nxt = st.form_submit_button("Next →", type="primary")
            else:
                nxt = st.form_submit_button("✓ Submit Survey", type="primary")

    # Handle navigation
    if prev:
        if step == 0:
            st.session_state.survey_step = 0
            st.session_state.survey_answers = {}
            st.session_state.page = "student-dashboard"
        else:
            st.session_state.survey_step -= 1
        st.session_state.survey_answers = answers
        st.rerun()

    if nxt:
        st.session_state.survey_answers = answers
        if step < len(STEPS)-1:
            st.session_state.survey_step += 1
            st.rerun()
        else:
            # Submit
            result = analyse_survey(answers)
            updated = {**st.session_state.user, **result,
                       "sleep": answers["sleep"],
                       "stress": answers["stress"],
                       "stress_label": "High" if answers["stress"]>=7 else "Moderate" if answers["stress"]>=4 else "Low",
                       "exercise": answers["exercise"],
                       "exercise_display": f"{answers['exercise']}/7 days",
                       "steps": answers["exercise"]*1800 + 2000,
                       "lifestyle": ("Excellent" if result["score"]>=80 else
                                     "Good" if result["score"]>=65 else
                                     "Average" if result["score"]>=50 else "Poor"),
                       "bmi": result["bmi"],
                       "bmi_status": result["bmiStatus"]}
            st.session_state.student_data = updated
            st.session_state.survey_step    = 0
            st.session_state.survey_answers = {}
            st.success("✅ Survey submitted! Your analysis is ready.")
            st.session_state.page = "my-analysis"
            st.rerun()


# ── MY ANALYSIS ───────────────────────────────────────────────────────────────

def page_my_analysis():
    s     = st.session_state.student_data or st.session_state.user or {}
    score = s.get("score", 68)
    color = score_color(score)
    risk  = s.get("risk","Moderate")
    rc    = risk_class(risk)
    trend25 = health_trend_2025()
    trend   = student_trend(score)

    st.markdown(page_header("📈 My Analysis",
                            "Detailed health analysis based on your latest survey."),
                unsafe_allow_html=True)

    col1, col2 = st.columns([1,2])
    with col1:
        bmi_pct    = min(100,(s.get("bmi",22.2)/30)*100)
        sleep_pct  = (s.get("sleep",6.5)/10)*100
        stress_pct = {"Low":30,"Moderate":60,"High":85}.get(s.get("stress_label","Moderate"),55)
        ex_pct     = min(100,s.get("exercise",3)/7*100)
        lifestyle_pct = {"Excellent":95,"Good":75,"Average":50,"Poor":25}.get(s.get("lifestyle","Good"),70)
        st.markdown(f"""
        <div class="student-profile">
          <div class="student-avatar">🧑‍🎓</div>
          <h3>{s.get("name","Student")}</h3>
          <div class="student-id">{s.get("id","N/A")} &bull; {s.get("dept","CSE")} &bull; {s.get("year","")}</div>
          <div class="profile-stats">
            <div class="profile-stat"><div class="ps-val">{s.get("bmi",22.2)}</div><div class="ps-label">BMI</div></div>
            <div class="profile-stat"><div class="ps-val">{s.get("sleep",6.5)} hrs</div><div class="ps-label">Sleep</div></div>
            <div class="profile-stat"><div class="ps-val">{s.get("stress_label","Moderate")}</div><div class="ps-label">Stress</div></div>
            <div class="profile-stat"><div class="ps-val">{s.get("exercise",3)}/7d</div><div class="ps-label">Exercise</div></div>
          </div>
          <div style="margin-top:14px;width:100%;">
            <span class="risk-badge {rc}" style="width:100%;justify-content:center;padding:8px;">
              Risk Level: {risk}
            </span>
          </div>
        </div>
        """, unsafe_allow_html=True)

    with col2:
        gauge_svg  = score_gauge(score, 150)
        ind_html   = "".join([
            indicator_bar("BMI",       f"{s.get('bmi',22.2)} / 30 · {bmi_pct:.0f}%",   bmi_pct,    "good" if bmi_pct<80 else "moderate"),
            indicator_bar("Sleep",     f"{s.get('sleep',6.5)} hrs · {sleep_pct:.0f}%",  sleep_pct,  "good" if sleep_pct>=70 else "moderate"),
            indicator_bar("Stress",    f"{s.get('stress_label','Moderate')} · {stress_pct:.0f}%", stress_pct,"moderate"),
            indicator_bar("Exercise",  f"{s.get('exercise',3)}/7 days · {ex_pct:.0f}%", ex_pct,    "moderate"),
            indicator_bar("Lifestyle", f"{s.get('lifestyle','Good')} · {lifestyle_pct:.0f}%", lifestyle_pct,"good"),
        ])
        st.markdown(f"""
        <div class="card" style="margin-bottom:20px;">
          <div class="card-header"><h3>Health Score</h3></div>
          <div class="card-body">
            <div style="display:flex;align-items:center;gap:24px;">
              <div style="width:150px;flex-shrink:0;">{gauge_svg}</div>
              <div style="flex:1;"><div class="indicator-list">{ind_html}</div></div>
            </div>
          </div>
        </div>
        """, unsafe_allow_html=True)

    # Trend + Breakdown
    col_a, col_b = st.columns(2)
    months = ["Jan","Feb","Mar","Apr","May","Jun"]

    with col_a:
        fig = go.Figure()
        fig.add_trace(go.Scatter(x=months, y=trend, name="2025",
            line=dict(color="#1a6b3c", width=2.5), mode="lines+markers",
            marker=dict(size=6, color="#1a6b3c")))
        fig.add_trace(go.Scatter(x=months, y=health_trend_2024(), name="2024",
            line=dict(color="#8ca99a", width=2, dash="dash"), mode="lines"))
        fig.update_layout(margin=dict(l=0,r=0,t=10,b=0), height=200,
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            legend=dict(orientation="h", yanchor="bottom", y=1.02),
            font=dict(family="DM Sans", color="#4b6358", size=11),
            yaxis=dict(gridcolor="#dae8e0", showline=False),
            xaxis=dict(showgrid=False))
        st.markdown('<div class="card"><div class="card-header"><h3>📊 Health Score Trend</h3></div><div class="card-body">',
                    unsafe_allow_html=True)
        st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
        st.markdown('</div></div>', unsafe_allow_html=True)

    with col_b:
        categories = ["BMI","Sleep","Stress","Exercise","Lifestyle"]
        values     = [bmi_pct, sleep_pct, 100-stress_pct, ex_pct, lifestyle_pct]
        colors_bar = [score_color(v) for v in values]
        fig2 = go.Figure(go.Bar(
            y=categories, x=values, orientation="h",
            marker_color=colors_bar,
            text=[f"{v:.0f}%" for v in values],
            textposition="inside",
        ))
        fig2.update_layout(margin=dict(l=0,r=0,t=10,b=0), height=200,
            paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
            font=dict(family="DM Sans", color="#4b6358", size=11),
            xaxis=dict(range=[0,100], showgrid=True, gridcolor="#dae8e0"),
            yaxis=dict(showgrid=False))
        st.markdown('<div class="card"><div class="card-header"><h3>🔍 Health Breakdown</h3></div><div class="card-body">',
                    unsafe_allow_html=True)
        st.plotly_chart(fig2, use_container_width=True, config={"displayModeBar":False})
        st.markdown('</div></div>', unsafe_allow_html=True)

    # Action buttons
    bc1, bc2, bc3 = st.columns(3)
    with bc1:
        report_txt = f"""CAMPUS HEALTH REPORT
====================
Student: {s.get('name','N/A')}
Roll No: {s.get('id','N/A')}
Department: {s.get('dept','N/A')}
Year: {s.get('year','N/A')}

HEALTH SCORE: {score}/100
Risk Level: {risk}

KEY METRICS
-----------
BMI: {s.get('bmi',22.2)}
Sleep: {s.get('sleep',6.5)} hrs/night
Stress: {s.get('stress_label','Moderate')}
Exercise: {s.get('exercise',3)}/7 days/week
Lifestyle: {s.get('lifestyle','Good')}

RECOMMENDATIONS
---------------
1. Improve sleep quality – Aim for 7-8 hours nightly
2. Practice stress management techniques
3. Maintain regular exercise schedule
4. Stay hydrated – 8-10 glasses of water daily
5. Follow balanced nutrition plan

Generated by Campus Health Check-up & Analysis System
"""
        st.download_button("⬇ Download My Report", report_txt,
                           file_name=f"health-report-{s.get('id','student')}.txt",
                           mime="text/plain", use_container_width=True, type="primary")
    with bc2:
        if st.button("🔄 Retake Survey", use_container_width=True):
            st.session_state.page = "fill-survey"; st.rerun()
    with bc3:
        if st.button("💡 View Recommendations", use_container_width=True):
            st.session_state.page = "recommendations"; st.rerun()


# ── RECOMMENDATIONS ───────────────────────────────────────────────────────────

def page_recommendations():
    s    = st.session_state.student_data or st.session_state.user or {}
    recs = get_recommendations(s)

    st.markdown(page_header("💡 Personalized Recommendations",
                            "Tips based on your health analysis to help improve your wellbeing."),
                unsafe_allow_html=True)
    st.markdown(alert_box("These recommendations are based on your latest survey. "
                          "Fill the survey regularly for updated insights.","info"),
                unsafe_allow_html=True)

    # Rec cards
    rec_html = "".join(
        f'<div class="rec-card">'
        f'<div class="rec-icon">{r["icon"]}</div>'
        f'<h4>{r["title"]}</h4><p>{r["desc"]}</p>'
        f'<span class="impact-tag {r["impact"].lower()}">{r["impact"]} Impact</span>'
        f'</div>'
        for r in recs
    )
    st.markdown(card("🎯 Priority Actions for You",
                     f'<div class="rec-cards">{rec_html}</div>'),
                unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    nutrition_tips = [
        ("🥑","Include avocados, nuts, and seeds for healthy fats"),
        ("🫐","Eat antioxidant-rich fruits like berries and pomegranate"),
        ("🥗","Fill half your plate with vegetables at each meal"),
        ("🫘","Include legumes and pulses for protein and fiber"),
        ("🍵","Replace sugary drinks with herbal teas or infused water"),
    ]
    mental_tips = [
        ("🧠","Practice 10 minutes of mindfulness meditation daily"),
        ("📓","Keep a gratitude journal – write 3 things you're grateful for"),
        ("🤝","Connect with friends and family regularly"),
        ("🎨","Engage in creative hobbies to reduce stress"),
        ("📵","Digital detox for at least 1 hour before bedtime"),
    ]

    def tip_list(tips):
        return "".join(
            f'<div style="display:flex;align-items:flex-start;gap:10px;padding:10px;'
            f'background:#f0f4f1;border-radius:8px;margin-bottom:8px;">'
            f'<span style="font-size:20px;flex-shrink:0;">{icon}</span>'
            f'<span style="font-size:.83rem;color:#4b6358;">{tip}</span></div>'
            for icon,tip in tips
        )

    with col1:
        st.markdown(card("🥗 Nutrition Tips", tip_list(nutrition_tips)), unsafe_allow_html=True)
    with col2:
        st.markdown(card("🧘 Mental Wellness", tip_list(mental_tips)), unsafe_allow_html=True)

    # Weekly exercise plan
    days = [
        ("Mon","30 min walk + Yoga","#10b981"),
        ("Tue","Strength training","#3b82f6"),
        ("Wed","Rest / Light stretch","#8ca99a"),
        ("Thu","20 min run + Core","#f59e0b"),
        ("Fri","Swimming / Cycling","#8b5cf6"),
        ("Sat","Sports / Team games","#ef4444"),
        ("Sun","Active rest – walk","#10b981"),
    ]
    day_html = "".join(
        f'<div style="background:#f0f4f1;border-radius:8px;padding:10px 4px;text-align:center;">'
        f'<div style="font-size:.78rem;font-weight:700;color:{c};margin-bottom:4px;">{d}</div>'
        f'<div style="font-size:.68rem;color:#4b6358;line-height:1.4;">{a}</div>'
        f'</div>'
        for d,a,c in days
    )
    plan_body = f'<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:8px;">{day_html}</div>'
    st.markdown(card("🏃 Weekly Exercise Plan", plan_body), unsafe_allow_html=True)


# ── MY REPORTS ────────────────────────────────────────────────────────────────

def page_my_reports():
    s     = st.session_state.student_data or st.session_state.user or {}
    score = s.get("score", 68)

    st.markdown(page_header("📁 My Health Reports",
                            "View and download your health reports."), unsafe_allow_html=True)
    st.markdown(alert_box("🔒 Your reports are private and only visible to you.","success"),
                unsafe_allow_html=True)

    reports = [
        {"date":"24 May 2025","score":score,"risk":s.get("risk","Moderate")},
        {"date":"30 Apr 2025","score":max(20,score-6),"risk":"Moderate"},
        {"date":"18 Mar 2025","score":max(20,score-13),"risk":"High"},
        {"date":"15 Feb 2025","score":max(20,score-20),"risk":"High"},
    ]

    rows_html = "".join(
        f'<tr><td>{r["date"]}</td>'
        f'<td><span style="font-family:Fraunces,serif;font-weight:700;font-size:1.1rem;">{r["score"]}</span>'
        f'<span style="color:#8ca99a;font-size:.8rem;">/100</span></td>'
        f'<td><span class="risk-badge {risk_class(r["risk"])}">{r["risk"]}</span></td>'
        f'<td><a style="color:#1a6b3c;font-weight:600;font-size:.8rem;cursor:pointer;">⬇ Download</a></td>'
        f'</tr>'
        for r in reports
    )
    table_html = (
        f'<div class="table-wrap"><table>'
        f'<thead><tr><th>Date</th><th>Health Score</th><th>Risk Category</th><th>Action</th></tr></thead>'
        f'<tbody>{rows_html}</tbody></table></div>'
    )
    st.markdown(card("Report History", table_html), unsafe_allow_html=True)

    if st.button("+ New Survey", type="primary"):
        st.session_state.page = "fill-survey"; st.rerun()


# ── ADMIN DASHBOARD ───────────────────────────────────────────────────────────

def page_admin_dashboard():
    stats   = campus_stats(DF)
    bmi_d   = bmi_distribution(DF)
    stress_d= stress_distribution(DF)
    sleep_d = sleep_distribution(DF)
    dept_sc = dept_avg_scores(DF)
    t25     = health_trend_2025(DF)
    t24     = health_trend_2024(DF)
    months  = ["Jan","Feb","Mar","Apr","May","Jun"]
    at_risk = stats["atRisk"]

    st.markdown(page_header("🏥 Admin Dashboard",
                            "Overview of Campus Health Analytics"), unsafe_allow_html=True)

    # Top stats
    best_sleep_dept = max(dept_stats(DF), key=lambda d: dept_stats(DF)[d]["avgSleep"])
    c1,c2,c3,c4,c5,c6 = st.columns(6)
    with c1: st.markdown(stat_card("🎓",stats["total"],"Total Students","All Departments","good","#1a6b3c"),unsafe_allow_html=True)
    with c2: st.markdown(stat_card("💚",stats["avgHealth"],"Avg Health Score","Moderate","moderate","#f59e0b"),unsafe_allow_html=True)
    with c3: st.markdown(stat_card("😴",stats["avgSleep"],"Avg Sleep (hrs)","Moderate","moderate","#3b82f6"),unsafe_allow_html=True)
    with c4: st.markdown(stat_card("🏃",f"{stats['exerciseRate']}%","Exercise Regularly","≥3 days/wk","moderate","#10b981"),unsafe_allow_html=True)
    with c5: st.markdown(stat_card("🧠",f"{stats['highStress']}%","High Stress","Score ≥7","moderate","#f97316"),unsafe_allow_html=True)
    with c6: st.markdown(stat_card("⚠️",at_risk,"At-Risk Students","Score < 50","critical","#ef4444"),unsafe_allow_html=True)

    # Donut charts
    col1, col2 = st.columns(2)
    with col1: st.markdown(donut_card("⚖️ BMI Distribution", bmi_d), unsafe_allow_html=True)
    with col2: st.markdown(donut_card("🧠 Stress Level Distribution", stress_d), unsafe_allow_html=True)

    # Sleep + Dept bar charts
    col3, col4 = st.columns(2)
    with col3:
        sleep_rows = [{"label":d["hrs"],"value":d["students"],"display":str(d["students"]),"color":"#3b82f6"}
                      for d in sleep_d]
        max_sleep  = max(d["students"] for d in sleep_d)
        st.markdown(card("😴 Sleep Duration (hrs)",
                         bar_chart_html(sleep_rows, max_sleep, "#3b82f6")),
                    unsafe_allow_html=True)

    with col4:
        colors_dept = ["#1a6b3c","#10b981","#3b82f6","#f59e0b","#f97316","#8b5cf6"]
        dept_rows   = [{"label":d,"value":sc,"display":str(sc),"color":colors_dept[i]}
                       for i,(d,sc) in enumerate(sorted(dept_sc.items(),key=lambda x:-x[1]))]
        st.markdown(card("🏛️ Top Departments by Health Score",
                         bar_chart_html(dept_rows, 100, "#1a6b3c")),
                    unsafe_allow_html=True)

    # Health trend
    fig = go.Figure()
    fig.add_trace(go.Scatter(x=months, y=t25, name="2025",
        line=dict(color="#1a6b3c",width=2.5), mode="lines+markers",
        marker=dict(size=6,color="#1a6b3c")))
    fig.add_trace(go.Scatter(x=months, y=t24, name="2024",
        line=dict(color="#8ca99a",width=2,dash="dash"), mode="lines"))
    fig.update_layout(
        margin=dict(l=0,r=0,t=10,b=0), height=220,
        paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
        legend=dict(orientation="h",yanchor="bottom",y=1.02),
        font=dict(family="DM Sans",color="#4b6358",size=11),
        yaxis=dict(gridcolor="#dae8e0",showline=False),
        xaxis=dict(showgrid=False)
    )
    st.markdown('<div class="card" style="margin-bottom:20px;"><div class="card-header">'
                '<h3>📈 Campus Health Score Trend (All Departments)</h3></div>'
                '<div class="card-body">', unsafe_allow_html=True)
    st.plotly_chart(fig, use_container_width=True, config={"displayModeBar":False})
    st.markdown('</div></div>', unsafe_allow_html=True)

    # Quick actions
    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""<div class="card" style="padding:20px;cursor:pointer;">
          <div style="font-size:28px;margin-bottom:8px;">⚠️</div>
          <div style="font-weight:700;font-size:.9rem;">View At-Risk Students</div>
          <div style="font-size:.78rem;color:#8ca99a;margin-top:4px;">{at_risk} students need attention</div>
        </div>""", unsafe_allow_html=True)
        if st.button("Go to At-Risk →", key="qa_atrisk", use_container_width=True):
            st.session_state.page="at-risk-students"; st.rerun()
    with c2:
        st.markdown("""<div class="card" style="padding:20px;">
          <div style="font-size:28px;margin-bottom:8px;">🏢</div>
          <div style="font-weight:700;font-size:.9rem;">Department Analysis</div>
          <div style="font-size:.78rem;color:#8ca99a;margin-top:4px;">Compare health across departments</div>
        </div>""", unsafe_allow_html=True)
        if st.button("Go to Departments →", key="qa_dept", use_container_width=True):
            st.session_state.page="department-analysis"; st.rerun()
    with c3:
        st.markdown("""<div class="card" style="padding:20px;">
          <div style="font-size:28px;margin-bottom:8px;">📤</div>
          <div style="font-weight:700;font-size:.9rem;">Export Data</div>
          <div style="font-size:.78rem;color:#8ca99a;margin-top:4px;">Download CSV reports</div>
        </div>""", unsafe_allow_html=True)
        if st.button("Go to Exports →", key="qa_exp", use_container_width=True):
            st.session_state.page="data-exports"; st.rerun()


# ── DEPARTMENT ANALYSIS ───────────────────────────────────────────────────────

def page_department_analysis():
    ds   = dept_stats(DF)
    depts= list(ds.keys())

    st.markdown(page_header("🏢 Department Analysis",
                            "Health analytics broken down by department."), unsafe_allow_html=True)

    sel = st.selectbox("Select Department", ["All Departments"] + depts)
    filtered = depts if sel == "All Departments" else [sel]
    agg = campus_stats(DF) if sel=="All Departments" else ds.get(sel,{})

    # Summary stats
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown(stat_card("💚",agg.get("avgHealth",agg.get("avgHealth",0)),"Avg Health Score"),unsafe_allow_html=True)
    with c2: st.markdown(stat_card("😴",agg.get("avgSleep",0),"Avg Sleep (hrs)"),unsafe_allow_html=True)
    with c3: st.markdown(stat_card("⚠️",f"{agg.get('highStress',0)}%","High Stress %"),unsafe_allow_html=True)
    with c4: st.markdown(stat_card("🔴",agg.get("atRisk",0),"At-Risk Students"),unsafe_allow_html=True)

    colors_d = ["#1a6b3c","#10b981","#3b82f6","#f59e0b","#f97316","#8b5cf6"]
    col1, col2 = st.columns(2)

    with col1:
        health_rows = [{"label":d,"value":ds[d]["avgHealth"],"display":str(ds[d]["avgHealth"]),
                        "color":score_color(ds[d]["avgHealth"])}
                       for d in filtered]
        st.markdown(card("📊 Avg Health Score by Department",
                         bar_chart_html(health_rows, 100)), unsafe_allow_html=True)

    with col2:
        sleep_rows = [{"label":d,"value":ds[d]["avgSleep"]*10,
                       "display":str(ds[d]["avgSleep"]),"color":"#3b82f6"}
                      for d in filtered]
        st.markdown(card("😴 Avg Sleep by Department",
                         bar_chart_html(sleep_rows, 100,"#3b82f6")), unsafe_allow_html=True)

    # Comparison table
    rows_html = ""
    for d in filtered:
        dd = ds[d]
        status = "Good" if dd["avgHealth"]>=65 else "Moderate" if dd["avgHealth"]>=55 else "Poor"
        sc_cls = "low" if status=="Good" else "moderate" if status=="Moderate" else "critical"
        rows_html += (
            f'<tr><td><strong>{d}</strong></td>'
            f'<td>{dd["total"]}</td>'
            f'<td><span style="font-weight:700;color:{score_color(dd["avgHealth"])};">'
            f'{dd["avgHealth"]}</span>/100</td>'
            f'<td>{dd["avgSleep"]} hrs</td>'
            f'<td>{dd["highStress"]}%</td>'
            f'<td><span class="risk-badge critical">{dd["atRisk"]}</span></td>'
            f'<td><span class="risk-badge {sc_cls}">{status}</span></td>'
            f'</tr>'
        )
    table_html = (
        f'<div class="table-wrap"><table>'
        f'<thead><tr><th>Department</th><th>Total Students</th><th>Avg Health Score</th>'
        f'<th>Avg Sleep</th><th>High Stress %</th><th>At-Risk Count</th><th>Status</th></tr></thead>'
        f'<tbody>{rows_html}</tbody></table></div>'
    )
    st.markdown(card("📋 Department Comparison Table", table_html), unsafe_allow_html=True)


# ── AT-RISK STUDENTS ──────────────────────────────────────────────────────────

def page_at_risk_students():
    at_risk = int((DF["score"] < 50).sum())

    st.markdown(page_header("⚠️ At-Risk Students",
                            "Students with health score below 50 requiring immediate attention."),
                unsafe_allow_html=True)
    st.markdown(
        f'<div class="notice-box"><span class="notice-icon">⚠️</span>'
        f'<p>{at_risk} students are at risk. Immediate attention and counseling recommended.</p></div>',
        unsafe_allow_html=True
    )

    # Filters
    fc1, fc2, fc3 = st.columns([2,1,1])
    with fc1: search_q   = st.text_input("🔍 Search by name or roll number...", key="ar_search")
    with fc2: dept_f     = st.selectbox("Department", ["All Departments"]+DEPARTMENTS, key="ar_dept")
    with fc3: risk_f     = st.selectbox("Risk Level", ["All","High","Critical"], key="ar_risk")

    mask = DF["score"] < 50
    if dept_f != "All Departments": mask &= DF["dept"] == dept_f
    if risk_f != "All":             mask &= DF["risk"] == risk_f
    if search_q:
        sq = search_q.lower()
        mask &= (DF["name"].str.lower().str.contains(sq) |
                 DF["id"].str.lower().str.contains(sq))
    filtered = DF[mask]

    # Export
    csv_bytes = filtered[["name","id","dept","year","score","risk"]].to_csv(index=False).encode()
    st.download_button("📤 Export CSV", csv_bytes, "at-risk-students.csv",
                       "text/csv", key="ar_export")

    # Table
    rows_html = ""
    for _, row in filtered.iterrows():
        sc = row["score"]
        sc_color = "#ef4444" if sc<35 else "#f97316" if sc<50 else "#f59e0b"
        rows_html += (
            f'<tr><td><strong>{row["name"]}</strong></td>'
            f'<td style="color:#8ca99a;">{row["id"]}</td>'
            f'<td>{row["dept"]}</td><td>{row["year"]}</td>'
            f'<td><span style="font-family:Fraunces,serif;font-weight:700;font-size:1.1rem;color:{sc_color};">'
            f'{sc}</span><span style="color:#8ca99a;font-size:.78rem;">/100</span></td>'
            f'<td><span class="risk-badge {risk_class(row["risk"])}">{row["risk"]}</span></td>'
            f'</tr>'
        )
    table_html = (
        f'<div class="table-wrap"><table>'
        f'<thead><tr><th>Name</th><th>Roll Number</th><th>Department</th>'
        f'<th>Year</th><th>Health Score</th><th>Risk Level</th></tr></thead>'
        f'<tbody>{rows_html if rows_html else "<tr><td colspan=6 style=text-align:center;color:#8ca99a;padding:24px;>No students match filters.</td></tr>"}</tbody>'
        f'</table></div>'
    )
    st.markdown(
        f'<div class="card"><div class="card-header"><h3>At-Risk Student List ({len(filtered)})</h3></div>'
        f'<div class="card-body">{table_html}</div></div>',
        unsafe_allow_html=True
    )


# ── STUDENT SEARCH ────────────────────────────────────────────────────────────

def page_student_search():
    st.markdown(page_header("🔍 Student Search",
                            "Search and view individual student health profiles."),
                unsafe_allow_html=True)

    col_list, col_profile = st.columns([1,2])

    with col_list:
        search_q = st.text_input("🔍 Search by name, roll no or dept...", key="ss_search")
        if search_q:
            sq = search_q.lower()
            results = DF[
                DF["name"].str.lower().str.contains(sq) |
                DF["id"].str.lower().str.contains(sq) |
                DF["dept"].str.lower().str.contains(sq)
            ].head(20)
        else:
            results = DF.head(10)

        rows_html = ""
        for _, row in results.iterrows():
            is_sel = st.session_state.selected_student is not None and \
                     st.session_state.selected_student.get("id") == row["id"]
            border_color = "#1a6b3c" if is_sel else "#dae8e0"
            bg_color     = "#e8f5ed" if is_sel else "white"
            sc_color     = score_color(row["score"])
            rows_html += (
                f'<div class="student-search-row" style="display:flex;align-items:center;gap:12px;'
                f'padding:12px;border:1.5px solid {border_color};border-radius:10px;'
                f'margin-bottom:6px;background:{bg_color};">'
                f'<div style="width:38px;height:38px;border-radius:50%;background:#1a6b3c;'
                f'display:flex;align-items:center;justify-content:center;font-size:16px;flex-shrink:0;">🧑‍🎓</div>'
                f'<div style="flex:1;min-width:0;">'
                f'<div style="font-weight:600;font-size:.86rem;">{row["name"]}</div>'
                f'<div style="font-size:.72rem;color:#8ca99a;">{row["id"]} &bull; {row["dept"]}</div></div>'
                f'<div style="text-align:right;flex-shrink:0;">'
                f'<div style="font-family:Fraunces,serif;font-weight:700;color:{sc_color};">{row["score"]}</div>'
                f'<span class="risk-badge {risk_class(row["risk"])}" style="font-size:.62rem;">{row["risk"]}</span>'
                f'</div></div>'
            )
        st.markdown(
            f'<div class="card"><div class="card-header"><h3>Search Results ({len(results)})</h3></div>'
            f'<div class="card-body" style="max-height:500px;overflow-y:auto;">{rows_html}</div></div>',
            unsafe_allow_html=True
        )
        # Select from list
        sel_name = st.selectbox("Select student to view profile:",
                                ["— select —"] + list(results["name"]),
                                key="ss_select")
        if sel_name != "— select —":
            row = results[results["name"]==sel_name].iloc[0]
            st.session_state.selected_student = row.to_dict()
            st.rerun()

    with col_profile:
        sel = st.session_state.selected_student
        if sel is None:
            st.markdown('<div class="card" style="padding:40px;text-align:center;color:#8ca99a;">'
                        'Select a student from the list to view their profile.</div>',
                        unsafe_allow_html=True)
        else:
            s  = sel
            rc = risk_class(s["risk"])
            sc = s["score"]
            color = score_color(sc)
            bmi_p = min(100,(s["bmi"]/30)*100)
            sl_p  = (s["sleep"]/10)*100
            st_p  = {"Low":35,"Moderate":60,"High":85}.get(s.get("stress_label","Moderate"),55)
            lf_p  = {"Excellent":95,"Good":75,"Average":50,"Poor":25}.get(s.get("lifestyle","Good"),70)

            gauge_svg = score_gauge(sc, 120)
            ind_html  = "".join([
                indicator_bar("BMI",      f'{s["bmi"]} ({"Underweight" if s["bmi"]<18.5 else "Normal" if s["bmi"]<25 else "Overweight"})', bmi_p, "good" if s["bmi"]<25 else "moderate"),
                indicator_bar("Sleep",    f'{s["sleep"]} hrs/night', sl_p, "good" if s["sleep"]>=7 else "moderate"),
                indicator_bar("Stress",   s.get("stress_label","Moderate"), st_p, "good" if st_p<40 else "moderate" if st_p<75 else "poor"),
                indicator_bar("Lifestyle",s.get("lifestyle","Good"), lf_p, "good" if lf_p>=70 else "moderate"),
            ])

            csv_single = pd.DataFrame([s]).to_csv(index=False).encode()

            st.markdown(f"""
            <div class="card">
              <div class="card-header">
                <h3>Student Profile</h3>
              </div>
              <div class="card-body">
                <div style="display:grid;grid-template-columns:1fr 2fr;gap:20px;">
                  <div class="student-profile" style="margin-bottom:0;">
                    <div class="student-avatar">🧑‍🎓</div>
                    <h3>{s["name"]}</h3>
                    <div class="student-id">{s["id"]}</div>
                    <div style="font-size:.8rem;color:#4b6358;margin-bottom:12px;">{s["dept"]} &bull; {s["year"]}</div>
                    <span class="risk-badge {rc}" style="margin-top:4px;">{s["risk"]} Risk</span>
                    <div class="profile-stats" style="margin-top:14px;">
                      <div class="profile-stat"><div class="ps-val">{s["bmi"]}</div><div class="ps-label">BMI</div></div>
                      <div class="profile-stat"><div class="ps-val">{s.get("stress_label","Mod")}</div><div class="ps-label">Stress</div></div>
                      <div class="profile-stat"><div class="ps-val">{s["sleep"]}h</div><div class="ps-label">Sleep</div></div>
                      <div class="profile-stat"><div class="ps-val">{s["exercise"]}d</div><div class="ps-label">Exercise</div></div>
                    </div>
                  </div>
                  <div>
                    <div style="display:flex;align-items:center;gap:18px;margin-bottom:16px;">
                      <div style="width:110px;">{gauge_svg}</div>
                      <div>
                        <div style="font-size:.83rem;color:#4b6358;">Health Score</div>
                        <div style="font-family:'Fraunces',serif;font-size:2rem;font-weight:700;color:{color};">{sc}/100</div>
                        <span class="risk-badge {rc}">{s["risk"]}</span>
                      </div>
                    </div>
                    <div class="indicator-list">{ind_html}</div>
                  </div>
                </div>
              </div>
            </div>
            """, unsafe_allow_html=True)

            c1,c2 = st.columns(2)
            with c1:
                st.download_button("📤 Export CSV", csv_single,
                                   f'student-{s["id"]}.csv', "text/csv",
                                   use_container_width=True)
            with c2:
                if st.button("🔄 Clear Selection", use_container_width=True):
                    st.session_state.selected_student = None; st.rerun()


# ── REPORTS & EXPORTS ─────────────────────────────────────────────────────────

def page_reports():
    st.markdown(page_header("📊 Reports & Exports",
                            "View and download health reports for students and departments."),
                unsafe_allow_html=True)

    tab1, tab2, tab3 = st.tabs(["Student Reports","Department Reports","Export Data"])

    with tab1:
        search_r = st.text_input("🔍 Search students...", key="rep_search")
        disp     = DF.copy()
        if search_r:
            sq = search_r.lower()
            disp = disp[disp["name"].str.lower().str.contains(sq)|
                        disp["id"].str.lower().str.contains(sq)|
                        disp["dept"].str.lower().str.contains(sq)]

        rows_html = ""
        for _, row in disp.iterrows():
            rows_html += (
                f'<tr><td><strong>{row["name"]}</strong></td>'
                f'<td style="color:#8ca99a;font-size:.78rem;">{row["id"]}</td>'
                f'<td>{row["dept"]}</td>'
                f'<td><span style="font-weight:700;font-family:Fraunces,serif;">{row["score"]}</span>/100</td>'
                f'<td>{row["bmi"]}</td><td>{row["sleep"]} hrs</td>'
                f'<td><span class="risk-badge {risk_class(row["risk"])}">{row["risk"]}</span></td>'
                f'</tr>'
            )
        table = (
            f'<div class="table-wrap"><table>'
            f'<thead><tr><th>Name</th><th>Roll No</th><th>Dept</th>'
            f'<th>Score</th><th>BMI</th><th>Sleep</th><th>Risk</th></tr></thead>'
            f'<tbody>{rows_html}</tbody></table></div>'
        )
        st.markdown(f'<div class="card"><div class="card-header"><h3>All Student Reports ({len(disp)})</h3></div>'
                    f'<div class="card-body">{table}</div></div>', unsafe_allow_html=True)

    with tab2:
        ds = dept_stats(DF)
        rows_html = ""
        for dept, dd in sorted(ds.items(), key=lambda x:-x[1]["avgHealth"]):
            rows_html += (
                f'<tr><td><strong>{dept}</strong></td>'
                f'<td><span style="font-weight:700;font-family:Fraunces,serif;">'
                f'{dd["avgHealth"]}</span>/100</td>'
                f'<td><span class="risk-badge critical">{dd["atRisk"]}</span></td>'
                f'<td>{dd["highStress"]}%</td><td>{dd["total"]}</td></tr>'
            )
        table = (
            f'<div class="table-wrap"><table>'
            f'<thead><tr><th>Department</th><th>Avg Health Score</th>'
            f'<th>At-Risk Students</th><th>High Stress %</th><th>Total</th></tr></thead>'
            f'<tbody>{rows_html}</tbody></table></div>'
        )
        st.markdown(card("Department-wise Health Reports", table), unsafe_allow_html=True)

    with tab3:
        c1, c2, c3 = st.columns(3)
        all_csv  = DF[["name","id","dept","year","bmi","sleep","stress_label","exercise","score","risk"]].to_csv(index=False).encode()
        dept_csv = pd.DataFrame([{"Department":d,**v} for d,v in dept_stats(DF).items()]).to_csv(index=False).encode()
        ar_csv   = DF[DF["score"]<50][["name","id","dept","score","risk"]].to_csv(index=False).encode()
        with c1:
            st.markdown("""<div class="export-card"><div class="exp-icon">📊</div>
              <h4>Students Data</h4><p>Complete list of all students and health records.</p></div>""",
              unsafe_allow_html=True)
            st.download_button("📥 Export CSV", all_csv, "students-data.csv","text/csv",use_container_width=True,type="primary")
        with c2:
            st.markdown("""<div class="export-card"><div class="exp-icon">🏢</div>
              <h4>Department Analysis</h4><p>Department-wise analysis and comparison reports.</p></div>""",
              unsafe_allow_html=True)
            st.download_button("📥 Export CSV", dept_csv,"department-analysis.csv","text/csv",use_container_width=True,type="primary")
        with c3:
            st.markdown("""<div class="export-card"><div class="exp-icon">⚠️</div>
              <h4>At-Risk Students</h4><p>List of at-risk students with score below 50.</p></div>""",
              unsafe_allow_html=True)
            st.download_button("📥 Export CSV", ar_csv,"at-risk-students.csv","text/csv",use_container_width=True)


def page_data_exports():
    stats = campus_stats(DF)
    all_csv  = DF[["name","id","dept","year","bmi","sleep","stress_label","exercise","score","risk"]].to_csv(index=False).encode()
    dept_csv = pd.DataFrame([{"Department":d,**v} for d,v in dept_stats(DF).items()]).to_csv(index=False).encode()
    ar_csv   = DF[DF["score"]<50][["name","id","dept","score","risk"]].to_csv(index=False).encode()

    st.markdown(page_header("📤 Data Exports",
                            "Download campus health data in different formats."),
                unsafe_allow_html=True)

    c1, c2, c3 = st.columns(3)
    with c1:
        st.markdown(f"""<div class="export-card"><div class="exp-icon">📊</div>
          <h4>Students Data</h4><p>Complete list of all students ({stats["total"]} records).</p></div>""",
          unsafe_allow_html=True)
        st.download_button("📥 Export CSV", all_csv,"students-data.csv","text/csv",
                           use_container_width=True,type="primary")
    with c2:
        st.markdown("""<div class="export-card"><div class="exp-icon">🏢</div>
          <h4>Department Analysis</h4><p>Department-wise analysis and comparison reports.</p></div>""",
          unsafe_allow_html=True)
        st.download_button("📥 Export CSV", dept_csv,"department-analysis.csv","text/csv",
                           use_container_width=True,type="primary")
    with c3:
        st.markdown(f"""<div class="export-card"><div class="exp-icon">⚠️</div>
          <h4>At-Risk Students</h4><p>Students below score 50 ({stats["atRisk"]} students).</p></div>""",
          unsafe_allow_html=True)
        st.download_button("📥 Export CSV", ar_csv,"at-risk-students.csv","text/csv",
                           use_container_width=True)

    # Stats
    c1,c2,c3,c4 = st.columns(4)
    with c1: st.markdown(stat_card("👥",stats["total"],"Total Records"),unsafe_allow_html=True)
    with c2: st.markdown(stat_card("⚠️",stats["atRisk"],"At-Risk Students"),unsafe_allow_html=True)
    with c3: st.markdown(stat_card("🏢",len(DEPARTMENTS),"Departments"),unsafe_allow_html=True)
    with c4: st.markdown(stat_card("📅","May 2026","Last Updated"),unsafe_allow_html=True)


# ── SETTINGS ──────────────────────────────────────────────────────────────────

def page_settings():
    role = st.session_state.role
    user = st.session_state.user or {}
    st.markdown(page_header("⚙️ Settings",
                            "System settings and preferences."), unsafe_allow_html=True)

    col1, col2 = st.columns(2)
    with col1:
        st.markdown(card("🎨 Theme Preference",
            '<div style="display:flex;gap:8px;background:#f0f4f1;padding:4px;border-radius:10px;">'
            '<button class="tab active" style="flex:1;">☀️ Light Mode</button>'
            '<button class="tab" style="flex:1;">🌙 Dark Mode (soon)</button>'
            '</div>'), unsafe_allow_html=True)

        st.markdown("""<div class="card" style="margin-bottom:20px;"><div class="card-header"><h3>🔔 Notification Settings</h3></div><div class="card-body">
          <div class="setting-row"><div class="setting-info"><h4>Survey Reminders</h4><p>Get reminded to fill health survey</p></div></div>
          <div class="setting-row"><div class="setting-info"><h4>Health Alerts</h4><p>Receive alerts when score drops</p></div></div>
          <div class="setting-row"><div class="setting-info"><h4>Weekly Reports</h4><p>Email weekly health summary</p></div></div>
        </div></div>""", unsafe_allow_html=True)
        st.toggle("Survey Reminders", value=True)
        st.toggle("Health Alerts", value=True)
        st.toggle("Weekly Reports", value=False)

    with col2:
        if role == "admin":
            st.markdown(card("👩‍⚕️ Admin Profile",
                '<p style="font-size:.85rem;color:#4b6358;margin-bottom:12px;">Update admin credentials.</p>'),
                unsafe_allow_html=True)
            st.text_input("Username", value="admin", key="set_uname")
            st.text_input("New Password", type="password", key="set_pwd")
            if st.button("💾 Save Changes", type="primary"): st.success("Changes saved!")
        else:
            st.markdown(card("👤 Profile Settings",""), unsafe_allow_html=True)
            st.text_input("Name", value=user.get("name",""), key="set_name")
            st.text_input("Email", placeholder="your.email@college.edu", key="set_email")
            if st.button("💾 Save Profile", type="primary"): st.success("Profile saved!")
            st.markdown(alert_box("ℹ️ Your health data is private and only visible to you and authorized medical staff.","info"),
                        unsafe_allow_html=True)


# ═══════════════════════════════════════════════════════════════════════════════
# ROUTER
# ═══════════════════════════════════════════════════════════════════════════════

def main():
    page = st.session_state.page

    # Render sidebar (only when logged in)
    sidebar()

    # Route
    if   page == "landing":             page_landing()
    elif page == "student-login":       page_student_login()
    elif page == "admin-login":         page_admin_login()
    elif page == "student-dashboard":   page_student_dashboard()
    elif page == "fill-survey":         page_fill_survey()
    elif page == "my-analysis":         page_my_analysis()
    elif page == "recommendations":     page_recommendations()
    elif page == "my-reports":          page_my_reports()
    elif page == "admin-dashboard":     page_admin_dashboard()
    elif page == "department-analysis": page_department_analysis()
    elif page == "at-risk-students":    page_at_risk_students()
    elif page == "student-search":      page_student_search()
    elif page == "reports":             page_reports()
    elif page == "data-exports":        page_data_exports()
    elif page in ("settings","admin-settings"): page_settings()
    else:
        st.session_state.page = "landing"; st.rerun()


if __name__ == "__main__":
    main()