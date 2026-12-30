import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

# =========================
# PAGE CONFIGURATION
# =========================
st.set_page_config(
    page_title="Hotel Noël | Performance Dashboard",
    page_icon="🎄",
    layout="wide",
    initial_sidebar_state="expanded"
)

# =========================
# LUXURY CHRISTMAS THEME
# =========================
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background-color: #F8F5F0;
    color: #38252A;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 2rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: linear-gradient(180deg, #4A1D2A, #642A39);
}

[data-testid="stSidebar"] * {
    color: #FFF9F0;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] section {
    background: #FFF9F0;
    border: 1px dashed #C6A15B;
    border-radius: 12px;
}

[data-testid="stSidebar"] [data-testid="stFileUploader"] section * {
    color: #4A1D2A !important;
}

.hero {
    background: linear-gradient(115deg, #4A1D2A, #682C3B);
    border: 1px solid #C6A15B;
    border-radius: 18px;
    padding: 27px 30px;
    margin-bottom: 22px;
    color: #FFF9F0;
}

.hero h1 {
    color: #FFF9F0;
    font-size: 31px;
    margin: 7px 0;
    font-weight: 800;
}

.hero p {
    color: #E9DAD4;
    margin-bottom: 0;
    font-size: 14px;
}

.eyebrow {
    color: #D9BB79;
    font-size: 11px;
    letter-spacing: 2px;
    font-weight: 700;
}

.section-title {
    color: #4A1D2A;
    font-size: 21px;
    font-weight: 800;
    margin: 22px 0 12px;
}

.kpi {
    background: #FFFCF7;
    border: 1px solid #E7DCCB;
    border-radius: 15px;
    padding: 18px;
    min-height: 125px;
    box-shadow: 0 4px 15px rgba(74,29,42,0.04);
}

.kpi-label {
    color: #78665E;
    font-size: 11px;
    font-weight: 700;
    letter-spacing: .5px;
}

.kpi-value {
    color: #4A1D2A;
    font-size: 27px;
    font-weight: 800;
    margin-top: 10px;
}

.kpi-note {
    color: #8D7C70;
    font-size: 11px;
    margin-top: 3px;
}

.gold-line {
    height: 2px;
    background: linear-gradient(90deg, #C6A15B, #E8D9B6, transparent);
    margin: 15px 0;
}

div[data-testid="stMetric"] {
    background: #FFFCF7;
    border: 1px solid #E7DCCB;
    padding: 17px;
    border-radius: 15px;
}

div[data-testid="stMetricLabel"] {
    color: #78665E;
}

div[data-testid="stMetricValue"] {
    color: #4A1D2A;
    font-weight: 800;
}

.stTabs [data-baseweb="tab-list"] {
    gap: 8px;
}

.stTabs [data-baseweb="tab"] {
    background: #EFE7DF;
    border-radius: 9px 9px 0 0;
    padding: 9px 14px;
}

.stTabs [aria-selected="true"] {
    background: #E4D1C9 !important;
}

div[data-testid="stAlert"] {
    border-radius: 12px;
}

[data-testid="stMain"] [data-testid="stWidgetLabel"] *,
[data-testid="stMain"] [data-testid="stMetricLabel"] * {
    color: #4A1D2A !important;
}

footer {
    visibility: hidden;
}

/* tema burgundy dan emas, tanpa putih */
.stApp, [data-testid="stHeader"] { background: #4A1D2A !important; }
[data-testid="stSidebar"] { background: #3A1420 !important; border-right: 2px solid #C6A15B; }
.hero { background: #3A1420; }
[data-testid="stMain"] .section-title, [data-testid="stMain"] h1, [data-testid="stMain"] h4,
[data-testid="stMain"] li, [data-testid="stMain"] li strong,
[data-testid="stMain"] [data-testid="stWidgetLabel"] *, [data-testid="stCaptionContainer"] * { color: #F3E2B8 !important; }
.kpi, div[data-testid="stMetric"], [data-testid="stTable"] table { background: #E3C887 !important; border-color: #C6A15B !important; }
[data-testid="stMain"] div[data-testid="stMetric"] *, [data-testid="stMain"] [data-testid="stTable"] *,
.kpi * { color: #4A1D2A !important; }
[data-testid="stTable"] th, [data-testid="stTable"] td { border-color: #B8924A !important; }
[data-baseweb="select"] > div, [data-baseweb="popover"] ul, .stDownloadButton button { background: #E3C887 !important; }
[data-baseweb="select"] *, [data-baseweb="popover"] li, .stDownloadButton button * { color: #4A1D2A !important; }
[data-testid="stSidebar"] [data-testid="stFileUploader"] section { background: #E3C887; }
[data-testid="stSidebar"] [data-testid="stFileUploader"] button { background: #4A1D2A !important; }
[data-testid="stSidebar"] [data-testid="stFileUploader"] button * { color: #F3E2B8 !important; }
[data-testid="stDataFrame"] { filter: sepia(1) saturate(1.4) brightness(.92); }
[data-testid="stSelectbox"] div, [data-testid="stSelectbox"] input {
    background-color: #E3C887 !important; color: #4A1D2A !important; }
[data-testid="stSelectbox"] svg { fill: #4A1D2A !important; }
[data-testid="stSelectboxVirtualDropdown"], [role="listbox"], [role="option"] {
    background-color: #E3C887 !important; color: #4A1D2A !important; }
[data-testid="stSelectbox"] [data-testid="stWidgetLabel"],
[data-testid="stSelectbox"] [data-testid="stWidgetLabel"] div {
    background-color: transparent !important; color: #F3E2B8 !important; }
</style>
""", unsafe_allow_html=True)


# =========================
# HELPER FUNCTIONS
# =========================
def find_col(df, candidates):
    columns = {
        str(c).strip().lower(): c
        for c in df.columns
    }

    for candidate in candidates:
        if candidate.lower() in columns:
            return columns[candidate.lower()]

    return None


def format_number(value):
    return f"{value:,.2f}"


def make_chart_white(fig):
    """Warna emas-burgundy dan jarak label agar tidak bertumpuk."""
    names = {"hotel_name": "Hotel", "market_segment": "Segmen pasar",
             "deposit_type": "Tipe deposit", "Cancellation Rate": "Pembatalan (%)",
             "Rate": "Pembatalan (%)"}
    fig.update_layout(
        paper_bgcolor="#E3C887", plot_bgcolor="#E3C887",
        font=dict(color="#4A1D2A", size=13),
        title=dict(x=0.02, xanchor="left", font=dict(color="#4A1D2A", size=16)),
        margin=dict(l=20, r=30, t=70, b=30), height=430,
    )
    for axis in (fig.update_xaxes, fig.update_yaxes):
        axis(automargin=True, title_standoff=18, gridcolor="#C6A15B",
             tickfont_color="#4A1D2A", title_font_color="#4A1D2A")
    fig.for_each_xaxis(lambda a: a.update(title_text=names.get(a.title.text, a.title.text)))
    fig.for_each_yaxis(lambda a: a.update(title_text=names.get(a.title.text, a.title.text)))
    # grafik batang mendatar: nama kategori sudah jelas, judul sumbu dibuang
    if any(getattr(t, "orientation", None) == "h" for t in fig.data):
        fig.update_yaxes(title_text="")
    if fig.layout.title.text:
        fig.update_layout(title_text=fig.layout.title.text
                          .replace("market_segment", "Market Segment")
                          .replace("deposit_type", "Deposit Type"))
    return fig


# =========================
# SIDEBAR AND NAVIGATION
# =========================
with st.sidebar:
    st.markdown("# 🎄 Hotel Noël")
    st.caption("✦ A little luxury in every detail")
    st.markdown("---")

    st.markdown("### 🗂️ HOTEL DATA")

    uploaded_file = st.file_uploader(
        "Upload hotel CSV",
        type=["csv"]
    )

    st.markdown("---")
    st.markdown("### ✨ NAVIGATION")

    page = st.radio(
        "Pilih halaman",
        [
            "🎯 KPI",
            "🏠 Overview",
            "🎄 Cancellation Analysis",
            "💰 ADR Analysis",
            "📋 Booking Data",
            "🤖 Prediksi & Rekomendasi"
        ],
        label_visibility="collapsed",
        key="hotel_navigation"
    )

    st.markdown("---")
    st.markdown(
        "<div style='text-align:center;color:#D9BB79'>"
        "✦ ❄ ✧ 🎄 ✧ ❄ ✦"
        "</div>",
        unsafe_allow_html=True
    )
    st.caption("Season's Greetings · Hotel Analytics")


# =========================
# MAIN HEADER
# =========================
st.markdown("""
<div class="hero">
    <div class="eyebrow">✦ HOTEL BUSINESS INTELLIGENCE ✦</div>
    <h1>Hotel Performance Dashboard 🎄</h1>
    <p>
        Analyze reservations, cancellation patterns,
        and average daily room rates.
    </p>
    <div class="gold-line"></div>
    <div style="color:#D9BB79;font-size:12px">
        ✧ Elegant insights for better hotel decisions ✧
    </div>
</div>
""", unsafe_allow_html=True)


# =========================
# LOAD DATA
# =========================
@st.cache_data
def load_default():
    folder = Path(__file__).parent
    for name in ("data_dashboard.zip", "data_dashboard.csv"):
        if (folder / name).exists():
            return pd.read_csv(folder / name)
    return None


try:
    df = pd.read_csv(uploaded_file) if uploaded_file is not None else load_default()
except Exception as error:
    st.error(f"File CSV gagal dibaca: {error}")
    st.stop()

if df is None:
    st.info("File data_dashboard.zip belum ada. Upload CSV melalui sidebar.")
    st.stop()

if df.empty:
    st.warning("File CSV tidak memiliki data.")
    st.stop()


# =========================
# RECOGNIZE DATA COLUMNS
# =========================
hotel_col = find_col(df, ["hotel", "hotel_name"])
cancel_col = find_col(
    df, ["is_canceled", "is_cancelled", "canceled", "cancelled"]
)
adr_col = find_col(df, ["adr", "average_daily_rate"])
year_col = find_col(df, ["arrival_date_year", "arrival_year"])
segment_col = find_col(df, ["market_segment", "segment"])
deposit_col = find_col(df, ["deposit_type"])

data = df.copy()

if cancel_col:
    data["_cancel"] = (
        data[cancel_col]
        .astype(str)
        .str.strip()
        .str.lower()
        .map({
            "1": 1,
            "0": 0,
            "yes": 1,
            "no": 0,
            "true": 1,
            "false": 0
        })
    )

if adr_col:
    data["_adr"] = pd.to_numeric(
        data[adr_col], errors="coerce"
    )

if year_col:
    data["_year"] = pd.to_numeric(
        data[year_col], errors="coerce"
    )


# =========================
# FILTERS
# =========================
st.markdown(
    "<div class='section-title'>🔎 Filter Your Data</div>",
    unsafe_allow_html=True
)

filter1, filter2 = st.columns(2)

with filter1:
    if hotel_col:
        hotel_options = ["All Hotels"] + sorted(
            data[hotel_col].dropna().astype(str).unique().tolist()
        )

        selected_hotel = st.selectbox(
            "🏨 Select hotel",
            hotel_options
        )
    else:
        selected_hotel = "All Hotels"

with filter2:
    if year_col and data["_year"].notna().any():
        year_options = ["All Years"] + sorted(
            data["_year"].dropna().astype(int).unique().tolist()
        )

        selected_year = st.selectbox(
            "📅 Arrival year",
            year_options
        )
    else:
        selected_year = "All Years"


filtered = data.copy()

if hotel_col and selected_hotel != "All Hotels":
    filtered = filtered[
        filtered[hotel_col].astype(str) == selected_hotel
    ]

if year_col and selected_year != "All Years":
    filtered = filtered[
        filtered["_year"] == int(selected_year)
    ]


# =========================
# KPI CALCULATIONS
# =========================
total_bookings = len(filtered)

cancel_rate = None
completed_rate = None
average_adr = None

if "_cancel" in filtered:
    valid_cancel = filtered["_cancel"].dropna()

    if not valid_cancel.empty:
        cancel_rate = valid_cancel.mean() * 100
        completed_rate = 100 - cancel_rate

if "_adr" in filtered:
    valid_adr = filtered["_adr"].dropna()

    if not valid_adr.empty:
        average_adr = valid_adr.mean()


# =========================
# KPI PAGE (selalu memakai seluruh data)
# =========================
if page == "🎯 KPI":

    st.markdown(
        "<div class='section-title'>🎯 5 KPI · Perspektif Keuangan</div>",
        unsafe_allow_html=True
    )

    d = df.copy()
    d["malam"] = d["stays_in_weekend_nights"] + d["stays_in_week_nights"]
    d["nilai"] = d["adr"] * d["malam"]
    ok = d[d["is_canceled"] == 0]
    now = ok[ok["arrival_date_year"] == 2017]
    prev = ok[(ok["arrival_date_year"] == 2016) & (ok["month_num"] <= 8)]
    growth = 100 * (now["nilai"].sum() / prev["nilai"].sum() - 1)
    adr_growth = 100 * ((now["nilai"].sum() / now["malam"].sum())
                        / (prev["nilai"].sum() / prev["malam"].sum()) - 1)

    rows = [
        ("Tingkat pembatalan (%)", "booking batal / total booking × 100",
         100 * d["is_canceled"].mean(), "<=", 25),
        ("Nilai hilang karena batal (%)", "nilai booking batal / total nilai × 100",
         100 * d.loc[d["is_canceled"] == 1, "nilai"].sum() / d["nilai"].sum(), "<=", 25),
        ("Pertumbuhan pendapatan Jan-Agu (%)", "(2017 / 2016 - 1) × 100", growth, ">=", 10),
        ("Pertumbuhan ADR Jan-Agu (%)", "(ADR 2017 / ADR 2016 - 1) × 100", adr_growth, ">=", 5),
        ("Pendapatan per booking berhasil (EUR)", "pendapatan / booking tidak batal",
         ok["nilai"].mean(), ">=", 350),
    ]
    table = pd.DataFrame([{
        "KPI": name, "Rumus": formula, "Aktual": f"{value:.2f}", "Target": f"{'≤' if op == '<=' else '≥'} {target}",
        "Status": "✅ Tercapai" if (value <= target if op == "<=" else value >= target)
        else "❌ Tidak tercapai"
    } for name, formula, value, op, target in rows])

    st.table(table.set_index("KPI"))
    st.caption("Sumber: data warehouse city_hotel_dw. Kedatangan Juli 2015 sampai Agustus 2017.")


# =========================
# PREDICTION PAGE
# =========================
elif page == "🤖 Prediksi & Rekomendasi":

    st.markdown(
        "<div class='section-title'>🤖 Prediksi Pembatalan (Random Forest)</div>",
        unsafe_allow_html=True
    )

    for col, (label, value) in zip(st.columns(4), [
        ("Accuracy", "84,07%"), ("Precision", "86,95%"),
        ("Recall", "67,07%"), ("ROC-AUC", "0,922")
    ]):
        col.metric(label, value)
    st.caption("Evaluasi pada 20% data uji (data latih 80%).")

    if "peluang_batal" in filtered:
        st.metric("Booking dengan peluang batal di atas 70%",
                  f"{int((filtered['peluang_batal'] > 0.7).sum()):,}")

    st.markdown(
        "<div class='section-title'>💡 Rekomendasi Eksekutif</div>",
        unsafe_allow_html=True
    )
    st.markdown("""
1. **Konfirmasi ulang booking berisiko.** Hubungi tamu dengan peluang batal di atas 70% sebelum kedatangan.
2. **Uji kebijakan uang muka** pada booking berisiko tinggi, lalu bandingkan tingkat pembatalannya.
3. **Prioritaskan segmen Groups**, yang tingkat pembatalannya jauh di atas rata-rata. Tinjau syarat pembatalannya dan pantau tiap bulan.
""")


# =========================
# OVERVIEW PAGE
# =========================
elif page == "🏠 Overview":

    st.markdown(
        "<div class='section-title'>✨ Performance Overview</div>",
        unsafe_allow_html=True
    )

    k1, k2, k3, k4 = st.columns(4)

    with k1:
        st.markdown(f"""
        <div class="kpi">
            <div class="kpi-label">🗓️ TOTAL BOOKINGS</div>
            <div class="kpi-value">{total_bookings:,}</div>
            <div class="kpi-note">Jumlah reservasi terpilih</div>
        </div>
        """, unsafe_allow_html=True)

    with k2:
        value = (
            f"{cancel_rate:.1f}%"
            if cancel_rate is not None else "N/A"
        )

        st.markdown(f"""
        <div class="kpi">
            <div class="kpi-label">🎄 CANCELLATION RATE</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">Persentase pembatalan</div>
        </div>
        """, unsafe_allow_html=True)

    with k3:
        value = (
            format_number(average_adr)
            if average_adr is not None else "N/A"
        )

        st.markdown(f"""
        <div class="kpi">
            <div class="kpi-label">💰 AVERAGE ADR</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">Rata-rata tarif harian</div>
        </div>
        """, unsafe_allow_html=True)

    with k4:
        value = (
            f"{completed_rate:.1f}%"
            if completed_rate is not None else "N/A"
        )

        st.markdown(f"""
        <div class="kpi">
            <div class="kpi-label">✓ COMPLETED BOOKINGS</div>
            <div class="kpi-value">{value}</div>
            <div class="kpi-note">Reservasi tidak dibatalkan</div>
        </div>
        """, unsafe_allow_html=True)

    st.markdown(
        "<div class='section-title'>📊 Booking Insights</div>",
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:
        if hotel_col and "_cancel" in filtered:
            chart_data = (
                filtered.dropna(subset=["_cancel"])
                .groupby(hotel_col)["_cancel"]
                .mean()
                .mul(100)
                .reset_index(name="Cancellation Rate")
            )

            fig = px.bar(
                chart_data,
                x=hotel_col,
                y="Cancellation Rate",
                color=hotel_col,
                text_auto=".1f",
                title="🎄 Cancellation Rate by Hotel",
                color_discrete_sequence=["#642A39", "#C6A15B"]
            )

            fig.update_layout(showlegend=False)
            make_chart_white(fig)
            st.plotly_chart(fig, use_container_width=True, theme=None)

        elif "_cancel" in filtered:
            chart_data = pd.DataFrame({
                "Status": ["Completed", "Cancelled"],
                "Bookings": [
                    int((filtered["_cancel"] == 0).sum()),
                    int((filtered["_cancel"] == 1).sum())
                ]
            })

            fig = px.pie(
                chart_data,
                names="Status",
                values="Bookings",
                hole=0.55,
                title="Booking Status",
                color_discrete_sequence=["#C6A15B", "#642A39"]
            )

            make_chart_white(fig)
            st.plotly_chart(fig, use_container_width=True, theme=None)

        else:
            st.warning("Kolom pembatalan tidak ditemukan.")

    with right:
        if segment_col and "_cancel" in filtered:
            group_col = segment_col
        else:
            group_col = deposit_col

        if group_col and "_cancel" in filtered:
            chart_data = (
                filtered.dropna(subset=["_cancel"])
                .groupby(group_col)["_cancel"]
                .mean()
                .mul(100)
                .reset_index(name="Cancellation Rate")
                .sort_values("Cancellation Rate", ascending=True)
                .tail(12)
            )

            fig = px.bar(
                chart_data,
                x="Cancellation Rate",
                y=group_col,
                orientation="h",
                text_auto=".1f",
                title=f"Cancellation by {group_col}",
                color_discrete_sequence=["#A77B40"]
            )

            make_chart_white(fig)
            st.plotly_chart(fig, use_container_width=True, theme=None)

        else:
            st.info(
                "Kolom market_segment atau deposit_type "
                "diperlukan untuk grafik ini."
            )


# =========================
# CANCELLATION PAGE
# =========================
elif page == "🎄 Cancellation Analysis":

    st.markdown(
        "<div class='section-title'>🎄 Cancellation Analysis</div>",
        unsafe_allow_html=True
    )

    if "_cancel" not in filtered:
        st.warning("Dataset tidak memiliki kolom is_canceled.")
    else:
        valid = filtered.dropna(subset=["_cancel"])

        a, b, c = st.columns(3)

        a.metric("Total valid bookings", f"{len(valid):,}")

        a_rate = valid["_cancel"].mean() * 100 if len(valid) else 0
        b.metric("Cancellation rate", f"{a_rate:.1f}%")

        cancelled = int((valid["_cancel"] == 1).sum())
        c.metric("Cancelled bookings", f"{cancelled:,}")

        left, right = st.columns(2)

        with left:
            if hotel_col:
                chart_data = (
                    valid.groupby(hotel_col)["_cancel"]
                    .mean().mul(100)
                    .reset_index(name="Rate")
                )

                fig = px.bar(
                    chart_data,
                    x=hotel_col,
                    y="Rate",
                    color=hotel_col,
                    text_auto=".1f",
                    title="Cancellation rate by hotel",
                    color_discrete_sequence=["#642A39", "#C6A15B"]
                )

                fig.update_layout(showlegend=False)
                make_chart_white(fig)
                st.plotly_chart(fig, use_container_width=True, theme=None)

            else:
                st.info("Kolom hotel tidak tersedia.")

        with right:
            group_col = segment_col or deposit_col

            if group_col:
                chart_data = (
                    valid.groupby(group_col)["_cancel"]
                    .mean().mul(100)
                    .reset_index(name="Rate")
                    .sort_values("Rate", ascending=True)
                )

                fig = px.bar(
                    chart_data,
                    x="Rate",
                    y=group_col,
                    orientation="h",
                    text_auto=".1f",
                    title=f"Cancellation by {group_col}",
                    color_discrete_sequence=["#A77B40"]
                )

                make_chart_white(fig)
                st.plotly_chart(fig, use_container_width=True, theme=None)

            else:
                st.info("Kolom segment atau deposit tidak tersedia.")

        st.markdown("#### Cancellation record preview")

        if cancel_col:
            st.dataframe(
                filtered[
                    filtered["_cancel"] == 1
                ].drop(
                    columns=["_cancel", "_adr", "_year"],
                    errors="ignore"
                ).head(100),
                use_container_width=True,
                hide_index=True
            )


# =========================
# ADR ANALYSIS PAGE
# =========================
elif page == "💰 ADR Analysis":

    st.markdown(
        "<div class='section-title'>💰 Average Daily Rate Analysis</div>",
        unsafe_allow_html=True
    )

    if "_adr" not in filtered or filtered["_adr"].dropna().empty:
        st.warning("Kolom adr tidak ditemukan atau tidak berisi angka.")

    else:
        valid_adr = filtered["_adr"].dropna()

        a, b, c = st.columns(3)

        a.metric("Average ADR", format_number(valid_adr.mean()))
        b.metric("Minimum ADR", format_number(valid_adr.min()))
        c.metric("Maximum ADR", format_number(valid_adr.max()))

        if year_col and filtered["_year"].notna().any():
            chart_data = (
                filtered.dropna(subset=["_adr", "_year"])
                .groupby("_year")["_adr"]
                .mean()
                .reset_index()
            )

            chart_data["_year"] = (
                chart_data["_year"].astype(int).astype(str)
            )

            fig = px.line(
                chart_data,
                x="_year",
                y="_adr",
                markers=True,
                title="Average Daily Rate by Year",
                labels={
                    "_year": "Arrival Year",
                    "_adr": "Average ADR"
                },
                color_discrete_sequence=["#642A39"]
            )

            fig.update_traces(line_width=3, marker_size=8)

        else:
            fig = px.histogram(
                filtered.dropna(subset=["_adr"]),
                x="_adr",
                nbins=30,
                title="Distribution of ADR",
                labels={"_adr": "ADR"},
                color_discrete_sequence=["#C6A15B"]
            )

        make_chart_white(fig)
        st.plotly_chart(fig, use_container_width=True, theme=None)

        if hotel_col:
            chart_data = (
                filtered.dropna(subset=["_adr"])
                .groupby(hotel_col)["_adr"]
                .mean()
                .reset_index(name="Average ADR")
            )

            fig = px.bar(
                chart_data,
                x=hotel_col,
                y="Average ADR",
                color=hotel_col,
                text_auto=".2f",
                title="Average ADR by Hotel",
                color_discrete_sequence=["#642A39", "#C6A15B"]
            )

            fig.update_layout(showlegend=False)
            make_chart_white(fig)
            st.plotly_chart(fig, use_container_width=True, theme=None)


# =========================
# BOOKING DATA PAGE
# =========================
elif page == "📋 Booking Data":

    st.markdown(
        "<div class='section-title'>📋 Booking Records</div>",
        unsafe_allow_html=True
    )

    st.caption(
        f"Menampilkan maksimal 200 baris dari "
        f"{len(filtered):,} data setelah filter."
    )

    clean_data = filtered.drop(
        columns=["_cancel", "_adr", "_year"],
        errors="ignore"
    )

    st.dataframe(
        clean_data.head(200),
        use_container_width=True,
        hide_index=True
    )

    csv_data = clean_data.to_csv(index=False).encode("utf-8")

    st.download_button(
        label="⬇️ Download Filtered CSV",
        data=csv_data,
        file_name="hotel_data_filtered.csv",
        mime="text/csv"
    )


# =========================
# FOOTER
# =========================
st.markdown("---")

st.markdown("""
<div style="text-align:center;color:#8B786B;font-size:12px">
    ✦ ❄ 🎄 Hotel Noël Analytics 🎄 ❄ ✦<br>
    Burgundy & Gold Christmas Edition
</div>
""", unsafe_allow_html=True)
