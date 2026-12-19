import streamlit as st
import pandas as pd
import io
import zipfile
from datetime import datetime
import plotly.express as px
import plotly.graph_objects as go

# ─────────────────────────────────────────────
# PAGE CONFIG
# ─────────────────────────────────────────────
st.set_page_config(
    page_title="Student Activity Classifier",
    page_icon="🎓",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ─────────────────────────────────────────────
# CUSTOM CSS — Deep Navy + Saffron Academic Theme
# ─────────────────────────────────────────────
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=Playfair+Display:wght@700;900&family=DM+Sans:wght@300;400;500;600&display=swap');

:root {
    --navy: #0f1f3d;
    --navy-mid: #1a3560;
    --navy-light: #254a8a;
    --saffron: #f4a100;
    --saffron-light: #ffc94d;
    --cream: #fdf8f0;
    --white: #ffffff;
    --green: #2a9d4e;
    --red: #c0392b;
    --slate: #5d7096;
    --border: rgba(244,161,0,0.25);
    --card-bg: #162444;
}

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
    background-color: var(--navy) !important;
    color: var(--cream) !important;
}

/* Main background */
.stApp {
    background: linear-gradient(135deg, #0a1628 0%, #0f1f3d 50%, #0d1a33 100%) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #0d1a33 0%, #162444 100%) !important;
    border-right: 1px solid var(--border) !important;
}
[data-testid="stSidebar"] * { color: var(--cream) !important; }

/* Headers */
h1, h2, h3 { font-family: 'Playfair Display', serif !important; color: var(--saffron) !important; }

/* Hero banner */
.hero {
    background: linear-gradient(135deg, var(--navy-mid), var(--navy-light));
    border: 1px solid var(--border);
    border-radius: 16px;
    padding: 2.5rem 3rem;
    margin-bottom: 2rem;
    position: relative;
    overflow: hidden;
}
.hero::before {
    content: '🎓';
    font-size: 8rem;
    position: absolute;
    right: 2rem;
    top: 50%;
    transform: translateY(-50%);
    opacity: 0.07;
}
.hero h1 {
    font-size: 2.4rem !important;
    margin: 0 0 0.5rem 0 !important;
    line-height: 1.2 !important;
}
.hero p { color: var(--slate); font-size: 1rem; margin: 0; }

/* Metric cards */
.metric-row { display: flex; gap: 1rem; margin: 1.5rem 0; flex-wrap: wrap; }
.metric-card {
    flex: 1;
    min-width: 140px;
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 12px;
    padding: 1.2rem 1.5rem;
    text-align: center;
}
.metric-card .num {
    font-family: 'Playfair Display', serif;
    font-size: 2.2rem;
    font-weight: 900;
    color: var(--saffron);
    line-height: 1;
}
.metric-card .lbl {
    font-size: 0.75rem;
    color: var(--slate);
    text-transform: uppercase;
    letter-spacing: 0.08em;
    margin-top: 0.3rem;
}

/* Tag badges */
.tag-co { background: #1a4a8a; color: #7eb8ff; border-radius: 20px; padding: 2px 10px; font-size: 0.78rem; font-weight: 600; }
.tag-extra { background: #2a4a1a; color: #7dce7d; border-radius: 20px; padding: 2px 10px; font-size: 0.78rem; font-weight: 600; }
.tag-other { background: #4a3a1a; color: #e0b960; border-radius: 20px; padding: 2px 10px; font-size: 0.78rem; font-weight: 600; }

/* File uploader */
[data-testid="stFileUploader"] {
    background: var(--card-bg) !important;
    border: 2px dashed var(--border) !important;
    border-radius: 12px !important;
    padding: 1rem !important;
}

/* Buttons */
.stButton > button {
    background: linear-gradient(135deg, var(--saffron), var(--saffron-light)) !important;
    color: var(--navy) !important;
    font-weight: 700 !important;
    border: none !important;
    border-radius: 8px !important;
    padding: 0.6rem 1.5rem !important;
    font-family: 'DM Sans', sans-serif !important;
    transition: all 0.2s ease !important;
}
.stButton > button:hover { filter: brightness(1.1); transform: translateY(-1px); }

/* Download buttons */
.stDownloadButton > button {
    background: var(--card-bg) !important;
    color: var(--saffron) !important;
    border: 1px solid var(--border) !important;
    border-radius: 8px !important;
    font-weight: 600 !important;
}

/* Tabs */
[data-baseweb="tab-list"] { background: var(--card-bg) !important; border-radius: 10px; padding: 4px; }
[data-baseweb="tab"] { color: var(--slate) !important; border-radius: 8px !important; }
[aria-selected="true"] { background: var(--navy-light) !important; color: var(--saffron) !important; }

/* Selectbox */
[data-testid="stSelectbox"] > div { background: var(--card-bg) !important; border-color: var(--border) !important; }

/* Dataframe */
[data-testid="stDataFrame"] { border: 1px solid var(--border); border-radius: 10px; overflow: hidden; }

/* Section label */
.section-label {
    font-size: 0.7rem;
    font-weight: 700;
    text-transform: uppercase;
    letter-spacing: 0.12em;
    color: var(--saffron);
    margin-bottom: 0.6rem;
}

/* Info box */
.info-box {
    background: rgba(244,161,0,0.08);
    border-left: 3px solid var(--saffron);
    border-radius: 0 8px 8px 0;
    padding: 0.8rem 1.2rem;
    margin: 1rem 0;
    font-size: 0.9rem;
}

/* File chip */
.file-chip {
    display: inline-block;
    background: var(--card-bg);
    border: 1px solid var(--border);
    border-radius: 20px;
    padding: 4px 14px;
    font-size: 0.8rem;
    margin: 3px;
    color: var(--cream);
}

hr { border-color: var(--border) !important; }

/* Expander */
[data-testid="stExpander"] {
    background: var(--card-bg) !important;
    border: 1px solid var(--border) !important;
    border-radius: 10px !important;
}
</style>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# CLASSIFICATION CONFIG
# ─────────────────────────────────────────────
DEFAULT_CO_CURRICULAR = [
    "hackathon", "workshop", "coding", "technical", "paper", "seminar",
    "conference", "quiz", "project", "presentation", "internship",
    "certification", "webinar", "competition", "debate", "robotics",
    "circuit", "programming", "algorithm", "data", "ai", "machine learning"
]

DEFAULT_EXTRA_CO_CURRICULAR = [
    "sports", "cricket", "football", "volleyball", "basketball", "badminton",
    "chess", "athletics", "swimming", "cultural", "dance", "music", "drama",
    "ncc", "nss", "yoga", "marathon", "tournament", "singing", "art", "painting",
    "photography", "film", "theatre", "fest", "rally"
]

EXPECTED_COLS = [
    "PRN", "Name", "Class", "Academic Year",
    "Name of the Event/Competition", "Position secured", "Date", "Document"
]

# ─────────────────────────────────────────────
# HELPERS
# ─────────────────────────────────────────────
def classify_activity(event_name, co_kw, extra_kw):
    name = str(event_name).lower()
    for word in co_kw:
        if word.lower() in name:
            return "Co-Curricular"
    for word in extra_kw:
        if word.lower() in name:
            return "Extra-Co-Curricular"
    return "Other"

def load_file(uploaded_file):
    name = uploaded_file.name.lower()
    if name.endswith(".xlsx") or name.endswith(".xls"):
        return pd.read_excel(uploaded_file)
    elif name.endswith(".csv"):
        return pd.read_csv(uploaded_file)
    return None

def df_to_csv_bytes(df):
    return df.to_csv(index=False).encode("utf-8")

def df_to_excel_bytes(df):
    buf = io.BytesIO()
    with pd.ExcelWriter(buf, engine="openpyxl") as w:
        df.to_excel(w, index=False, sheet_name="Data")
    return buf.getvalue()

def make_zip(dfs_dict):
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w", zipfile.ZIP_DEFLATED) as zf:
        for fname, df in dfs_dict.items():
            zf.writestr(fname, df.to_csv(index=False))
    return buf.getvalue()

def color_activity(val):
    colors = {
        "Co-Curricular": "background-color:#1a3a6a; color:#a8d4ff",
        "Extra-Co-Curricular": "background-color:#1a3a1a; color:#90ee90",
        "Other": "background-color:#3a2a0a; color:#ffd280",
    }
    return colors.get(val, "")

# ─────────────────────────────────────────────
# SESSION STATE
# ─────────────────────────────────────────────
if "co_kw" not in st.session_state:
    st.session_state.co_kw = list(DEFAULT_CO_CURRICULAR)
if "extra_kw" not in st.session_state:
    st.session_state.extra_kw = list(DEFAULT_EXTRA_CO_CURRICULAR)
if "all_results" not in st.session_state:
    st.session_state.all_results = {}

# ─────────────────────────────────────────────
# SIDEBAR — Keyword Manager
# ─────────────────────────────────────────────
with st.sidebar:
    st.markdown("### ⚙️ Keyword Configuration")
    st.markdown("---")

    with st.expander("📘 Co-Curricular Keywords", expanded=False):
        co_text = st.text_area(
            "One keyword per line",
            value="\n".join(st.session_state.co_kw),
            height=200,
            key="co_text_area"
        )
        if st.button("Update Co-Curricular"):
            st.session_state.co_kw = [k.strip() for k in co_text.splitlines() if k.strip()]
            st.success(f"✅ {len(st.session_state.co_kw)} keywords saved")

    with st.expander("🟢 Extra-Co-Curricular Keywords", expanded=False):
        extra_text = st.text_area(
            "One keyword per line",
            value="\n".join(st.session_state.extra_kw),
            height=200,
            key="extra_text_area"
        )
        if st.button("Update Extra-Co-Curricular"):
            st.session_state.extra_kw = [k.strip() for k in extra_text.splitlines() if k.strip()]
            st.success(f"✅ {len(st.session_state.extra_kw)} keywords saved")

    if st.button("🔄 Reset to Defaults"):
        st.session_state.co_kw = list(DEFAULT_CO_CURRICULAR)
        st.session_state.extra_kw = list(DEFAULT_EXTRA_CO_CURRICULAR)
        st.rerun()

    st.markdown("---")
    st.markdown(f"<div class='section-label'>Active Keywords</div>", unsafe_allow_html=True)
    st.markdown(f"📘 Co-Curricular: **{len(st.session_state.co_kw)}**")
    st.markdown(f"🟢 Extra-Co-Curricular: **{len(st.session_state.extra_kw)}**")
    st.markdown("---")
    st.markdown("<div style='color:#5d7096;font-size:0.78rem;'>Student Activity Classification System v1.0<br/>Supports .xlsx, .xls, .csv</div>", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# HERO
# ─────────────────────────────────────────────
st.markdown("""
<div class="hero">
    <h1>Student Activity Classification System</h1>
    <p>Upload one or multiple files · Auto-classify activities · Analyze & export results</p>
</div>
""", unsafe_allow_html=True)

# ─────────────────────────────────────────────
# FILE UPLOAD
# ─────────────────────────────────────────────
st.markdown("<div class='section-label'>📁 Upload Activity Records</div>", unsafe_allow_html=True)
uploaded_files = st.file_uploader(
    "Drop Excel or CSV files here (multiple files supported)",
    type=["xlsx", "xls", "csv"],
    accept_multiple_files=True,
    label_visibility="collapsed"
)

if uploaded_files:
    st.markdown(f"<div class='info-box'>📎 <strong>{len(uploaded_files)} file(s) loaded</strong> — Click <em>Run Classification</em> to process</div>", unsafe_allow_html=True)
    cols = st.columns(min(len(uploaded_files), 4))
    for i, f in enumerate(uploaded_files):
        cols[i % 4].markdown(f"<span class='file-chip'>📄 {f.name}</span>", unsafe_allow_html=True)

    col_run, col_clear = st.columns([2, 1])
    with col_run:
        run_clicked = st.button("▶ Run Classification", use_container_width=True)
    with col_clear:
        if st.button("🗑 Clear Results", use_container_width=True):
            st.session_state.all_results = {}
            st.rerun()

    if run_clicked:
        st.session_state.all_results = {}
        errors = []
        with st.spinner("Classifying activities..."):
            for uf in uploaded_files:
                try:
                    df = load_file(uf)
                    if df is None:
                        errors.append(f"{uf.name}: unsupported format")
                        continue

                    # Find event column flexibly
                    event_col = None
                    for col in df.columns:
                        if "event" in col.lower() or "competition" in col.lower() or "activity" in col.lower():
                            event_col = col
                            break

                    if event_col is None:
                        errors.append(f"{uf.name}: could not find an 'Event/Competition' column")
                        continue

                    df["Activity Type"] = df[event_col].apply(
                        lambda x: classify_activity(x, st.session_state.co_kw, st.session_state.extra_kw)
                    )
                    st.session_state.all_results[uf.name] = {"df": df, "event_col": event_col}
                except Exception as e:
                    errors.append(f"{uf.name}: {str(e)}")

        if errors:
            for e in errors:
                st.error(e)

        if st.session_state.all_results:
            st.success(f"✅ Classified {len(st.session_state.all_results)} file(s) successfully!")

# ─────────────────────────────────────────────
# RESULTS
# ─────────────────────────────────────────────
if st.session_state.all_results:
    st.markdown("---")

    # ── Aggregate stats ──
    all_dfs = [v["df"] for v in st.session_state.all_results.values()]
    combined = pd.concat(all_dfs, ignore_index=True)
    total = len(combined)
    co_count = (combined["Activity Type"] == "Co-Curricular").sum()
    extra_count = (combined["Activity Type"] == "Extra-Co-Curricular").sum()
    other_count = (combined["Activity Type"] == "Other").sum()

    st.markdown(f"""
    <div class="metric-row">
        <div class="metric-card"><div class="num">{total}</div><div class="lbl">Total Records</div></div>
        <div class="metric-card"><div class="num" style="color:#7eb8ff">{co_count}</div><div class="lbl">Co-Curricular</div></div>
        <div class="metric-card"><div class="num" style="color:#7dce7d">{extra_count}</div><div class="lbl">Extra-Co-Curricular</div></div>
        <div class="metric-card"><div class="num" style="color:#e0b960">{other_count}</div><div class="lbl">Other / Unclassified</div></div>
        <div class="metric-card"><div class="num">{len(st.session_state.all_results)}</div><div class="lbl">Files Processed</div></div>
    </div>
    """, unsafe_allow_html=True)

    # ── File selector (multi-file) ──
    file_names = list(st.session_state.all_results.keys())
    view_options = ["📊 All Files Combined"] + file_names
    selected_view = st.selectbox("View data from:", view_options)

    if selected_view == "📊 All Files Combined":
        active_df = combined
    else:
        active_df = st.session_state.all_results[selected_view]["df"]

    # ── Tabs ──
    tab1, tab2, tab3, tab4 = st.tabs(["📋 Data Table", "📈 Analytics", "📤 Export", "🔍 Search & Filter"])

    # ── Tab 1: Data Table ──
    with tab1:
        filter_type = st.selectbox(
            "Filter by Activity Type",
            ["All", "Co-Curricular", "Extra-Co-Curricular", "Other"]
        )
        view_df = active_df if filter_type == "All" else active_df[active_df["Activity Type"] == filter_type]

        st.markdown(f"<div style='color:#5d7096;font-size:0.85rem;margin-bottom:0.5rem;'>{len(view_df)} records</div>", unsafe_allow_html=True)

        styled = view_df.style.applymap(color_activity, subset=["Activity Type"])
        st.dataframe(styled, use_container_width=True, height=420)

    # ── Tab 2: Analytics ──
    with tab2:
        col_a, col_b = st.columns(2)

        with col_a:
            pie_data = active_df["Activity Type"].value_counts().reset_index()
            pie_data.columns = ["Type", "Count"]
            fig_pie = px.pie(
                pie_data, names="Type", values="Count",
                title="Activity Distribution",
                color="Type",
                color_discrete_map={
                    "Co-Curricular": "#4a90d9",
                    "Extra-Co-Curricular": "#4caf70",
                    "Other": "#f4a100"
                },
                hole=0.45
            )
            fig_pie.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#fdf8f0",
                title_font_family="Playfair Display",
                legend=dict(bgcolor="rgba(0,0,0,0)")
            )
            st.plotly_chart(fig_pie, use_container_width=True)

        with col_b:
            if selected_view == "📊 All Files Combined" and len(file_names) > 1:
                # Per-file bar
                bars = []
                for fname, val in st.session_state.all_results.items():
                    vc = val["df"]["Activity Type"].value_counts()
                    bars.append({"File": fname[:20], **vc.to_dict()})
                bar_df = pd.DataFrame(bars).fillna(0)
                fig_bar = px.bar(
                    bar_df, x="File",
                    y=[c for c in ["Co-Curricular","Extra-Co-Curricular","Other"] if c in bar_df.columns],
                    title="Per-File Breakdown",
                    barmode="stack",
                    color_discrete_map={
                        "Co-Curricular": "#4a90d9",
                        "Extra-Co-Curricular": "#4caf70",
                        "Other": "#f4a100"
                    }
                )
            else:
                # Class-wise if available
                class_col = next((c for c in active_df.columns if "class" in c.lower()), None)
                if class_col:
                    class_data = active_df.groupby([class_col, "Activity Type"]).size().reset_index(name="Count")
                    fig_bar = px.bar(
                        class_data, x=class_col, y="Count", color="Activity Type",
                        title="Class-wise Breakdown", barmode="group",
                        color_discrete_map={
                            "Co-Curricular": "#4a90d9",
                            "Extra-Co-Curricular": "#4caf70",
                            "Other": "#f4a100"
                        }
                    )
                else:
                    counts = active_df["Activity Type"].value_counts().reset_index()
                    counts.columns = ["Type", "Count"]
                    fig_bar = px.bar(
                        counts, x="Type", y="Count", color="Type",
                        title="Activity Count",
                        color_discrete_map={
                            "Co-Curricular": "#4a90d9",
                            "Extra-Co-Curricular": "#4caf70",
                            "Other": "#f4a100"
                        }
                    )

            fig_bar.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#fdf8f0",
                title_font_family="Playfair Display",
                legend=dict(bgcolor="rgba(0,0,0,0)"),
                xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
                yaxis=dict(gridcolor="rgba(255,255,255,0.05)")
            )
            st.plotly_chart(fig_bar, use_container_width=True)

        # Year-wise if available
        year_col = next((c for c in active_df.columns if "year" in c.lower() or "academic" in c.lower()), None)
        if year_col:
            year_data = active_df.groupby([year_col, "Activity Type"]).size().reset_index(name="Count")
            fig_year = px.line(
                year_data, x=year_col, y="Count", color="Activity Type",
                title="Year-wise Trend", markers=True,
                color_discrete_map={
                    "Co-Curricular": "#4a90d9",
                    "Extra-Co-Curricular": "#4caf70",
                    "Other": "#f4a100"
                }
            )
            fig_year.update_layout(
                paper_bgcolor="rgba(0,0,0,0)",
                plot_bgcolor="rgba(0,0,0,0)",
                font_color="#fdf8f0",
                title_font_family="Playfair Display",
                legend=dict(bgcolor="rgba(0,0,0,0)"),
                xaxis=dict(gridcolor="rgba(255,255,255,0.05)"),
                yaxis=dict(gridcolor="rgba(255,255,255,0.05)")
            )
            st.plotly_chart(fig_year, use_container_width=True)

    # ── Tab 3: Export ──
    with tab3:
        st.markdown("#### Export Options")
        st.markdown("Download classified data as CSV or Excel. Use the ZIP option to export all files at once.")

        export_target = st.radio("Export from:", ["Current view", "Each file separately (ZIP)"], horizontal=True)

        if export_target == "Current view":
            col1, col2, col3 = st.columns(3)
            for atype, col in zip(["Co-Curricular", "Extra-Co-Curricular", "Other"], [col1, col2, col3]):
                sub = active_df[active_df["Activity Type"] == atype]
                slug = atype.lower().replace("-","_").replace(" ","_")
                with col:
                    st.markdown(f"**{atype}** ({len(sub)} records)")
                    st.download_button(
                        f"⬇ Download CSV",
                        data=df_to_csv_bytes(sub),
                        file_name=f"{slug}_{datetime.now():%Y%m%d}.csv",
                        mime="text/csv",
                        key=f"dl_{slug}"
                    )

            st.markdown("---")
            st.markdown("**Full classified data (Excel)**")
            st.download_button(
                "⬇ Download Full Excel",
                data=df_to_excel_bytes(active_df),
                file_name=f"classified_activities_{datetime.now():%Y%m%d}.xlsx",
                mime="application/vnd.openxmlformats-officedocument.spreadsheetml.sheet"
            )

        else:
            zip_data = {}
            for fname, val in st.session_state.all_results.items():
                base = fname.rsplit(".", 1)[0]
                zip_data[f"{base}_classified.csv"] = val["df"]
            st.download_button(
                "⬇ Download All Files (ZIP)",
                data=make_zip(zip_data),
                file_name=f"classified_activities_{datetime.now():%Y%m%d}.zip",
                mime="application/zip"
            )

    # ── Tab 4: Search & Filter ──
    with tab4:
        st.markdown("#### Search Records")
        search_col1, search_col2 = st.columns([3, 1])
        with search_col1:
            search_q = st.text_input("Search by name, event, class, PRN…", placeholder="Type to search...")
        with search_col2:
            search_type = st.selectbox("Activity Type", ["All", "Co-Curricular", "Extra-Co-Curricular", "Other"], key="search_type")

        results = active_df.copy()
        if search_q:
            mask = results.apply(lambda row: search_q.lower() in " ".join(str(v) for v in row.values).lower(), axis=1)
            results = results[mask]
        if search_type != "All":
            results = results[results["Activity Type"] == search_type]

        st.markdown(f"<div style='color:#5d7096;font-size:0.85rem;margin-bottom:0.5rem;'>{len(results)} result(s)</div>", unsafe_allow_html=True)
        styled2 = results.style.applymap(color_activity, subset=["Activity Type"])
        st.dataframe(styled2, use_container_width=True, height=400)

        if len(results) > 0:
            st.download_button(
                "⬇ Download Search Results",
                data=df_to_csv_bytes(results),
                file_name="search_results.csv",
                mime="text/csv"
            )

elif not uploaded_files:
    st.markdown("""
    <div style="text-align:center; padding:3rem; color:#5d7096;">
        <div style="font-size:3.5rem; margin-bottom:1rem;">📂</div>
        <div style="font-family:'Playfair Display',serif; font-size:1.4rem; color:#f4a100; margin-bottom:0.5rem;">No Files Uploaded Yet</div>
        <div>Upload one or more Excel / CSV files above to begin classification</div>
    </div>
    """, unsafe_allow_html=True)
