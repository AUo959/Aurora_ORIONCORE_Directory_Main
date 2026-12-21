
import plotly.graph_objects as go
import plotly.io as pio
import json

# --- Chart 1: School Doctrine Vector Radar Chart ---
# 5 axes: Initiative(0-10), Range(0-10), Offense(0-10), Defense(0-10), Complexity(0-10)
schools = {
    "DE_LIECHTENAUER": [8, 5, 8, 6, 9],
    "IT_BOLOGNESE":    [6, 6, 7, 7, 7],
    "ES_DESTREZA":     [5, 7, 5, 9, 10],
    "FR_SMALLSWORD":   [5, 8, 9, 6, 8],
    "OLY_FOIL_MOD":    [7, 9, 8, 7, 6],
    "IT_CAPOFERRO":    [4, 8, 9, 5, 7],
    "ROMAN_GLADIUS":   [9, 3, 8, 7, 4],
    "HEMA_REVIVAL":    [6, 5, 7, 7, 8],
}

categories = ['Initiative', 'Range Pref', 'Offense', 'Defense', 'Complexity']
colors = ['#6366f1','#22d3ee','#f59e0b','#10b981','#ef4444','#8b5cf6','#f97316','#84cc16']

fig = go.Figure()
for i, (school, vals) in enumerate(schools.items()):
    vals_closed = vals + [vals[0]]
    cats_closed = categories + [categories[0]]
    fig.add_trace(go.Scatterpolar(
        r=vals_closed,
        theta=cats_closed,
        fill='toself',
        opacity=0.35,
        name=school,
        line=dict(color=colors[i], width=2)
    ))

fig.update_layout(
    polar=dict(radialaxis=dict(visible=True, range=[0,10])),
    title={"text": "School Doctrine Vectors (8 Schools)<br><span style='font-size:16px;font-weight:normal;'>HIST_FENCE_CORE_v0.1 | 5-axis bilateral parameter profile</span>"},
    legend=dict(orientation='h', yanchor='bottom', y=-0.35, xanchor='center', x=0.5),
    showlegend=True
)
fig.write_image("doctrine_radar.png")
with open("doctrine_radar.png.meta.json", "w") as f:
    json.dump({
        "caption": "School Doctrine Vectors — 8 Schools Across 5 Bilateral Parameters",
        "description": "Radar chart showing five bilateral simulation parameters (Initiative, Range Preference, Offense, Defense, Complexity) for 8 major historical fencing schools."
    }, f)

# --- Chart 2: Win Probability Heatmap (school vs school) ---
import plotly.figure_factory as ff
import numpy as np

school_labels = ["DE_LIECHT", "IT_BOLOG", "ES_DESTR", "FR_SMALL", "OLY_FOIL", "IT_CAPOF", "ROM_GLAD", "HEMA_REV"]

# Win probability matrix (row = school A, col = school B, value = P(A wins))
# Diagonal = 0.50 (self-match), off-diagonal from doctrinal analysis
win_matrix = [
    [0.50, 0.55, 0.45, 0.48, 0.52, 0.42, 0.58, 0.53],  # DE_LIECHT
    [0.45, 0.50, 0.40, 0.52, 0.48, 0.55, 0.60, 0.50],  # IT_BOLOG
    [0.55, 0.60, 0.50, 0.58, 0.55, 0.62, 0.40, 0.57],  # ES_DESTR
    [0.52, 0.48, 0.42, 0.50, 0.53, 0.60, 0.35, 0.48],  # FR_SMALL
    [0.48, 0.52, 0.45, 0.47, 0.50, 0.55, 0.38, 0.51],  # OLY_FOIL
    [0.58, 0.45, 0.38, 0.40, 0.45, 0.50, 0.30, 0.47],  # IT_CAPOF
    [0.42, 0.40, 0.60, 0.65, 0.62, 0.70, 0.50, 0.45],  # ROM_GLAD
    [0.47, 0.50, 0.43, 0.52, 0.49, 0.53, 0.55, 0.50],  # HEMA_REV
]

z = np.array(win_matrix)
text = [[f"{v:.2f}" for v in row] for row in win_matrix]

fig2 = go.Figure(data=go.Heatmap(
    z=z,
    x=school_labels,
    y=school_labels,
    text=text,
    texttemplate="%{text}",
    colorscale='RdYlGn',
    zmid=0.50,
    zmin=0.28,
    zmax=0.72,
    colorbar=dict(title="P(Row wins)")
))
fig2.update_layout(
    title={"text": "Win Probability Matrix (Row vs Column)<br><span style='font-size:16px;font-weight:normal;'>HIST_FENCE_CORE_v0.1 Pass 3 | 0.50 = even matchup</span>"},
    xaxis_title="Opponent School",
    yaxis_title="Active School",
    xaxis=dict(tickangle=-35)
)
fig2.write_image("win_prob_heatmap.png")
with open("win_prob_heatmap.png.meta.json", "w") as f:
    json.dump({
        "caption": "Bilateral Win Probability Matrix — 8 Schools",
        "description": "Heatmap showing estimated win probabilities for row school versus column school. Green = row school advantage, red = column school advantage, yellow = even."
    }, f)

# --- Chart 3: Fatigue Degradation Curves ---
import plotly.graph_objects as go

exchanges = list(range(0, 21))
school_fatigue = {
    "DE_LIECHT":  [1.0 - 0.022*x for x in exchanges],
    "ES_DESTR":   [1.0 - 0.012*x for x in exchanges],
    "FR_SMALL":   [1.0 - 0.015*x for x in exchanges],
    "IT_CAPOF":   [1.0 - 0.018*x for x in exchanges],
    "OLY_SABRE":  [1.0 - 0.028*x for x in exchanges],
    "ROM_GLAD":   [1.0 - 0.025*x for x in exchanges],
}

fig3 = go.Figure()
for i, (school, curve) in enumerate(school_fatigue.items()):
    fig3.add_trace(go.Scatter(
        x=exchanges, y=curve,
        mode='lines',
        name=school,
        line=dict(color=colors[i], width=2.5)
    ))

fig3.update_xaxes(title_text="Exchange #")
fig3.update_yaxes(title_text="Hit Accuracy ×")
fig3.add_hline(y=0.7, line_dash="dash", line_color="gray", annotation_text="Critical Fatigue Threshold", annotation_position="top left")
fig3.update_layout(
    title={"text": "Fatigue Degradation by School (Accuracy Multiplier)<br><span style='font-size:16px;font-weight:normal;'>HIST_FENCE_CORE_v0.1 Pass 3 | per-exchange accuracy decay</span>"},
    legend=dict(orientation='h', yanchor='bottom', y=1.05, xanchor='center', x=0.5)
)
fig3.write_image("fatigue_curves.png")
with open("fatigue_curves.png.meta.json", "w") as f:
    json.dump({
        "caption": "Fatigue Degradation Curves — Accuracy Multiplier per Exchange (6 Schools)",
        "description": "Line chart showing accuracy multiplier decay per combat exchange for 6 historical fencing schools. Dashed line at 0.70 marks critical fatigue threshold."
    }, f)

print("All 3 charts generated successfully.")
