import os
import requests
import pandas as pd
from datetime import datetime
from dotenv import load_dotenv
import plotly.graph_objects as go
from plotly.subplots import make_subplots

load_dotenv()

BASE_URL = os.getenv("BASE_URL")
CSV_FILE = "exchange_rates.csv"

# --- Fetch rates ---
def fetch_rate(currency):
    r = requests.get(f"{BASE_URL}/{currency}")
    r.raise_for_status()
    return r.json()["conversion_rates"]["KES"]

usd_to_kes = fetch_rate("USD")
eur_to_kes = fetch_rate("EUR")
gbp_to_kes = fetch_rate("GBP")

now = datetime.now()

# --- Append to CSV (write header only if file doesn't exist yet) ---
new_row = pd.DataFrame([{
    "Date": now.strftime("%Y-%m-%d %H:%M"),
    "USD_KES": usd_to_kes,
    "EUR_KES": eur_to_kes,
    "GBP_KES": gbp_to_kes
}])

file_exists = os.path.isfile(CSV_FILE)
new_row.to_csv(CSV_FILE, mode="a", header=not file_exists, index=False)
print(new_row)

# --- Load full history ---
df = pd.read_csv(CSV_FILE, parse_dates=["Date"])
df.sort_values("Date", inplace=True)

# --- Build interactive Plotly chart ---
CURRENCIES = [
    ("USD_KES", "USD / KES", "#1a73e8"),
    ("EUR_KES", "EUR / KES", "#0d9b6b"),
    ("GBP_KES", "GBP / KES", "#e8710a"),
]

fig = make_subplots(
    rows=3, cols=1,
    shared_xaxes=True,
    vertical_spacing=0.06,
    subplot_titles=[c[1] for c in CURRENCIES],
)

for i, (col, label, color) in enumerate(CURRENCIES, start=1):
    series = df[col]
    first, last = series.iloc[0], series.iloc[-1]
    pct_chg = ((last - first) / first) * 100
    arrow = "▲" if pct_chg >= 0 else "▼"
    chg_color = "#0d9b6b" if pct_chg >= 0 else "#d63c3c"

    fig.add_trace(
        go.Scatter(
            x=df["Date"],
            y=series,
            name=label,
            mode="lines",
            line=dict(color=color, width=2, shape="spline", smoothing=1.3),
            fill="tozeroy",
            fillcolor=color.replace(")", ", 0.07)").replace("rgb", "rgba") if "rgb" in color else color + "12",
            hovertemplate=(
                f"<b>{label}</b><br>"
                "Date: %{x|%b %d, %Y %H:%M}<br>"
                "Rate: %{y:.2f} KES<extra></extra>"
            ),
        ),
        row=i, col=1,
    )

    # Pct change annotation on each subplot
    fig.add_annotation(
        xref="paper", yref=f"y{i if i > 1 else ''}",
        x=1.01, y=last,
        text=f"{arrow} {abs(pct_chg):.2f}%",
        showarrow=False,
        font=dict(size=11, color=chg_color),
        xanchor="left",
        row=i, col=1,
    )

fig.update_layout(
    height=700,
    title=dict(
        text="Exchange Rates to KES — Live Tracker",
        font=dict(size=16, color="#202124"),
        x=0.01,
    ),
    hovermode="x unified",
    plot_bgcolor="white",
    paper_bgcolor="white",
    showlegend=False,
    margin=dict(l=60, r=80, t=60, b=40),
    font=dict(family="Google Sans, Arial, sans-serif", size=12, color="#5f6368"),
)

# Style all axes
for i in range(1, 4):
    yref = f"yaxis{i if i > 1 else ''}"
    xref = f"xaxis{i if i > 1 else ''}"
    fig.update_layout(**{
        yref: dict(
            showgrid=True, gridcolor="#f1f3f4", gridwidth=1,
            zeroline=False, tickformat=".1f",
            showline=False, ticks="outside", ticklen=4,
        ),
        xref: dict(
            showgrid=False, zeroline=False,
            showline=False, ticks="outside", ticklen=4,
            rangeslider=dict(visible=(i == 3), thickness=0.04),
        ),
    })

# Add range selector buttons on top x-axis
fig.update_xaxes(
    rangeselector=dict(
        buttons=[
            dict(count=1, label="1D", step="day", stepmode="backward"),
            dict(count=7, label="1W", step="day", stepmode="backward"),
            dict(count=1, label="1M", step="month", stepmode="backward"),
            dict(count=3, label="3M", step="month", stepmode="backward"),
            dict(count=1, label="1Y", step="year", stepmode="backward"),
            dict(step="all", label="All"),
        ],
        bgcolor="#f1f3f4",
        activecolor="#dadce0",
        font=dict(size=11),
        x=0, y=1.02,
    ),
    row=1, col=1,
)

fig.write_html("exchange_rates_interactive.html")
fig.show()
print("Saved to exchange_rates_interactive.html")