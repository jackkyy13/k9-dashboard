# -*- coding: utf-8 -*-
"""Stay Predict — dashboard Streamlit Kelompok 9 (Pengantar Sains Data STA1381, IPB University).

Desain halaman dipotong persis dari dashboard HTML (dashboard_staypredict_final.html):
halaman statis dirender native lewat st.markdown, halaman interaktif (Stay Insights &
Data Modeling) dirender sebagai komponen HTML utuh. Edit bebas; jalankan:
    streamlit run app.py

REVISI (topbar frozen): pill "Pengantar Sains Data STA1381" + logo IPB sekarang
tetap terlihat saat halaman di-scroll, seperti saat membuka file HTML langsung:
- halaman statis: sticky bawaan CSS dashboard dibuat berfungsi (bungkus Streamlit
  yang memotong konteks sticky dilonggarkan).
- halaman interaktif (iframe): tinggi iframe = tinggi layar dengan scroll di
  dalamnya, sehingga topbar sticky di dalam dashboard ikut membeku.
"""
import streamlit as st
import streamlit.components.v1 as components

from dashboard_assets import (CSS, EXTRA_CSS, FONTS, FONTS_IMPORT, INIT3, INIT5,
                              JUDUL, JS_MAIN, LOGO_SP, PAYLOAD_JSON, SEC_INNER, TOPBAR)

st.set_page_config(page_title="Stay Predict · Dashboard Penginapan", page_icon="🏠",
                   layout="wide", initial_sidebar_state="expanded")

def build_fragment(n):
    """Rakit satu halaman dashboard utuh (HTML self-contained, identik dengan file HTML)."""
    head = ('<!DOCTYPE html>\n<html lang="id"><head><meta charset="UTF-8">\n'
            '<meta name="viewport" content="width=device-width, initial-scale=1">' + FONTS +
            '\n<style>' + CSS + EXTRA_CSS + '</style></head>\n')
    body = ('<body><main class="main">' + TOPBAR + '\n')
    script = ''
    if n in (3, 5):  # halaman interaktif: payload + fungsi chart/filter/prediksi
        b = JS_MAIN.replace('__PAYLOAD_JSON__', PAYLOAD_JSON)
        script = ('<script>' + b + '</script>\n<script>' + (INIT3 if n == 3 else INIT5) +
                  '</script>\n')
    return head + body + SEC_INNER['sec-' + str(n)] + '</main>' + script + '</body></html>'


# tinggi iframe halaman interaktif (px)
IFRAME_H = {3: 2450, 5: 3200}

# CSS: tema dashboard (identik dengan HTML) + penyesuaian kerangka Streamlit
STREAMLIT_CSS = """
/* ── kerangka Streamlit menyesuaikan diri dengan desain dashboard ── */
header[data-testid="stHeader"], footer[data-testid="stFooter"]{display:none !important}
[data-testid="stAppViewContainer"]{background:var(--page) !important}
[data-testid="stAppViewBlockContainer"], .block-container{
  max-width:1120px !important; padding:0 1.4rem 2rem !important}
.stMarkdown, [data-testid="stMarkdownContainer"]{margin:0 !important}
/* sidebar ala dashboard: navy, menu pill, item aktif biru */
section[data-testid="stSidebar"]{
  background:#0B2A5B !important;
  border-right:none !important}
section[data-testid="stSidebar"] *{color:#DCE9FB !important; font-family:Poppins,sans-serif}
section[data-testid="stSidebar"] [data-testid="stRadio"]{padding:0 8px}
section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-testid="stWidgetLabel"]{
  display:none !important}
section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-testid="stRadioOption"]{
  display:flex !important; align-items:center; background:rgba(255,255,255,.06); border-radius:12px;
  padding:9px 14px !important; margin:4px 0 !important; cursor:pointer;
  border:1px solid rgba(255,255,255,.08); font-weight:600 !important; font-size:14px}
section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-testid="stRadioOption"] > div > div:first-child{
  display:none !important}
section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-testid="stRadioOption"]:hover{
  background:rgba(255,255,255,.12)}
section[data-testid="stSidebar"] [data-testid="stRadio"] label[data-testid="stRadioOption"][data-selected="true"]{
  background:var(--blue) !important; border-color:var(--blue2)}
section[data-testid="stSidebar"] [data-testid="stSidebarUserContent"]{padding-top:.4rem}
.sp-brand{display:flex;flex-direction:column;align-items:center;gap:6px;
  padding:18px 10px 6px; text-align:center}
.sp-brand-logo{width:74px}
.sp-brand-name{font-family:Poppins,sans-serif; font-weight:800; font-size:22px; color:#fff}
.sp-brand-name .hl{color:var(--yellow) !important}
.sp-brand-sub{font-family:Poppins,sans-serif; font-size:12.5px; letter-spacing:.4px; color:#8FA6C8}
/* sidebar dipatenkan: selalu terbuka, lebar tetap, tanpa tombol buka/tutup */
@media (min-width:768px){
  section[data-testid="stSidebar"] [data-testid="stSidebarHeader"]{display:none !important}
  [data-testid="stSidebarCollapsedControl"]{display:none !important}
  section[data-testid="stSidebar"]{
    width:344px !important; min-width:344px !important; max-width:344px !important;
    transform:none !important}
}
/* ── REVISI: topbar dashboard FROZEN (tetap terlihat saat halaman di-scroll) ── */
/* halaman statis: pastikan tidak ada bungkus Streamlit yang memotong konteks sticky */
[data-testid="stMainBlockContainer"], [data-testid="stMarkdownContainer"]{overflow:visible !important}
div.main > .topbar{z-index:60 !important}
/* badge "Ketua" di baris nama tim (halaman Beranda) */
.team .ketua{display:inline-block; background:var(--navy); color:#fff; font-size:10.5px;
  font-weight:700; letter-spacing:.6px; text-transform:uppercase; border-radius:999px;
  padding:3px 11px; margin-right:8px; vertical-align:2px}
/* halaman interaktif (Stay Insights & Data Modeling): iframe setinggi layar dengan
   scroll di dalamnya → topbar sticky di dalam dashboard ikut membeku seperti file HTML */
iframe[title="st.iframe"]{height:100vh !important; overflow:auto !important}
div[data-testid="element-container"]:has(iframe[title="st.iframe"]){height:100vh !important;
  overflow:hidden !important}
"""

st.markdown(f"<style>{FONTS_IMPORT}{CSS}{EXTRA_CSS}{STREAMLIT_CSS}</style>",
            unsafe_allow_html=True)

# ---- sidebar: brand + menu (gaya sidebar dashboard; logo SP — logo IPB sudah ada di topbar) ----
st.sidebar.markdown(
    f'<div class="sp-brand"><img src="{LOGO_SP}" class="sp-brand-logo" alt="Stay Predict"/>'
    '<div class="sp-brand-name">Stay <span class="hl">Predict</span></div>'
    '<div class="sp-brand-sub">Your Stay, Your Choice.</div></div>',
    unsafe_allow_html=True)

PAGES = [JUDUL[n] for n in sorted(JUDUL)]
sel = st.sidebar.radio("Navigasi", PAGES, label_visibility="collapsed")
st.sidebar.caption("Pengantar Sains Data STA1381 · Kelompok 9 · IPB University")

n = PAGES.index(sel) + 1

if n in (3, 5):
    if hasattr(st, "iframe"):
        # tinggi iframe otomatis mengikuti konten: tidak ada ruang kosong di bawah
        st.iframe(build_fragment(n), height="content", width="stretch")
    else:  # streamlit lama: komponen html dengan tinggi terukur manual
        components.html(build_fragment(n), height=IFRAME_H[n], scrolling=False)
else:
    st.markdown('<div class="main">' + TOPBAR + SEC_INNER["sec-" + str(n)] + "</div>",
                unsafe_allow_html=True)
