
import plotly.graph_objects as go
import plotly.io as pio
import json
import numpy as np

colors = ['#6366f1','#22d3ee','#f59e0b','#10b981','#ef4444','#8b5cf6','#f97316','#84cc16']

# --- Chart 1 FIXED: Grouped bar instead of radar ---
schools_short = ["LIECHT","BOLOG","DESTR","SMALL","OLY_F","CAPOF","ROMAN","HEMA"]
categories = ['Initiative','Range','Offense','Defense','Complex']
data = [
    [8, 5, 8, 6, 9],   # DE_LIECHT
    [6, 6, 7, 7, 7],   # IT_BOLOG
    [5, 7, 5, 9, 10],  # ES_DESTR
    [5, 8, 9, 6, 8],   # FR_SMALL
    [7, 9, 8, 7, 6],   # OLY_FOIL
    [4, 8, 9, 5, 7],   # IT_CAPOF
    [9, 3, 8, 7, 4],   # ROM_GLAD
    [6, 5, 7, 7, 8],   # HEMA_REV
]
data_t = list(map(list, zip(*data)))  # transpose: now [5 categories x 8 schools]

fig1 = go.Figure()
for i, school in enumerate(schools_short):
    fig1.add_trace(go.Bar(
        name=school,
        x=categories,
        y=[row[i] for row in data_t],
        marker_color=colors[i]
    ))

fig1.update_layout(
    barmode='group',
    title={"text": "Doctrine Profiles — 8 Schools, 5 Parameters<br><span style='font-size:16px;font-weight:normal;'>HIST_FENCE_CORE_v0.1 | scale 0–10</span>"},
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5),
    bargap=0.15, bargroupgap=0.05
)
fig1.update_xaxes(title_text="Parameter")
fig1.update_yaxes(title_text="Score (0-10)", range=[0,11])
fig1.write_image("doctrine_bar.png")
with open("doctrine_bar.png.meta.json","w") as f:
    json.dump({
        "caption": "School Doctrine Profiles — 8 Schools Across 5 Bilateral Parameters",
        "description": "Grouped bar chart comparing 8 historical fencing schools on five bilateral simulation axes: Initiative, Range Preference, Offense, Defense, and Complexity (scale 0-10)."
    }, f)

# --- Chart 3 FIXED: Fatigue curves with right-side legend ---
exchanges = list(range(0, 21))
school_fatigue = {
    "LIECHT": [1.0 - 0.022*x for x in exchanges],
    "DESTR":  [1.0 - 0.012*x for x in exchanges],
    "FR_SM":  [1.0 - 0.015*x for x in exchanges],
    "CAPOF":  [1.0 - 0.018*x for x in exchanges],
    "SABRE":  [1.0 - 0.028*x for x in exchanges],
    "ROMAN":  [1.0 - 0.025*x for x in exchanges],
}

fig3 = go.Figure()
for i, (school, curve) in enumerate(school_fatigue.items()):
    clipped = [max(v, 0.0) for v in curve]
    fig3.add_trace(go.Scatter(
        x=exchanges, y=clipped,
        mode='lines+markers',
        name=school,
        line=dict(color=colors[i], width=2.5),
        marker=dict(size=5)
    ))

fig3.add_hline(y=0.7, line_dash="dash", line_color="rgba(180,180,180,0.8)",
               annotation_text="Fatigue Threshold (0.70)", annotation_position="top right")
fig3.update_xaxes(title_text="Exchange Number")
fig3.update_yaxes(title_text="Accuracy Multiplier", range=[0, 1.05])
fig3.update_layout(
    title={"text": "Accuracy Decay by School per Exchange<br><span style='font-size:16px;font-weight:normal;'>HIST_FENCE_CORE_v0.1 Pass 3 | fatigue model</span>"},
    legend=dict(orientation='v', yanchor='middle', y=0.5, xanchor='left', x=1.01, bgcolor='rgba(0,0,0,0)')
)
fig3.write_image("fatigue_fixed.png")
with open("fatigue_fixed.png.meta.json","w") as f:
    json.dump({
        "caption": "Per-School Accuracy Decay — Fatigue Model Over 20 Exchanges",
        "description": "Line chart showing how hit accuracy degrades over 20 combat exchanges per school. The dashed gray line marks the critical fatigue threshold at 0.70."
    }, f)

print("Charts rebuilt.")
