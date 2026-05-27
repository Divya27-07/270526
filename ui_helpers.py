"""
Campus Health – UI Helpers
Renders HTML components that mirror the original JS app exactly.
"""
from __future__ import annotations
import math
import streamlit as st


# ── Colour utilities ──────────────────────────────────────────────────────────

def score_color(score: float) -> str:
    if score >= 70: return "#10b981"
    if score >= 50: return "#f59e0b"
    if score >= 35: return "#f97316"
    return "#ef4444"


def risk_class(risk: str) -> str:
    return {"Low":"low","Moderate":"moderate","High":"high","Critical":"critical",
            "High Risk":"critical"}.get(risk,"low")


# ── SVG: donut chart ──────────────────────────────────────────────────────────

def draw_donut(data: list[dict], size: int = 130) -> str:
    cx = cy = size / 2
    r  = size * 0.36
    stroke = size * 0.14
    total  = sum(d["value"] for d in data)
    circ   = 2 * math.pi * r
    cumul  = 0.0
    paths  = ""
    for d in data:
        pct     = d["value"] / total
        dash    = f"{circ*pct:.2f} {circ*(1-pct):.2f}"
        offset  = -circ * cumul
        paths  += (f'<circle cx="{cx}" cy="{cy}" r="{r}" fill="none" '
                   f'stroke="{d["color"]}" stroke-width="{stroke}" '
                   f'stroke-dasharray="{dash}" stroke-dashoffset="{offset}" '
                   f'transform="rotate(-90 {cx} {cy})" />')
        cumul  += pct
    return f'<svg viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg">{paths}</svg>'


# ── SVG: sparkline ────────────────────────────────────────────────────────────

def draw_sparkline(data: list[float], w: int = 500, h: int = 80,
                   color: str = "#1a6b3c") -> str:
    mn, mx = min(data), max(data)
    rng    = mx - mn or 1
    pts    = " ".join(
        f"{(i/(len(data)-1))*(w-10)+5:.1f},{h-5-((v-mn)/rng)*(h-10):.1f}"
        for i,v in enumerate(data)
    )
    return (f'<svg viewBox="0 0 {w} {h}" xmlns="http://www.w3.org/2000/svg" '
            f'style="width:100%;height:{h}px;">'
            f'<polyline points="{pts}" fill="none" stroke="{color}" '
            f'stroke-width="2.5" stroke-linecap="round" stroke-linejoin="round"/>'
            f'</svg>')


# ── SVG: gauge arc ────────────────────────────────────────────────────────────

def score_gauge(score: int, size: int = 140) -> str:
    r  = size * 0.38
    cx = cy = size / 2
    sw = size * 0.10
    start = math.pi * 0.75
    end   = start + math.pi * 1.5 * (score / 100)
    def pt(a, rr): return (cx + rr*math.cos(a), cy + rr*math.sin(a))
    sx,sy  = pt(start, r)
    ex,ey  = pt(end,   r)
    bg_ex, bg_ey = pt(start + math.pi*1.5, r)
    large  = 1 if end - start > math.pi else 0
    color  = score_color(score)
    return (
        f'<svg viewBox="0 0 {size} {size}" xmlns="http://www.w3.org/2000/svg">'
        f'<path d="M {sx:.2f} {sy:.2f} A {r:.2f} {r:.2f} 0 1 1 {bg_ex:.2f} {bg_ey:.2f}"'
        f' fill="none" stroke="#e5e7eb" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
        f'<path d="M {sx:.2f} {sy:.2f} A {r:.2f} {r:.2f} 0 {large} 1 {ex:.2f} {ey:.2f}"'
        f' fill="none" stroke="{color}" stroke-width="{sw:.2f}" stroke-linecap="round"/>'
        f'<text x="{cx}" y="{cy+4}" text-anchor="middle" font-size="{size*0.22:.1f}"'
        f' font-weight="700" fill="{color}" font-family="Fraunces,serif">{score}</text>'
        f'<text x="{cx}" y="{cy+size*0.22:.1f}" text-anchor="middle"'
        f' font-size="{size*0.10:.1f}" fill="#8ca99a">/100</text>'
        f'</svg>'
    )


# ── HTML helpers ──────────────────────────────────────────────────────────────

def page_header(title: str, subtitle: str = "") -> str:
    return (f'<div class="page-header">'
            f'<h1>{title}</h1>'
            + (f'<p>{subtitle}</p>' if subtitle else "")
            + f'</div>')


def stat_card(icon: str, value, label: str,
              sub: str = "", sub_class: str = "moderate",
              border_color: str = "#1a6b3c") -> str:
    sub_html = f'<span class="stat-sub {sub_class}">{sub}</span>' if sub else ""
    return (
        f'<div class="stat-card" style="border-left:4px solid {border_color};">'
        f'<div class="stat-icon">{icon}</div>'
        f'<div class="stat-value">{value}</div>'
        f'<div class="stat-label">{label}</div>'
        f'{sub_html}</div>'
    )


def risk_badge(risk: str) -> str:
    return f'<span class="risk-badge {risk_class(risk)}">{risk}</span>'


def alert_box(msg: str, kind: str = "info") -> str:
    icons = {"info":"ℹ️","success":"✅","warning":"⚠️","danger":"❌"}
    return (f'<div class="alert alert-{kind}">'
            f'<span>{icons.get(kind,"ℹ️")}</span><span>{msg}</span></div>')


def card(header: str, body_html: str, header_extra: str = "") -> str:
    return (
        f'<div class="card" style="margin-bottom:20px;">'
        f'<div class="card-header"><h3>{header}</h3>{header_extra}</div>'
        f'<div class="card-body">{body_html}</div>'
        f'</div>'
    )


def donut_card(title: str, data: list[dict], size: int = 130) -> str:
    legend = "".join(
        f'<div class="legend-item">'
        f'<span class="legend-dot" style="background:{d["color"]};"></span>'
        f'<span class="legend-label">{d["label"]}</span>'
        f'<span class="legend-val" style="margin-left:auto;padding-left:12px;">'
        f'{d["value"]}%</span></div>'
        for d in data
    )
    body = (
        f'<div class="donut-chart">'
        f'<div style="width:{size}px;height:{size}px;flex-shrink:0;">'
        f'{draw_donut(data, size)}</div>'
        f'<div class="donut-legend">{legend}</div>'
        f'</div>'
    )
    return card(title, body)


def bar_chart_html(rows: list[dict], max_val: float = 100,
                   color: str = "#1a6b3c") -> str:
    items = ""
    for r in rows:
        pct = (r["value"] / max_val) * 100 if max_val else 0
        items += (
            f'<div class="bar-row">'
            f'<span class="bar-label">{r["label"]}</span>'
            f'<div class="bar-track">'
            f'<div class="bar-val" style="width:{pct:.1f}%;background:{r.get("color",color)};">'
            f'{r["display"]}</div></div>'
            f'<span class="bar-num">{r["display"]}</span>'
            f'</div>'
        )
    return f'<div class="bar-chart">{items}</div>'


def indicator_bar(label: str, val_str: str, pct: float, cls: str = "moderate") -> str:
    return (
        f'<div class="indicator-item">'
        f'<div class="indicator-header">'
        f'<span class="ind-label">{label}</span>'
        f'<span class="ind-vals">{val_str}</span></div>'
        f'<div class="indicator-bar">'
        f'<div class="bar-fill {cls}" style="width:{pct:.0f}%"></div>'
        f'</div></div>'
    )