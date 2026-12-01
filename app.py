import os
import warnings

import numpy as np
import pandas as pd
import plotly.express as px
import streamlit as st
from sqlalchemy import create_engine, inspect
from sqlalchemy.engine import URL

st.set_page_config(page_title="NEXUS | Data Intelligence", page_icon="◈", layout="wide")

# ----- Theme: holographic, but restrained -----
CYAN = "#00FFFF"
AMBER = "#FFD700"
MINT = "#FF006E"
VIOLET = "#FF10F0"
TEXT = "#C0C0C0"

MISSING_LABEL = "(missing)"
FILTER_MAX_CARDINALITY = 200  # columns with more distinct values are not offered as filters

st.markdown(
    """
<style>
@import url('https://fonts.googleapis.com/css2?family=Space+Mono:wght@400;700&family=Orbitron:wght@500;700;900&display=swap');
:root{--rf-blue:#0080FF;--rf-pink:#FF006E;--rf-pink-text:#FF3D8B;--rf-cyan:#00FFFF;--rf-night:#1A1A2E;--rf-chrome:#C0C0C0;--rf-gold:#FFD700;--rf-magenta:#FF10F0;--rf-line:rgba(0,255,255,.32)}
.stApp{background:radial-gradient(ellipse at 50% -20%,rgba(255,16,240,.18),transparent 45%),radial-gradient(circle at 85% 10%,rgba(0,128,255,.15),transparent 28%),var(--rf-night);color:var(--rf-cyan);font-family:'Space Mono',monospace}
.stApp p,.stApp li,.stApp label,.stApp small{color:var(--rf-chrome)}
[data-testid="stSidebar"]{background:linear-gradient(180deg,#111126,#101a32);border-right:1px solid rgba(0,255,255,.35);box-shadow:5px 0 25px rgba(0,128,255,.10)}
[data-testid="stSidebar"]>div{padding-top:1.25rem}
.block-container{max-width:1500px;padding:1.25rem 2.25rem 3rem}
h1,h2,h3,h4{font-family:'Orbitron',monospace!important;letter-spacing:.04em!important;text-transform:uppercase}
h1{color:#fff!important;text-shadow:0 0 12px rgba(0,255,255,.55),0 0 30px rgba(255,16,240,.25);font-size:2.1rem!important}
h2,h3,h4{color:var(--rf-magenta)!important;text-shadow:0 0 12px rgba(255,16,240,.45)}
[data-testid="stMetric"]{min-height:112px;display:flex;flex-direction:column;justify-content:center;background:linear-gradient(145deg,rgba(30,24,56,.96),rgba(12,24,48,.96));border:1px solid var(--rf-cyan);border-radius:2px;padding:16px 18px;box-shadow:0 0 16px rgba(0,255,255,.18),0 0 32px rgba(0,128,255,.15);position:relative}
[data-testid="stMetricLabel"] p{color:#C0C0C0!important;letter-spacing:1.2px;font-size:.72rem!important;text-transform:uppercase}
[data-testid="stMetricValue"]{color:var(--rf-cyan)!important;font-family:'Orbitron',monospace;font-size:1.65rem!important;text-shadow:0 0 10px rgba(0,255,255,.45)}
[data-testid="stMetricDelta"]{min-height:20px;color:var(--rf-gold)}
hr{border-color:rgba(0,255,255,.25)!important}
.holohero{min-height:150px;border:2px solid var(--rf-cyan);border-radius:2px;background:linear-gradient(120deg,rgba(255,0,110,.12),rgba(8,18,44,.96) 45%,rgba(0,128,255,.15));padding:28px 32px;position:relative;overflow:hidden;box-shadow:0 0 24px rgba(0,255,255,.20),inset 0 0 22px rgba(255,16,240,.08)}
.holohero:after{content:'';position:absolute;width:260px;height:260px;right:-110px;top:-160px;border:2px solid rgba(0,255,255,.32);border-radius:50%;box-shadow:0 0 0 34px rgba(0,255,255,.025),0 0 0 68px rgba(255,16,240,.05),0 0 28px rgba(0,255,255,.3)}
.hero-eyebrow{font:700 .68rem 'Space Mono';letter-spacing:3px;color:var(--rf-cyan);text-transform:uppercase}
.hero-main{font:900 2.25rem 'Orbitron';letter-spacing:.08em;color:#FF3D8B;margin:7px 0 4px;text-shadow:0 0 12px rgba(255,0,110,.7),0 0 30px rgba(255,16,240,.4);animation:rf-glitch 7s steps(1) infinite}
.hero-sub{color:#C0C0C0;font-size:.9rem}
.hudline{display:flex;align-items:center;min-height:38px;border-left:3px solid var(--rf-gold);padding-left:12px;color:var(--rf-gold);font:700 .75rem 'Space Mono';letter-spacing:1.6px;margin:18px 0 10px;text-transform:uppercase;text-shadow:0 0 8px rgba(255,215,0,.3)}
.panel{border:1px solid var(--rf-cyan);background:rgba(13,27,42,.72);border-radius:2px;padding:14px;box-shadow:0 0 16px rgba(0,255,255,.12)}
[data-testid="stTabs"]{border-bottom:1px solid var(--rf-line)}
[data-testid="stTabs"] button{color:#C0C0C0;padding:10px 20px;font-weight:700;font-family:'Space Mono',monospace;text-transform:uppercase}
[data-testid="stTabs"] button[aria-selected="true"]{color:var(--rf-cyan);border-bottom:3px solid var(--rf-cyan);text-shadow:0 0 10px rgba(0,255,255,.5)}
[data-testid="stDataFrame"]{border:1px solid var(--rf-cyan);border-radius:2px;overflow:hidden;background:rgba(13,27,42,.82);box-shadow:0 0 14px rgba(0,255,255,.12)}
[data-testid="stTextInput"],[data-testid="stSelectbox"],[data-testid="stMultiSelect"]{margin-bottom:.2rem}
[data-testid="stVerticalBlock"]{gap:.75rem}
[data-testid="stDownloadButton"] button,[data-testid="stButton"] button{border:2px solid var(--rf-cyan);border-radius:2px;min-height:42px;background:rgba(0,255,255,.06);color:#fff;font-family:'Space Mono',monospace;font-weight:700;text-transform:uppercase;letter-spacing:.08em;box-shadow:0 0 16px rgba(0,255,255,.25),inset 0 0 12px rgba(0,255,255,.08);transition:box-shadow 150ms ease,transform 150ms ease}
[data-testid="stDownloadButton"] button:hover,[data-testid="stButton"] button:hover{box-shadow:0 0 30px rgba(0,255,255,.65),inset 0 0 18px rgba(0,255,255,.15)}
[data-testid="stButton"] button:active{transform:translateY(1px)}
[data-testid="stButton"] button:focus-visible,[data-testid="stDownloadButton"] button:focus-visible{outline:3px solid var(--rf-gold)!important;outline-offset:3px!important}
[data-testid="stSidebar"] [data-testid="stRadio"]{padding:8px 0}
[data-testid="stSidebar"] [data-testid="stSelectbox"]>div,[data-testid="stSidebar"] [data-testid="stMultiSelect"]>div{max-width:100%}
input,textarea{border-color:rgba(0,255,255,.4)!important}
/* subtle CRT overlay */
.stApp:after{content:'';position:fixed;inset:0;z-index:100;pointer-events:none;opacity:.12;background-image:repeating-linear-gradient(0deg,transparent 0,transparent 2px,rgba(0,0,0,.45) 2px,rgba(0,0,0,.45) 4px)}
@keyframes rf-glitch{0%,92%,100%{transform:none}94%{transform:translateX(-2px);text-shadow:2px 0 var(--rf-cyan),-2px 0 var(--rf-magenta)}96%{transform:translateX(2px);text-shadow:-2px 0 var(--rf-blue),2px 0 var(--rf-pink)}}
@media(prefers-reduced-motion:reduce){.hero-main{animation:none!important}[data-testid="stButton"] button,[data-testid="stDownloadButton"] button{transition:none!important}}
</style>
""",
    unsafe_allow_html=True,
)

st.markdown(
    """
<div class="holohero">
 <div class="hero-eyebrow">NEXUS // UNIVERSAL DATA LAB</div>
 <div class="hero-main">DATA INTELLIGENCE</div>
 <div class="hero-sub">Schema-aware analytics for CSV, Excel, and MySQL datasets</div>
</div>
""",
    unsafe_allow_html=True,
)


# ----- Database connection (configured through environment variables) -----

# ----- Secure database configuration -----

def _get_setting(name, default=None):
    try:
        value = st.secrets.get(name, None)
    except Exception:
        value = None

    if value is not None:
        return value

    return os.getenv(name, default)


def _db_settings():
    return dict(
        host=_get_setting("MYSQL_HOST", "127.0.0.1"),
        port=int(_get_setting("MYSQL_PORT", "3307")),
        username=_get_setting("MYSQL_USER", "root"),
        password=_get_setting("MYSQL_PASSWORD"),
        database=_get_setting("MYSQL_DATABASE", "gaming_db"),
    )




@st.cache_resource
def get_engine():
    settings = _db_settings()

    # Enable verified TLS for TiDB Cloud.
    is_cloud = settings["host"] not in (
        "127.0.0.1",
        "localhost",
        "::1",
    )

    query = (
        {
            "ssl_verify_cert": "true",
            "ssl_verify_identity": "true",
        }
        if is_cloud
        else {}
    )

    url = URL.create(
        "mysql+pymysql",
        **settings,
        query=query,
    )

    return create_engine(
        url,
        pool_pre_ping=True,
        pool_recycle=300,
    )



@st.cache_data(ttl=60, show_spinner="Reading table...")
def read_mysql_table(table):
    # pandas quotes the table name itself, so no hand-built SQL is needed
    return pd.read_sql_table(table, get_engine())


# ----- Data source -----
st.sidebar.markdown("## ◈ DATA INPUT")
source = st.sidebar.radio("Choose data source", ["Gaming database (MySQL)", "Upload CSV / Excel"])
df = None

if source == "Gaming database (MySQL)":
    try:
        table_names = inspect(get_engine()).get_table_names()
        if not table_names:
            st.sidebar.warning(
                "Connected, but the database has no tables yet. "
                "Load data with scripts/load_csv_to_mysql.py or switch to upload mode."
            )
        else:
            tablename = st.sidebar.selectbox("Table", table_names)
            df = read_mysql_table(tablename)
            st.sidebar.success(f"Loaded {len(df):,} rows")
    except Exception as e:
        st.sidebar.error("MySQL connection failed")
        st.sidebar.caption("Start the database (docker compose up -d mysql) or switch to upload mode.")
        with st.sidebar.expander("Error details"):
            st.code(str(e))
else:
    uploaded = st.sidebar.file_uploader("Upload a dataset", type=["csv", "xlsx", "xls"])
    if uploaded is not None:
        try:
            if uploaded.name.lower().endswith((".xlsx", ".xls")):
                xl = pd.ExcelFile(uploaded)
                sheet = st.sidebar.selectbox("Sheet", xl.sheet_names)
                df = xl.parse(sheet)
            else:
                df = pd.read_csv(uploaded)
            st.sidebar.success(f"Loaded {len(df):,} rows · {len(df.columns)} columns")
        except Exception as e:
            st.sidebar.error(f"File read error: {e}")

if df is None:
    st.info(
        "Select a MySQL table or upload a CSV/Excel file to begin. "
        "This dashboard auto-detects numeric, categorical and date columns."
    )
    st.stop()
if df.empty:
    st.warning("Dataset is empty.")
    st.stop()

# ----- Working copy and column detection -----
df = df.copy()
df.columns = [str(c) for c in df.columns]
numeric_cols = df.select_dtypes(include=np.number).columns.tolist()
categorical_cols = [
    c
    for c in df.columns
    if c not in numeric_cols and (df[c].nunique(dropna=True) <= 100 or df[c].dtype == "object")
]

date_cols = []
with warnings.catch_warnings():
    warnings.simplefilter("ignore")  # pandas warns about mixed formats while probing
    for c in df.columns:
        if c in numeric_cols or df[c].dtype == bool:
            continue
        parsed = pd.to_datetime(df[c], errors="coerce")
        if parsed.notna().mean() >= 0.65 and parsed.nunique() > 1:
            date_cols.append(c)
            df[c] = parsed

# ----- Sidebar filters -----
st.sidebar.markdown("---")
st.sidebar.markdown("## ◈ FILTERS")
st.sidebar.caption(
    f"General filters (optional). Columns with more than {FILTER_MAX_CARDINALITY} distinct values are not offered."
)
filter_candidates = [c for c in categorical_cols if df[c].nunique(dropna=True) <= FILTER_MAX_CARDINALITY]
filter_cols = st.sidebar.multiselect("Filter columns", filter_candidates)

filtered = df.copy()
for col in filter_cols:
    series = filtered[col]
    values = sorted(series.dropna().unique().tolist(), key=lambda x: str(x))
    options = values + ([MISSING_LABEL] if series.isna().any() else [])
    chosen = st.sidebar.multiselect(col, options, default=options, key=f"flt_{col}")
    keep = series.isin([v for v in chosen if v != MISSING_LABEL])
    if MISSING_LABEL in chosen:
        keep = keep | series.isna()  # missing values are kept only when "(missing)" is selected
    filtered = filtered[keep]

date_col = None
if date_cols:
    date_col = st.sidebar.selectbox("Date column (optional)", ["None"] + date_cols)
    if date_col != "None" and filtered[date_col].notna().any():
        date_min = filtered[date_col].min().date()
        date_max = filtered[date_col].max().date()
        dr = st.sidebar.date_input(
            "Date range",
            value=(date_min, date_max),
            min_value=date_min,
            max_value=date_max,
            key=f"date_filter_{date_col}",
        )
        if isinstance(dr, (tuple, list)) and len(dr) == 2:
            filtered = filtered[filtered[date_col].dt.date.between(dr[0], dr[1])]

# ----- 01 Snapshot -----
st.markdown('<div class="hudline">01 / DATA SNAPSHOT</div>', unsafe_allow_html=True)
st.caption("All metrics below update as filters are changed.")
total_rows = len(filtered)
total_cols = len(filtered.columns)
null_count = int(filtered.isna().sum().sum())
cells = max(total_rows * max(total_cols, 1), 1)

k1, k2, k3, k4 = st.columns(4)
k1.metric("ROWS IN VIEW", f"{total_rows:,}", delta=f"{len(df):,} total rows")
k2.metric("DATA FIELDS", f"{total_cols:,}")
k3.metric("MISSING CELLS", f"{null_count:,}", delta=f"{(null_count / cells) * 100:.1f}% of view")
k4.metric("NUMERIC FIELDS", f"{len(numeric_cols):,}")

if filtered.empty:
    st.warning("No rows match the current filters. Adjust the sidebar filters to see charts.")
    st.stop()

# ----- 02 Visualizer -----
st.markdown('<div class="hudline">02 / HOLOGRAPHIC DATA VISUALIZER</div>', unsafe_allow_html=True)
tabs = st.tabs(["◈ CHART STUDIO", "◎ COLUMN PROFILE", "▤ DATA GRID", "⬡ DATA QUALITY"])

DARK_LAYOUT = dict(
    template="plotly_dark",
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(color=TEXT),
)

with tabs[0]:
    cc1, cc2, cc3 = st.columns(3)
    chart_type = cc1.selectbox("Chart type", ["Bar", "Line", "Area", "Scatter", "Histogram", "Box", "Pie", "Heatmap"])
    xcol = cc2.selectbox("X / Category", filtered.columns.tolist(), index=0)
    ychoices = numeric_cols if numeric_cols else filtered.columns.tolist()
    ycol = cc3.selectbox("Y / Value", ychoices, index=0)
    colorcol = st.selectbox("Color / Group (optional)", ["None"] + filtered.columns.tolist())
    color = None if colorcol == "None" else colorcol

    fig = None
    if chart_type == "Bar":
        fig = px.bar(filtered, x=xcol, y=ycol, color=color)
    elif chart_type == "Line":
        fig = px.line(filtered, x=xcol, y=ycol, color=color)
    elif chart_type == "Area":
        fig = px.area(filtered, x=xcol, y=ycol, color=color)
    elif chart_type == "Scatter":
        fig = px.scatter(filtered, x=xcol, y=ycol, color=color)
    elif chart_type == "Box":
        fig = px.box(filtered, x=xcol, y=ycol, color=color)
    elif chart_type == "Histogram":
        fig = px.histogram(filtered, x=xcol, color=color)
    elif chart_type == "Pie":
        pie_counts = filtered[xcol].value_counts().head(18).rename_axis("label").reset_index(name="count")
        fig = px.pie(pie_counts, names="label", values="count", hole=0.48)
    else:  # Heatmap
        numeric_for_corr = filtered.select_dtypes(include=np.number)
        if numeric_for_corr.shape[1] < 2:
            st.warning("Heatmap needs at least two numeric columns. Pick another chart type.")
        else:
            fig = px.imshow(numeric_for_corr.corr(), text_auto=".2f", aspect="auto")

    if fig is not None:
        fig.update_layout(
            **DARK_LAYOUT,
            title_font=dict(color=CYAN, size=18),
            colorway=[CYAN, "#FF006E", AMBER, VIOLET, "#0080FF"],
            height=470,
            margin=dict(l=10, r=10, t=50, b=10),
        )
        st.plotly_chart(fig)
    st.caption(
        "Tip: For Bar/Line/Area/Scatter/Box, choose meaningful X and numeric Y columns. "
        "Pie/Histogram/Heatmap use their own rules."
    )

with tabs[1]:
    st.markdown("#### Column profile")
    profile = pd.DataFrame(
        {
            "column": filtered.columns,
            "type": filtered.dtypes.astype(str).values,
            "non-null": filtered.notna().sum().values,
            "missing": filtered.isna().sum().values,
            "unique": filtered.nunique(dropna=True).values,
        }
    )
    st.dataframe(profile, hide_index=True)
    if numeric_cols:
        choose_num = st.selectbox("Numeric field to inspect", numeric_cols)
        vals = pd.to_numeric(filtered[choose_num], errors="coerce").dropna()
        p1, p2, p3, p4 = st.columns(4)
        p1.metric("Mean", f"{vals.mean():,.3f}" if len(vals) else "—")
        p2.metric("Median", f"{vals.median():,.3f}" if len(vals) else "—")
        p3.metric("Min", f"{vals.min():,.3f}" if len(vals) else "—")
        p4.metric("Max", f"{vals.max():,.3f}" if len(vals) else "—")
        hist = px.histogram(filtered, x=choose_num, nbins=35, title=f"Distribution · {choose_num}")
        hist.update_layout(**DARK_LAYOUT, colorway=[CYAN, AMBER], height=360)
        st.plotly_chart(hist)

with tabs[2]:
    st.markdown("#### Browse filtered records")
    search = st.text_input("Search across visible fields", placeholder="Search value...")
    grid = filtered
    if search:
        # regex=False: typing characters such as "(" must not crash the search
        mask = filtered.astype(str).apply(
            lambda s: s.str.contains(search, case=False, na=False, regex=False)
        ).any(axis=1)
        grid = filtered[mask]
    st.caption(f"{len(grid):,} rows displayed")
    st.dataframe(grid, height=480)
    st.download_button(
        "⬇ Export current view as CSV",
        grid.to_csv(index=False).encode("utf-8"),
        file_name="nexus_filtered_export.csv",
        mime="text/csv",
    )

with tabs[3]:
    st.markdown("#### Data quality scan")
    n_rows = max(len(filtered), 1)
    missing = filtered.isna().sum()
    quality = pd.DataFrame(
        {
            "column": filtered.columns,
            "missing": missing.values,
            "missing_%": (missing.values / n_rows * 100).round(2),
            "unique": filtered.nunique(dropna=True).values,
        }
    )
    st.dataframe(quality.sort_values("missing_%", ascending=False), hide_index=True)
    st.markdown("#### Missing-value visual")
    miss = missing[missing > 0].sort_values(ascending=False)
    if len(miss):
        mf = pd.DataFrame({"field": miss.index, "missing": miss.values})
        fig = px.bar(
            mf,
            x="field",
            y="missing",
            color="missing",
            title="Missing values per field",
            color_continuous_scale=["#19B9D0", "#FFB454"],
        )
        fig.update_layout(**DARK_LAYOUT, height=350)
        st.plotly_chart(fig)
    else:
        st.success("No missing values in the current filtered data.")

st.markdown("---")
st.markdown(
    "<div style='text-align:center;color:#668294;font-family:Orbitron;letter-spacing:2px;font-size:.72rem'>"
    "NEXUS UNIVERSAL DATA LAB · DATA INTELLIGENCE</div>",
    unsafe_allow_html=True,
)
