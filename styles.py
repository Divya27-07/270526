"""Campus Health – CSS injected via st.markdown (mirrors main.css exactly)."""

FONTS = (
    '<link rel="preconnect" href="https://fonts.googleapis.com">'
    '<link href="https://fonts.googleapis.com/css2?family=DM+Sans:wght@300;400;500;600;700'
    '&family=Fraunces:wght@400;600;700&display=swap" rel="stylesheet">'
)

CSS = """
<style>
/* ── VARIABLES ── */
:root{
  --primary:#1a6b3c;--primary-light:#22873e;--primary-dark:#134d2b;
  --primary-50:#e8f5ed;--primary-100:#c6e8d2;
  --accent:#f59e0b;--accent-light:#fde68a;
  --danger:#ef4444;--danger-light:#fee2e2;
  --warning:#f97316;--warning-light:#fff7ed;
  --info:#3b82f6;--info-light:#eff6ff;
  --success:#10b981;--success-light:#ecfdf5;
  --bg:#f0f4f1;--bg-card:#ffffff;
  --text-primary:#0f2017;--text-secondary:#4b6358;--text-muted:#8ca99a;
  --border:#dae8e0;
  --shadow-sm:0 1px 3px rgba(26,107,60,.08);
  --shadow-md:0 4px 16px rgba(26,107,60,.12);
  --shadow-lg:0 8px 32px rgba(26,107,60,.15);
  --radius:12px;--radius-sm:8px;--radius-lg:20px;
  --font-display:'Fraunces',Georgia,serif;
  --font-body:'DM Sans',system-ui,sans-serif;
  --transition:.2s ease;
}

/* ── RESET ── */
html,body,[class*="css"]{font-family:var(--font-body)!important;background-color:var(--bg)!important;color:var(--text-primary)!important;}
*,*::before,*::after{box-sizing:border-box;}
@keyframes fadeIn{from{opacity:0;transform:translateY(12px)}to{opacity:1;transform:translateY(0)}}
@keyframes slideIn{from{opacity:0;transform:translateX(-18px)}to{opacity:1;transform:translateX(0)}}
@keyframes pulse{0%,100%{transform:scale(1)}50%{transform:scale(1.05)}}

/* ── HIDE STREAMLIT CHROME ── */
#MainMenu,footer,header{visibility:hidden;}
.stDeployButton,[data-testid="stToolbar"],[data-testid="stDecoration"]{display:none!important;}
.stApp>header{display:none!important;}

/* ── SIDEBAR ── */
[data-testid="stSidebar"]{background:white!important;border-right:1px solid var(--border)!important;box-shadow:2px 0 16px rgba(26,107,60,.06)!important;padding:0!important;}
[data-testid="stSidebar"]>div{padding:0!important;}
[data-testid="stSidebarNav"]{display:none!important;}
[data-testid="collapsedControl"]{display:none!important;}
section[data-testid="stSidebar"] [data-testid="stVerticalBlock"]{gap:0!important;padding:0!important;}

/* ── MAIN CONTAINER ── */
[data-testid="stAppViewContainer"]{background:var(--bg)!important;}
.main .block-container{padding:28px 32px!important;max-width:1240px!important;}

/* ── PAGE HEADER ── */
.page-header{margin-bottom:24px;animation:fadeIn .3s ease;}
.page-header h1{font-family:var(--font-display)!important;font-size:1.8rem!important;font-weight:700!important;color:var(--text-primary)!important;margin:0 0 4px!important;}
.page-header p{color:var(--text-secondary);font-size:.88rem;margin:0;}

/* ── CARDS ── */
.card{background:var(--bg-card);border-radius:var(--radius);border:1px solid var(--border);box-shadow:var(--shadow-sm);overflow:hidden;animation:fadeIn .3s ease;}
.card-header{padding:14px 20px;border-bottom:1px solid var(--border);display:flex;align-items:center;justify-content:space-between;}
.card-header h3{font-family:var(--font-display)!important;font-size:1rem!important;font-weight:700!important;color:var(--text-primary)!important;margin:0!important;}
.card-body{padding:20px;}

/* ── STAT CARDS ── */
.stats-grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(160px,1fr));gap:16px;margin-bottom:24px;}
.stat-card{background:white;border-radius:var(--radius);border:1px solid var(--border);padding:20px;box-shadow:var(--shadow-sm);transition:all var(--transition);}
.stat-card:hover{transform:translateY(-2px);box-shadow:var(--shadow-md);}
.stat-icon{font-size:28px;margin-bottom:12px;}
.stat-value{font-family:var(--font-display);font-size:2rem;font-weight:700;color:var(--text-primary);line-height:1;}
.stat-label{font-size:.8rem;color:var(--text-muted);margin-top:4px;}
.stat-sub{font-size:.75rem;margin-top:6px;padding:2px 8px;border-radius:20px;display:inline-block;font-weight:600;}
.stat-sub.moderate{background:var(--warning-light);color:var(--warning);}
.stat-sub.good{background:var(--success-light);color:var(--success);}
.stat-sub.low{background:var(--info-light);color:var(--info);}
.stat-sub.critical{background:var(--danger-light);color:var(--danger);}

/* ── GRID LAYOUTS ── */
.grid-2{display:grid;grid-template-columns:1fr 1fr;gap:20px;}
.grid-3{display:grid;grid-template-columns:1fr 1fr 1fr;gap:20px;}
.grid-2-1{display:grid;grid-template-columns:2fr 1fr;gap:20px;}
.grid-1-2{display:grid;grid-template-columns:1fr 2fr;gap:20px;}

/* ── RISK BADGES ── */
.risk-badge{display:inline-flex;align-items:center;padding:3px 10px;border-radius:20px;font-size:.73rem;font-weight:700;}
.risk-badge.critical{background:var(--danger-light);color:var(--danger);}
.risk-badge.high{background:var(--warning-light);color:var(--warning);}
.risk-badge.moderate{background:var(--accent-light);color:#92400e;}
.risk-badge.low{background:var(--success-light);color:var(--success);}

/* ── TABLES ── */
.table-wrap{overflow-x:auto;}
table{width:100%;border-collapse:collapse;}
thead tr{border-bottom:2px solid var(--border);}
thead th{padding:10px 12px;font-size:.75rem;font-weight:700;color:var(--text-muted);text-transform:uppercase;letter-spacing:.05em;text-align:left;}
tbody tr{border-bottom:1px solid var(--border);transition:background var(--transition);}
tbody tr:hover{background:var(--primary-50);}
tbody td{padding:12px;font-size:.85rem;color:var(--text-primary);}

/* ── HEALTH INDICATOR BARS ── */
.indicator-list{display:flex;flex-direction:column;gap:14px;}
.indicator-item{}
.indicator-header{display:flex;justify-content:space-between;align-items:center;margin-bottom:6px;}
.ind-label{font-size:.83rem;font-weight:500;color:var(--text-primary);}
.ind-vals{font-size:.78rem;color:var(--text-muted);}
.indicator-bar{height:8px;background:var(--border);border-radius:10px;overflow:hidden;}
.bar-fill{height:100%;border-radius:10px;}
.bar-fill.good{background:var(--success);}
.bar-fill.moderate{background:var(--warning);}
.bar-fill.poor{background:var(--danger);}

/* ── BAR CHART ── */
.bar-chart{display:flex;flex-direction:column;gap:10px;}
.bar-row{display:flex;align-items:center;gap:10px;}
.bar-row .bar-label{font-size:.78rem;color:var(--text-secondary);width:60px;text-align:right;flex-shrink:0;}
.bar-row .bar-track{flex:1;height:24px;background:var(--border);border-radius:6px;overflow:hidden;}
.bar-row .bar-val{height:100%;border-radius:6px;display:flex;align-items:center;padding-left:8px;font-size:.73rem;font-weight:700;color:white;}
.bar-row .bar-num{font-size:.78rem;color:var(--text-secondary);width:36px;}

/* ── DONUT CHART ── */
.donut-chart{display:flex;align-items:center;gap:20px;}
.donut-legend{display:flex;flex-direction:column;gap:8px;}
.legend-item{display:flex;align-items:center;gap:8px;font-size:.8rem;}
.legend-dot{width:10px;height:10px;border-radius:50%;flex-shrink:0;}
.legend-label{color:var(--text-secondary);}
.legend-val{font-weight:700;color:var(--text-primary);}

/* ── ALERTS ── */
.alert{padding:12px 16px;border-radius:var(--radius-sm);font-size:.85rem;display:flex;align-items:center;gap:10px;margin-bottom:12px;}
.alert-danger{background:var(--danger-light);color:#991b1b;border-left:4px solid var(--danger);}
.alert-warning{background:var(--warning-light);color:#92400e;border-left:4px solid var(--warning);}
.alert-success{background:var(--success-light);color:#065f46;border-left:4px solid var(--success);}
.alert-info{background:var(--info-light);color:#1e40af;border-left:4px solid var(--info);}

/* ── NOTICE BOX ── */
.notice-box{background:var(--danger-light);border:1px solid #fca5a5;border-radius:var(--radius);padding:16px 20px;display:flex;align-items:center;gap:12px;margin-bottom:20px;}
.notice-box .notice-icon{font-size:24px;flex-shrink:0;}
.notice-box p{font-size:.85rem;color:#7f1d1d;font-weight:500;margin:0;}

/* ── BUTTONS ── */
.btn{padding:8px 16px;border-radius:var(--radius-sm);border:none;cursor:pointer;font-size:.83rem;font-weight:600;transition:all var(--transition);display:inline-flex;align-items:center;gap:6px;font-family:var(--font-body);}
.btn-green{background:var(--primary);color:white;}.btn-green:hover{background:var(--primary-light);transform:translateY(-1px);}
.btn-outline{background:transparent;color:var(--primary);border:1.5px solid var(--primary);}.btn-outline:hover{background:var(--primary-50);}
.btn-blue{background:var(--info);color:white;}.btn-blue:hover{background:#2563eb;}
.btn-red{background:var(--danger);color:white;}.btn-red:hover{background:#dc2626;}
.btn-gray{background:var(--border);color:var(--text-secondary);}
.btn-amber{background:var(--accent);color:white;}
.btn-sm{padding:5px 12px;font-size:.78rem;}
.btn-lg{padding:12px 24px;font-size:.95rem;}

/* ── SURVEY STEPS ── */
.survey-steps{display:flex;gap:8px;margin-bottom:8px;}
.survey-step{flex:1;height:4px;background:var(--border);border-radius:10px;}
.survey-step.active{background:var(--primary);}
.survey-step.done{background:var(--success);}
.survey-step-labels{display:flex;gap:8px;margin-bottom:24px;}
.survey-step-label{flex:1;text-align:center;font-size:.73rem;color:var(--text-muted);font-weight:600;}
.survey-step-label.active{color:var(--primary);}
.survey-section h3{font-family:var(--font-display);font-size:1.1rem;font-weight:700;margin-bottom:20px;color:var(--text-primary);}

/* ── TABS ── */
.tabs{display:flex;gap:4px;background:var(--bg);padding:4px;border-radius:10px;margin-bottom:20px;}
.tab{flex:1;padding:8px 14px;border:none;border-radius:7px;cursor:pointer;font-size:.83rem;font-weight:500;color:var(--text-muted);background:transparent;transition:all var(--transition);}
.tab.active{background:white;color:var(--primary);font-weight:700;box-shadow:var(--shadow-sm);}

/* ── STUDENT PROFILE ── */
.student-profile{background:white;border:1px solid var(--border);border-radius:var(--radius);padding:20px;display:flex;flex-direction:column;align-items:center;text-align:center;}
.student-avatar{width:80px;height:80px;border-radius:50%;background:linear-gradient(135deg,var(--primary) 0%,var(--primary-light) 100%);display:flex;align-items:center;justify-content:center;font-size:36px;margin-bottom:12px;}
.student-profile h3{font-family:var(--font-display);font-size:1.1rem;font-weight:700;}
.student-profile .student-id{font-size:.78rem;color:var(--text-muted);margin-bottom:12px;}
.profile-stats{display:grid;grid-template-columns:1fr 1fr;gap:10px;width:100%;margin-top:12px;}
.profile-stat{background:var(--bg);border-radius:8px;padding:10px;text-align:center;}
.ps-val{font-family:var(--font-display);font-size:1.1rem;font-weight:700;color:var(--text-primary);}
.ps-label{font-size:.68rem;color:var(--text-muted);}

/* ── HEALTH SCORE DISPLAY ── */
.health-score-display{display:flex;align-items:center;gap:20px;padding:20px;background:linear-gradient(135deg,var(--primary-50) 0%,white 100%);border-radius:var(--radius);border:1px solid var(--primary-100);}

/* ── REC CARDS ── */
.rec-cards{display:grid;grid-template-columns:repeat(auto-fill,minmax(160px,1fr));gap:14px;}
.rec-card{background:white;border:1px solid var(--border);border-radius:var(--radius);padding:16px;text-align:center;transition:all var(--transition);}
.rec-card:hover{transform:translateY(-2px);box-shadow:var(--shadow-md);}
.rec-card .rec-icon{font-size:32px;margin-bottom:10px;}
.rec-card h4{font-size:.85rem;font-weight:700;color:var(--text-primary);margin-bottom:6px;}
.rec-card p{font-size:.75rem;color:var(--text-secondary);line-height:1.5;margin-bottom:10px;}
.impact-tag{font-size:.68rem;font-weight:700;padding:2px 8px;border-radius:20px;display:inline-block;}
.impact-tag.high{background:var(--success-light);color:var(--success);}
.impact-tag.medium{background:var(--warning-light);color:var(--warning);}
.impact-tag.low{background:var(--info-light);color:var(--info);}

/* ── EXPORT CARD ── */
.export-card{background:white;border:1px solid var(--border);border-radius:var(--radius);padding:24px;text-align:center;transition:all var(--transition);}
.export-card:hover{transform:translateY(-2px);box-shadow:var(--shadow-md);}
.exp-icon{font-size:40px;margin-bottom:12px;}
.export-card h4{font-size:.9rem;font-weight:700;color:var(--text-primary);margin-bottom:6px;}
.export-card p{font-size:.78rem;color:var(--text-muted);margin-bottom:16px;}

/* ── FILTER BAR ── */
.filter-bar{display:flex;gap:12px;align-items:center;flex-wrap:wrap;margin-bottom:16px;}

/* ── SEARCH BAR ── */
.search-bar{position:relative;}
.search-bar input{width:100%;padding:9px 12px 9px 36px;border:1.5px solid var(--border);border-radius:var(--radius-sm);font-size:.85rem;outline:none;background:white;}
.search-bar input:focus{border-color:var(--primary);box-shadow:0 0 0 3px rgba(26,107,60,.1);}
.search-icon{position:absolute;left:10px;top:50%;transform:translateY(-50%);font-size:15px;color:var(--text-muted);}

/* ── SETTINGS ── */
.setting-row{display:flex;align-items:center;justify-content:space-between;padding:12px 0;border-bottom:1px solid var(--border);}
.setting-row:last-child{border-bottom:none;}
.setting-info h4{font-size:.88rem;font-weight:600;}
.setting-info p{font-size:.78rem;color:var(--text-muted);}

/* ── SIDEBAR HTML ── */
.sb-header{padding:18px 14px 12px;border-bottom:1px solid var(--border);display:flex;align-items:center;gap:10px;}
.sb-logo{width:36px;height:36px;background:var(--primary);border-radius:10px;display:flex;align-items:center;justify-content:center;font-size:18px;flex-shrink:0;}
.sb-brand h3{font-family:var(--font-display);font-size:.95rem;font-weight:700;color:var(--text-primary);line-height:1.2;margin:0;}
.sb-brand p{font-size:.68rem;color:var(--text-muted);margin:0;}
.sb-user{padding:12px 14px;background:var(--primary-50);border-bottom:1px solid var(--border);}
.sb-avatar{width:40px;height:40px;border-radius:50%;background:var(--primary);display:flex;align-items:center;justify-content:center;font-size:20px;margin-bottom:6px;}
.sb-name{font-size:.88rem;font-weight:600;color:var(--text-primary);}
.sb-sub{font-size:.72rem;color:var(--text-secondary);}
.sb-health{display:inline-flex;align-items:center;gap:4px;padding:2px 8px;background:white;border-radius:20px;font-size:.7rem;font-weight:600;margin-top:6px;border:1px solid var(--border);}
.sb-nav-label{font-size:.65rem;font-weight:700;letter-spacing:.08em;color:var(--text-muted);text-transform:uppercase;padding:10px 14px 3px;}
.sb-nav-item{display:flex;align-items:center;gap:10px;padding:9px 12px;border-radius:var(--radius-sm);color:var(--text-secondary);font-size:.86rem;font-weight:500;margin:2px 8px;cursor:pointer;transition:all .15s;}
.sb-nav-item:hover{background:var(--primary-50);color:var(--primary);}
.sb-nav-item.active{background:var(--primary);color:white;}
.sb-badge{margin-left:auto;background:var(--danger);color:white;font-size:.62rem;font-weight:700;padding:1px 6px;border-radius:10px;}

/* ── LANDING (full override via iframe trick) ── */
.landing-wrap{background:linear-gradient(135deg,#0f2017 0%,#1a6b3c 50%,#22873e 100%);min-height:100vh;display:flex;flex-direction:column;align-items:center;justify-content:center;padding:40px 20px;}
.portal-card{background:rgba(255,255,255,.1);backdrop-filter:blur(20px);border:1px solid rgba(255,255,255,.2);border-radius:20px;padding:36px 32px;text-align:center;transition:all .3s;}
.portal-card:hover{transform:translateY(-6px);box-shadow:0 24px 48px rgba(0,0,0,.3);border-color:rgba(255,255,255,.4);}
.portal-card .card-icon{width:72px;height:72px;border-radius:50%;display:flex;align-items:center;justify-content:center;margin:0 auto 20px;font-size:32px;}
.portal-card h3{font-family:var(--font-display);font-size:1.4rem;color:white;margin-bottom:8px;}
.portal-card p{color:rgba(255,255,255,.65);font-size:.85rem;line-height:1.6;margin-bottom:24px;}
.portal-card .btn-enter{display:block;width:100%;padding:12px;border-radius:10px;border:none;font-size:.9rem;font-weight:600;cursor:pointer;}
.portal-card.student .card-icon{background:rgba(34,135,62,.3);}
.portal-card.admin .card-icon{background:rgba(59,130,246,.3);}
.portal-card.student .btn-enter{background:#22873e;color:white;}
.portal-card.admin .btn-enter{background:#3b82f6;color:white;}

/* ── AUTH ── */
.auth-bg{min-height:100vh;display:flex;align-items:center;justify-content:center;background:linear-gradient(135deg,#0f2017 0%,#1a6b3c 100%);padding:24px;}
.auth-card{background:white;border-radius:20px;padding:48px 40px;width:100%;max-width:440px;box-shadow:0 24px 64px rgba(0,0,0,.3);animation:fadeIn .4s ease;}
.auth-icon-wrap{width:64px;height:64px;background:var(--primary-50);border-radius:16px;display:flex;align-items:center;justify-content:center;font-size:32px;margin:0 auto 16px;}
.auth-title{font-family:var(--font-display);font-size:1.6rem;font-weight:700;text-align:center;margin-bottom:4px;}
.auth-sub{color:var(--text-secondary);font-size:.85rem;text-align:center;margin-bottom:28px;}

/* ── STREAMLIT WIDGET OVERRIDES ── */
[data-testid="stButton"]>button{border-radius:var(--radius-sm)!important;font-family:var(--font-body)!important;font-weight:600!important;}
[data-testid="stButton"]>button[kind="primary"]{background:var(--primary)!important;border-color:var(--primary)!important;color:white!important;}
[data-testid="stButton"]>button[kind="primary"]:hover{background:var(--primary-light)!important;transform:translateY(-1px)!important;}
[data-testid="stTextInput"] input,[data-testid="stNumberInput"] input{border-radius:var(--radius-sm)!important;border:1.5px solid var(--border)!important;font-family:var(--font-body)!important;font-size:.9rem!important;}
[data-testid="stTextInput"] input:focus,[data-testid="stNumberInput"] input:focus{border-color:var(--primary)!important;box-shadow:0 0 0 3px rgba(26,107,60,.1)!important;}
[data-testid="stSelectbox"] [data-baseweb="select"]>div{border-radius:var(--radius-sm)!important;border:1.5px solid var(--border)!important;}
[data-testid="stSlider"] [data-baseweb="slider"] [role="slider"]{background:var(--primary)!important;}
[data-testid="stPlotlyChart"]{border-radius:var(--radius)!important;}
[data-testid="stTabs"] [data-baseweb="tab-list"]{background:var(--bg)!important;border-radius:10px!important;padding:4px!important;gap:4px!important;border-bottom:none!important;}
[data-testid="stTabs"] [data-baseweb="tab"]{background:transparent!important;border-radius:7px!important;font-family:var(--font-body)!important;font-size:.83rem!important;font-weight:500!important;color:var(--text-muted)!important;padding:7px 14px!important;}
[data-testid="stTabs"] [aria-selected="true"]{background:white!important;color:var(--primary)!important;font-weight:700!important;box-shadow:0 1px 3px rgba(26,107,60,.1)!important;}
[data-testid="stDownloadButton"]>button{background:var(--primary)!important;color:white!important;border:none!important;border-radius:var(--radius-sm)!important;font-weight:600!important;}
[data-testid="stExpander"]{border:1px solid var(--border)!important;border-radius:var(--radius)!important;}
[data-baseweb="checkbox"] [data-testid="stCheckbox"] span{accent-color:var(--primary)!important;}

/* Metric widget */
[data-testid="stMetricLabel"]{font-family:var(--font-body)!important;color:var(--text-muted)!important;font-size:.78rem!important;}
[data-testid="stMetricValue"]{font-family:var(--font-display)!important;color:var(--text-primary)!important;}

/* ── SIDEBAR BUTTON STYLE (for nav) ── */
[data-testid="stSidebar"] [data-testid="stButton"]>button{
  width:100%!important;text-align:left!important;justify-content:flex-start!important;
  border-radius:var(--radius-sm)!important;border:none!important;
  background:none!important;color:var(--text-secondary)!important;
  font-size:.86rem!important;font-weight:500!important;padding:9px 12px!important;
  transition:all .15s!important;margin-bottom:2px!important;
}
[data-testid="stSidebar"] [data-testid="stButton"]>button:hover{background:var(--primary-50)!important;color:var(--primary)!important;}

/* Scrollbar */
::-webkit-scrollbar{width:6px;height:6px;}
::-webkit-scrollbar-track{background:transparent;}
::-webkit-scrollbar-thumb{background:var(--border);border-radius:10px;}
::-webkit-scrollbar-thumb:hover{background:var(--text-muted);}
</style>
"""

def inject():
    import streamlit as st
    st.markdown(FONTS + CSS, unsafe_allow_html=True)