import streamlit as st
import pandas as pd
import sqlite3
import plotly.express as px
import plotly.graph_objects as go

# ── Page Config ──────────────────────────────────────────────────────────────
st.set_page_config(
    page_title="Coffee Shop Business Dashboard",
    page_icon="☕",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ── Brand Colors (sesuai gambar referensi) ────────────────────────────────────
NAVY    = "#1B2B4B"   # Biru tua untuk teks & header
BROWN   = "#C47A3A"   # Coklat/oranye kopi – warna aksen utama
BROWN2  = "#A85C2A"   # Coklat lebih tua untuk variasi
CREAM   = "#F5EFE6"   # Latar belakang hangat
WHITE   = "#FFFFFF"
GRAY    = "#F0F2F6"
GRAY2   = "#D9D9D9"
TEXTGRAY= "#6B6B6B"

# ── Custom CSS ────────────────────────────────────────────────────────────────
st.markdown(f"""
<style>
  @import url('https://cdnjs.cloudflare.com/ajax/libs/font-awesome/6.4.0/css/all.min.css');
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@300;400;500;600;700&display=swap');
  html, body, [class*="css"] {{ font-family: 'Inter', sans-serif; background-color: {GRAY}; }}
  .block-container {{ padding: 1.5rem 2.5rem 2rem 2.5rem; }}

  /* ─ Page title ─ */
  .page-title {{
    font-size: 1.8rem; font-weight: 700; color: {NAVY};
    border-bottom: 3px solid {BROWN};
    padding-bottom: 0.5rem; margin-bottom: 0.2rem;
  }}
  .page-subtitle {{ font-size: 0.82rem; color: {TEXTGRAY}; margin-bottom: 1.2rem; }}

  /* ─ Card panel ─ */
  .card {{
    background: {WHITE}; border-radius: 10px;
    padding: 1rem 1.2rem 0.6rem 1.2rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.07);
    border: 1px solid {GRAY2};
    height: 100%;
  }}
  .card-title {{
    font-size: 0.82rem; font-weight: 600; color: {NAVY};
    text-transform: uppercase; letter-spacing: 0.6px;
    margin-bottom: 0.7rem; display: flex; align-items: center; gap: 6px;
  }}

  /* ─ KPI card ─ */
  .kpi-card {{
    background: {WHITE}; border-radius: 10px;
    padding: 1rem 1.4rem;
    box-shadow: 0 2px 8px rgba(0,0,0,0.07);
    border-top: 4px solid {BROWN};
    border-left: 1px solid {GRAY2};
    border-right: 1px solid {GRAY2};
    border-bottom: 1px solid {GRAY2};
  }}
  .kpi-icon  {{ font-size: 1.4rem; }}
  .kpi-value {{ font-size: 1.9rem; font-weight: 700; color: {NAVY}; margin: 4px 0 2px 0; }}
  .kpi-label {{ font-size: 0.72rem; color: {TEXTGRAY}; text-transform: uppercase; letter-spacing: 0.8px; }}
  .kpi-delta {{ font-size: 0.75rem; color: #27AE60; margin-top: 3px; font-weight: 500; }}

  /* ─ Sidebar ─ */
  [data-testid="stSidebar"] {{
    background: {NAVY} !important;
  }}
  [data-testid="stSidebar"] .stMarkdown h2, 
  [data-testid="stSidebar"] .stMarkdown h3,
  [data-testid="stSidebar"] .stMarkdown p {{
    color: {WHITE} !important;
  }}
  [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] {{
    background-color: {BROWN} !important;
  }}
  [data-testid="stSidebar"] .stMultiSelect [data-baseweb="tag"] span {{
    color: {WHITE} !important;
  }}
  [data-testid="stSidebar"] label p, [data-testid="stSidebar"] label {{ 
    color: #CBD5E1 !important; 
    font-size: 0.8rem !important; 
  }}
  [data-testid="stSidebar"] hr {{ border-color: #334155; }}

  /* ─ Table ─ */
  .styled-table {{ width: 100%; border-collapse: collapse; font-size: 0.8rem; }}
  .styled-table thead tr {{ background-color: {NAVY}; color: {WHITE}; }}
  .styled-table th {{ padding: 8px 12px; text-align: left; font-weight: 600; }}
  .styled-table tbody tr:nth-child(even) {{ background-color: {CREAM}; }}
  .styled-table tbody tr:hover {{ background-color: #FDE9D0; }}
  .styled-table td {{ padding: 7px 12px; color: {NAVY}; border-bottom: 1px solid {GRAY2}; }}
  .total-row {{ background-color: {NAVY} !important; color: {WHITE} !important; font-weight: 700; }}
  .total-row td {{ color: {WHITE} !important; }}

  /* ─ Insight box ─ */
  .insight-box {{
    background: {CREAM}; border-left: 4px solid {BROWN};
    border-radius: 6px; padding: 0.8rem 1rem;
    font-size: 0.83rem; color: {NAVY}; line-height: 1.6;
  }}
  .insight-title {{ font-weight: 700; color: {BROWN}; font-size: 0.85rem; margin-bottom: 4px; }}

  /* ─ Segment badge ─ */
  .badge-star {{ background:#FFF3CD; color:#856404; border-radius:20px; padding:3px 10px; font-size:0.75rem; font-weight:600; }}
  .badge-cow  {{ background:#D1F2EB; color:#0E6655; border-radius:20px; padding:3px 10px; font-size:0.75rem; font-weight:600; }}
  .badge-dog  {{ background:#FADBD8; color:#922B21; border-radius:20px; padding:3px 10px; font-size:0.75rem; font-weight:600; }}

  div[data-testid="stVerticalBlock"] > div {{ gap: 0.8rem; }}
</style>
""", unsafe_allow_html=True)

# ── Plotly base template ───────────────────────────────────────────────────────
PLOT_LAYOUT = dict(
    plot_bgcolor=WHITE,
    paper_bgcolor=WHITE,
    font=dict(family="Inter", color=NAVY, size=11),
    margin=dict(l=10, r=10, t=30, b=10),
    showlegend=True,
    legend=dict(font=dict(size=10), bgcolor="rgba(0,0,0,0)"),
    xaxis=dict(gridcolor=GRAY2, showline=True, linecolor=GRAY2, tickfont=dict(size=10)),
    yaxis=dict(gridcolor=GRAY2, showline=False, tickfont=dict(size=10)),
)

COLORS_MAIN = [NAVY, BROWN, "#4A6491", "#D4956A", "#2C4A7C", "#E8A87C"]

# ── Load Data ─────────────────────────────────────────────────────────────────
@st.cache_data
def load_data():
    conn = sqlite3.connect('coffee_sales.db')
    df = pd.read_sql_query("SELECT * FROM transactions", conn)
    tables = pd.read_sql_query("SELECT name FROM sqlite_master WHERE type='table'", conn)['name'].tolist()
    cluster_df = pd.read_sql_query("SELECT * FROM product_clusters", conn) if 'product_clusters' in tables else None
    rules_df   = pd.read_sql_query("SELECT * FROM association_rules", conn)  if 'association_rules' in tables else None
    conn.close()
    df['Date'] = pd.to_datetime(df['Date'])
    return df, cluster_df, rules_df

df, cluster_df, rules_df = load_data()

# ── Sidebar ───────────────────────────────────────────────────────────────────
with st.sidebar:
    st.markdown('## <i class="fa-solid fa-mug-hot"></i> Coffee Shop', unsafe_allow_html=True)
    st.markdown("### Business Dashboard")
    st.markdown("---")
    st.markdown('**<i class="fa-regular fa-calendar-days"></i> Rentang Tanggal**', unsafe_allow_html=True)
    min_d, max_d = df['Date'].min().date(), df['Date'].max().date()
    date_range = st.date_input("", value=(min_d, max_d), min_value=min_d, max_value=max_d, label_visibility="collapsed")
    st.markdown('**<i class="fa-regular fa-clock"></i> Shift Waktu**', unsafe_allow_html=True)
    shift = st.multiselect("", df['Time_of_Day'].unique().tolist(), default=df['Time_of_Day'].unique().tolist(), label_visibility="collapsed")
    st.markdown('**<i class="fa-regular fa-credit-card"></i> Pembayaran**', unsafe_allow_html=True)
    pay   = st.multiselect("", df['cash_type'].unique().tolist(), default=df['cash_type'].unique().tolist(), label_visibility="collapsed")
    st.markdown("---")
    st.markdown('<div style="font-size: 0.8rem; color: #6c757d;"><i class="fa-solid fa-chart-simple"></i> Coffee Analytics v2.0</div>', unsafe_allow_html=True)

# ── Filter ────────────────────────────────────────────────────────────────────
s_date = pd.Timestamp(date_range[0]) if len(date_range) == 2 else df['Date'].min()
e_date = pd.Timestamp(date_range[1]) if len(date_range) == 2 else df['Date'].max()
fdf = df[(df['Date'] >= s_date) & (df['Date'] <= e_date) & df['Time_of_Day'].isin(shift) & df['cash_type'].isin(pay)]

# ── Page Header ───────────────────────────────────────────────────────────────
st.markdown('<p class="page-title"><i class="fa-solid fa-mug-hot"></i> Coffee Shop Business Dashboard</p>', unsafe_allow_html=True)
st.markdown(f'<p class="page-subtitle">Menampilkan data dari <b>{s_date.date()}</b> hingga <b>{e_date.date()}</b> · {len(fdf):,} transaksi tercatat</p>', unsafe_allow_html=True)

# ── KPI Row ───────────────────────────────────────────────────────────────────
k1, k2, k3, k4 = st.columns(4)
tot_rev  = fdf['money'].sum()
tot_ord  = len(fdf)
aov      = tot_rev / tot_ord if tot_ord else 0
n_menu   = fdf['coffee_name'].nunique()

for col, icon, val, lbl in [
    (k1, '<i class="fa-solid fa-sack-dollar"></i>', f"{tot_rev:,.0f}", "Total Revenue"),
    (k2, '<i class="fa-solid fa-receipt"></i>', f"{tot_ord:,}",   "Total Transaksi"),
    (k3, '<i class="fa-solid fa-mug-hot"></i>', f"{n_menu}",      "Jumlah Menu"),
    (k4, '<i class="fa-solid fa-chart-line"></i>', f"{aov:.1f}",    "Avg Order Value"),
]:
    with col:
        st.markdown(f"""
        <div class="kpi-card">
          <div class="kpi-icon">{icon}</div>
          <div class="kpi-value">{val}</div>
          <div class="kpi-label">{lbl}</div>
        </div>""", unsafe_allow_html=True)

st.markdown("<br>", unsafe_allow_html=True)

# ── Row 2: Tren Penjualan + Peak Hours ────────────────────────────────────────
r2a, r2b = st.columns([3, 2])

with r2a:
    st.markdown('<div class="card"><div class="card-title"><i class="fa-solid fa-chart-line"></i> Tren Pendapatan Harian</div>', unsafe_allow_html=True)
    daily = fdf.groupby('Date')['money'].sum().reset_index()
    fig = go.Figure()
    fig.add_trace(go.Scatter(
        x=daily['Date'].tolist(), y=daily['money'].tolist(), mode='lines',
        line=dict(color=NAVY, width=2.5),
        fill='tozeroy', fillcolor='rgba(27,43,75,0.08)',
        name='Revenue Aktual'
    ))
    fig.update_layout(**PLOT_LAYOUT, height=240)
    fig.update_xaxes(title_text="")
    fig.update_yaxes(title_text="Revenue")
    st.plotly_chart(fig, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

with r2b:
    st.markdown('<div class="card"><div class="card-title"><i class="fa-regular fa-clock"></i> Analisis Jam Sibuk</div>', unsafe_allow_html=True)
    hrly = fdf.groupby('hour_of_day').size().reset_index(name='count')
    fig2 = go.Figure(go.Bar(
        x=hrly['hour_of_day'].tolist(),
        y=hrly['count'].tolist(),
        marker_color=BROWN
    ))
    fig2.update_layout(**PLOT_LAYOUT, height=240)
    fig2.update_xaxes(title_text="Jam")
    fig2.update_yaxes(title_text="Transaksi")
    st.plotly_chart(fig2, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)

# ── Row 3: Tabel Produk + Donut Chart ─────────────────────────────────────────
r3a, r3b = st.columns([3, 2])

with r3a:
    st.markdown('<div class="card"><div class="card-title"><i class="fa-solid fa-clipboard-list"></i> Tabel Performa Produk</div>', unsafe_allow_html=True)
    prod_tbl = fdf.groupby('coffee_name').agg(
        Qty=('coffee_name', 'count'),
        Revenue=('money', 'sum'),
        Avg_Price=('money', 'mean')
    ).sort_values('Revenue', ascending=False).reset_index()
    prod_tbl['Revenue']   = prod_tbl['Revenue'].map('{:,.1f}'.format)
    prod_tbl['Avg_Price'] = prod_tbl['Avg_Price'].map('{:.1f}'.format)
    prod_tbl.columns = ['Produk', 'Kuantitas', 'Total Revenue', 'Harga Rata-rata']

    total_row = f"<tr class='total-row'><td><b>Total</b></td><td><b>{fdf.shape[0]:,}</b></td><td><b>{fdf['money'].sum():,.1f}</b></td><td>—</td></tr>"
    rows = "".join([
        f"<tr><td>{r['Produk']}</td><td>{r['Kuantitas']}</td><td>{r['Total Revenue']}</td><td>{r['Harga Rata-rata']}</td></tr>"
        for _, r in prod_tbl.iterrows()
    ])
    st.markdown(f"""
    <table class="styled-table">
      <thead><tr><th>Produk</th><th>Kuantitas</th><th>Total Revenue</th><th>Harga Rata-rata</th></tr></thead>
      <tbody>{rows}{total_row}</tbody>
    </table>""", unsafe_allow_html=True)
    st.markdown('</div>', unsafe_allow_html=True)

with r3b:
    st.markdown('<div class="card"><div class="card-title"><i class="fa-regular fa-calendar-days"></i> Pendapatan Berdasarkan Hari</div>', unsafe_allow_html=True)
    rev_wd = fdf.groupby(['Weekday', 'Weekdaysort'])['money'].sum().reset_index().sort_values('Weekdaysort')
    fig3 = go.Figure(go.Bar(
        x=rev_wd['Weekday'].tolist(),
        y=rev_wd['money'].tolist(),
        text=rev_wd['money'].tolist(),
        texttemplate='%{text:,.0f}',
        textposition='outside',
        marker_color=BROWN
    ))
    fig3.update_layout(
        paper_bgcolor=WHITE, 
        font=dict(family="Inter", color=NAVY, size=10),
        margin=dict(l=10, r=10, t=20, b=10), 
        height=320,
        xaxis_title="",
        yaxis_title=""
    )
    fig3.update_yaxes(showgrid=True, gridcolor=GRAY2)
    st.plotly_chart(fig3, use_container_width=True, config={'displayModeBar': False})
    st.markdown('</div>', unsafe_allow_html=True)

# ── Row 4: K-Means + Association Rules ────────────────────────────────────────
r4a, r4b = st.columns([2, 3])

with r4a:
    st.markdown('<div class="card"><div class="card-title"><i class="fa-solid fa-bullseye"></i> Segmentasi Produk (K-Means)</div>', unsafe_allow_html=True)
    if cluster_df is not None:
        badge = {
            '⭐ Bintang Utama (Star)': ('badge-star', '<i class="fa-solid fa-star"></i> Star'),
            '🐄 Penarik Massa (Cash Cow)': ('badge-cow',  '<i class="fa-solid fa-cow"></i> Cash Cow'),
            '🐶 Beban (Dog)': ('badge-dog',  '<i class="fa-solid fa-dog"></i> Dog'),
        }
        for _, row in cluster_df.sort_values('total_revenue', ascending=False).iterrows():
            b_class, b_text = badge.get(row['cluster_label'], ('badge-dog','—'))
            st.markdown(f"""
            <div style="padding:8px 0; border-bottom:1px solid {GRAY2}; display:flex; justify-content:space-between; align-items:center;">
              <div>
                <div style="font-size:0.85rem; font-weight:600; color:{NAVY};">{row['coffee_name']}</div>
                <div style="font-size:0.75rem; color:{TEXTGRAY};">Qty: {int(row['total_quantity']):,} · Rev: {row['total_revenue']:,.0f}</div>
              </div>
              <span class="{b_class}">{b_text}</span>
            </div>""", unsafe_allow_html=True)
    else:
        st.info("Jalankan notebook terlebih dahulu untuk mengisi data segmentasi.")
    st.markdown('</div>', unsafe_allow_html=True)

with r4b:
    st.markdown('<div class="card"><div class="card-title"><i class="fa-solid fa-cart-shopping"></i> Market Basket Analysis – Rekomendasi Bundling</div>', unsafe_allow_html=True)
    if rules_df is not None and not rules_df.empty:
        rows_r = "".join([
            f"<tr><td>{r['antecedents']}</td><td>{r['consequents']}</td><td>{r['confidence']}</td><td>{r['support']}</td><td>{r['lift']}</td></tr>"
            for _, r in rules_df.head(10).iterrows()
        ])
        st.markdown(f"""
        <table class="styled-table">
          <thead><tr><th>Item Dibeli</th><th>Item Pasangan</th><th>Confidence</th><th>Support</th><th>Lift</th></tr></thead>
          <tbody>{rows_r}</tbody>
        </table>""", unsafe_allow_html=True)

        top = rules_df.iloc[0]
        st.markdown(f"""
        <div style="margin-top:0.8rem;">
          <div class="insight-box">
            <div class="insight-title"><i class="fa-regular fa-lightbulb"></i> Insight Otomatis</div>
            Terdapat keyakinan <b>{top['confidence']}</b> bahwa pelanggan yang membeli
            <b>{top['antecedents']}</b> juga akan membeli <b>{top['consequents']}</b>
            (Lift: <b>{top['lift']}</b>). Rekomendasikan promo bundling kedua item ini.
          </div>
        </div>""", unsafe_allow_html=True)
    else:
        st.info("Jalankan notebook terlebih dahulu untuk mengisi data association rules.")
    st.markdown('</div>', unsafe_allow_html=True)

# ── Row 5: Scatter Clustering Visual ─────────────────────────────────────────
if cluster_df is not None:
    st.markdown("<br>", unsafe_allow_html=True)
    st.markdown('<div class="card"><div class="card-title"><i class="fa-solid fa-chart-bar"></i> Peta Posisi Produk – Sales vs Revenue</div>', unsafe_allow_html=True)
    cmap = {
        '⭐ Bintang Utama (Star)': BROWN,
        '🐄 Penarik Massa (Cash Cow)': "#27AE60",
        '🐶 Beban (Dog)': "#E74C3C"
    }
    fig5 = go.Figure()
    max_rev = cluster_df['total_revenue'].max() if cluster_df['total_revenue'].max() > 0 else 1
    for label, group in cluster_df.groupby('cluster_label'):
        fig5.add_trace(go.Scatter(
            x=group['total_quantity'].tolist(),
            y=group['total_revenue'].tolist(),
            mode='markers+text',
            name=label,
            text=group['coffee_name'].tolist(),
            textposition='top center',
            textfont=dict(size=11),
            marker=dict(
                size=[(v / max_rev) * 35 + 8 for v in group['total_revenue']],
                color=cmap.get(label, NAVY),
                line=dict(width=1, color=NAVY)
            )
        ))
    fig5.update_layout(**PLOT_LAYOUT, height=380, xaxis_title="Total Kuantitas Terjual", yaxis_title="Total Revenue", legend_title="Segmen")
    st.plotly_chart(fig5, use_container_width=True)
    st.markdown('</div>', unsafe_allow_html=True)
