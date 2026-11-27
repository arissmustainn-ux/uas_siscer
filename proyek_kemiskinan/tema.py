"""Tema tampilan (CSS glassmorphism) dan komponen HTML kecil untuk app.py."""

CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Plus+Jakarta+Sans:wght@400;500;600;700;800&display=swap');

:root{
  --bg:#0A0B10; --orange:#FF7A1A; --orange-soft:#FFA94D;
  --glass:rgba(255,255,255,.06); --glass-strong:rgba(255,255,255,.10);
  --border:rgba(255,255,255,.12); --text:#F4F2EE; --muted:#A8A59E;
  --ease:cubic-bezier(.22,.8,.3,1);
}

html, body, .stApp, .stMarkdown, p, label, h1, h2, h3, h4, button, input, textarea, li{
  font-family:'Plus Jakarta Sans','Segoe UI',system-ui,sans-serif;
}

/* ---------- latar: gradien + satu orb oranye yang bergerak pelan ---------- */
.stApp{
  isolation:isolate;
  background:
    radial-gradient(900px 600px at 88% -8%, rgba(255,122,26,.30), transparent 60%),
    radial-gradient(700px 520px at -8% 42%, rgba(84,66,196,.24), transparent 60%),
    radial-gradient(800px 600px at 62% 112%, rgba(255,90,40,.16), transparent 60%),
    var(--bg);
  background-attachment:fixed;
}
.stApp::before{
  content:""; position:fixed; z-index:-1; pointer-events:none;
  width:520px; height:520px; border-radius:50%; top:12%; left:38%;
  background:radial-gradient(circle, rgba(255,122,26,.20), transparent 68%);
  filter:blur(40px); animation:drift 22s ease-in-out infinite alternate;
}
@keyframes drift{ to{ transform:translate(-14vw, 22vh) scale(1.2);} }

#MainMenu, footer{ visibility:hidden; }
[data-testid="stHeader"]{ background:transparent; }
.stMainBlockContainer{ max-width:1180px; padding-top:2.2rem; }

/* ---------- sidebar ---------- */
[data-testid="stSidebar"]{
  background:linear-gradient(180deg, rgba(255,255,255,.07), rgba(255,255,255,.03));
  backdrop-filter:blur(22px) saturate(150%);
  -webkit-backdrop-filter:blur(22px) saturate(150%);
  border-right:1px solid var(--border);
}
[data-testid="stSidebar"] > div:first-child{ padding-top:.4rem; }

.brand{ display:flex; gap:.8rem; align-items:center; padding:.4rem .2rem 1.2rem; }
.brand .mark{
  width:38px; height:38px; border-radius:12px; flex:none;
  background:linear-gradient(135deg,#FFB067,#FF6A00);
  box-shadow:0 0 22px rgba(255,122,26,.65), inset 0 1px 0 rgba(255,255,255,.5);
  position:relative;
}
.brand .mark::after{
  content:""; position:absolute; inset:11px; border-radius:50%;
  background:rgba(10,11,16,.85);
}
.brand b{ display:block; font-size:1.02rem; font-weight:700; letter-spacing:-.01em; }
.brand small{ color:var(--muted); font-size:.74rem; }

.side-title{ color:var(--muted); font-size:.8rem; font-weight:600; margin:1.1rem 0 .5rem; }

/* navigasi (radio dibuat jadi daftar menu) */
[data-testid="stSidebar"] div[role="radiogroup"]{ gap:.35rem; }
[data-testid="stSidebar"] div[role="radiogroup"] label{
  width:100%; padding:.72rem .95rem; border-radius:14px;
  border:1px solid transparent; background:transparent;
  transition:background .3s var(--ease), border-color .3s var(--ease),
             transform .3s var(--ease), box-shadow .3s var(--ease);
  cursor:pointer;
}
[data-testid="stSidebar"] div[role="radiogroup"] label > div > div:first-child:not([data-testid]){ display:none; }
[data-testid="stSidebar"] div[role="radiogroup"] label p{ font-weight:600; font-size:.95rem; }
[data-testid="stSidebar"] div[role="radiogroup"] label:hover{
  background:var(--glass); transform:translateX(3px);
}
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked){
  background:linear-gradient(90deg, rgba(255,122,26,.30), rgba(255,122,26,.07));
  border-color:rgba(255,122,26,.55);
  box-shadow:0 0 24px rgba(255,122,26,.25), inset 3px 0 0 var(--orange);
}
[data-testid="stSidebar"] div[role="radiogroup"] label:has(input:checked) p{ color:#fff; }

.side-note{
  background:var(--glass); border:1px solid var(--border); border-radius:16px;
  padding:.9rem 1rem; font-size:.82rem; color:var(--muted); line-height:1.6;
}
.side-note b{ color:var(--text); font-weight:600; }
.legend{ display:flex; align-items:center; gap:.55rem; margin-top:.25rem; }
.legend i{ width:9px; height:9px; border-radius:50%; background:var(--c); box-shadow:0 0 10px var(--c); }
.side-foot{ color:var(--muted); font-size:.74rem; margin-top:1.4rem; opacity:.8; }

/* ---------- hero & judul halaman ---------- */
.hero{
  position:relative; overflow:hidden; padding:2rem 2.2rem; margin-bottom:1.6rem;
  border-radius:26px; background:linear-gradient(135deg, rgba(255,255,255,.10), rgba(255,255,255,.03));
  border:1px solid var(--border);
  backdrop-filter:blur(22px) saturate(150%); -webkit-backdrop-filter:blur(22px) saturate(150%);
  box-shadow:0 18px 60px rgba(0,0,0,.45), inset 0 1px 0 rgba(255,255,255,.14);
}
.hero::after{
  content:""; position:absolute; right:-80px; top:-100px; width:340px; height:340px; border-radius:50%;
  background:radial-gradient(circle, rgba(255,122,26,.55), transparent 65%); filter:blur(8px);
}
.hero h1{ position:relative; z-index:1; margin:0; padding:0; font-size:2.15rem; line-height:1.18;
  font-weight:800; letter-spacing:-.025em; color:#fff; max-width:760px; }
.hero p{ position:relative; z-index:1; margin:.7rem 0 1.2rem; color:var(--muted); font-size:1.02rem; max-width:640px; }
.chips{ position:relative; z-index:1; display:flex; flex-wrap:wrap; gap:.6rem; }
.chip{
  padding:.45rem .95rem; border-radius:999px; font-size:.84rem; font-weight:600;
  background:rgba(255,255,255,.08); border:1px solid var(--border);
}
.chip.hot{ background:rgba(255,122,26,.16); border-color:rgba(255,122,26,.55);
  color:#FFD2AB; box-shadow:0 0 20px rgba(255,122,26,.25); }

.page-head{ animation:masuk .55s var(--ease) both; margin:.2rem 0 1.1rem; }
.page-head h2{ margin:0; padding:0; font-size:1.55rem; font-weight:700; letter-spacing:-.02em; }
.page-head p{ margin:.25rem 0 0; color:var(--muted); }
@keyframes masuk{ from{ opacity:0; transform:translateY(10px);} to{ opacity:1; transform:none;} }

/* ---------- kartu kaca ---------- */
[class*="st-key-kaca"]{
  background:var(--glass); border:1px solid var(--border); border-radius:22px;
  padding:1.3rem 1.4rem;
  backdrop-filter:blur(18px) saturate(140%); -webkit-backdrop-filter:blur(18px) saturate(140%);
  box-shadow:0 10px 36px rgba(0,0,0,.35), inset 0 1px 0 rgba(255,255,255,.08);
  transition:border-color .35s var(--ease), box-shadow .35s var(--ease);
}
[class*="st-key-kaca"]:hover{
  border-color:rgba(255,122,26,.35);
  box-shadow:0 14px 44px rgba(0,0,0,.4), 0 0 30px rgba(255,122,26,.10), inset 0 1px 0 rgba(255,255,255,.1);
}
.kartu-judul{ font-weight:700; font-size:1.05rem; margin:0 0 .15rem; }
.kartu-sub{ color:var(--muted); font-size:.86rem; margin:0 0 .9rem; }

[data-testid="stMetric"]{
  background:var(--glass); border:1px solid var(--border); border-radius:20px; padding:1.05rem 1.25rem;
  backdrop-filter:blur(16px); -webkit-backdrop-filter:blur(16px);
  box-shadow:0 8px 28px rgba(0,0,0,.3), inset 0 1px 0 rgba(255,255,255,.08);
  transition:transform .35s var(--ease), border-color .35s var(--ease), box-shadow .35s var(--ease);
}
[data-testid="stMetric"]:hover{
  transform:translateY(-3px); border-color:rgba(255,122,26,.5);
  box-shadow:0 14px 34px rgba(0,0,0,.35), 0 0 28px rgba(255,122,26,.18);
}
[data-testid="stMetricLabel"] p{ color:var(--muted); font-weight:500; }
[data-testid="stMetricValue"]{ font-weight:800; letter-spacing:-.02em; }

/* ---------- input & tombol ---------- */
[data-testid="stNumberInput"] input, [data-baseweb="select"] > div{
  background:rgba(255,255,255,.06) !important; border-radius:12px !important;
  transition:box-shadow .3s var(--ease), border-color .3s var(--ease);
}
[data-testid="stNumberInput"] > div > div{ border-radius:12px; border-color:var(--border); }
[data-testid="stNumberInput"] > div > div:focus-within{
  border-color:var(--orange); box-shadow:0 0 0 3px rgba(255,122,26,.25), 0 0 18px rgba(255,122,26,.3);
}
[data-testid="stBaseButton-primary"]{
  width:100%; border:0; border-radius:14px; padding:.8rem 1.2rem; font-weight:700; font-size:1rem;
  background:linear-gradient(135deg,#FF9A3C,#FF6A00); color:#1a0e03;
  box-shadow:0 0 26px rgba(255,122,26,.55), inset 0 1px 0 rgba(255,255,255,.45);
  transition:transform .3s var(--ease), box-shadow .3s var(--ease), filter .3s var(--ease);
}
[data-testid="stBaseButton-primary"]:hover{
  transform:translateY(-2px); filter:brightness(1.08);
  box-shadow:0 0 42px rgba(255,122,26,.85), inset 0 1px 0 rgba(255,255,255,.5);
}
[data-testid="stBaseButton-primary"]:active{ transform:translateY(0) scale(.98); }
[data-testid="stSlider"] [role="slider"]{ box-shadow:0 0 14px rgba(255,122,26,.9); }

/* ---------- hasil prediksi ---------- */
.hasil{
  --c:#FF7A1A; position:relative; overflow:hidden; border-radius:22px; padding:1.5rem 1.6rem;
  background:linear-gradient(145deg, rgba(255,255,255,.10), rgba(255,255,255,.03));
  border:1px solid var(--c);
  box-shadow:0 0 44px var(--glow), 0 12px 36px rgba(0,0,0,.4), inset 0 1px 0 rgba(255,255,255,.12);
  backdrop-filter:blur(20px); -webkit-backdrop-filter:blur(20px);
  animation:masuk .6s var(--ease) both;
}
.hasil .lab{ color:var(--muted); font-size:.88rem; font-weight:500; }
.hasil .val{ font-size:3.1rem; font-weight:800; letter-spacing:-.03em; line-height:1.1;
  color:var(--c); text-shadow:0 0 28px var(--glow); margin:.2rem 0 1.1rem; }
.kosong{
  border-radius:22px; padding:2.2rem 1.6rem; text-align:center; color:var(--muted);
  border:1px dashed rgba(255,255,255,.2); background:rgba(255,255,255,.03);
}
.kosong b{ display:block; color:var(--text); font-size:1.05rem; margin-bottom:.3rem; }

/* ---------- batang ---------- */
.bar{ margin:.6rem 0; }
.bar .top{ display:flex; justify-content:space-between; font-size:.87rem; margin-bottom:.32rem; }
.bar .top span:last-child{ font-weight:700; }
.track{ height:9px; border-radius:99px; background:rgba(255,255,255,.09); overflow:hidden; }
.fill{ height:100%; border-radius:99px; background:var(--c, #FF7A1A);
  box-shadow:0 0 14px var(--c, #FF7A1A); animation:isi .9s var(--ease) both; }
@keyframes isi{ from{ width:0 !important; } }

/* ---------- confusion matrix ---------- */
.cm, .cm tr, .cm th, .cm td{ border:0 !important; background:transparent; }
.cm{ width:100%; border-collapse:separate; border-spacing:6px; text-align:center; font-size:.9rem; }
.cm th{ color:var(--muted); font-weight:500; padding:.3rem; }
.cm td.v{ background:rgba(255,122,26,var(--a)) !important; border-radius:12px; padding:1rem .4rem; font-weight:800; font-size:1.15rem;
  background:rgba(255,122,26,var(--a)); border:1px solid rgba(255,122,26,calc(var(--a) + .1)); }
.cm td.v.diag{ box-shadow:0 0 18px rgba(255,122,26,.45); }
.cm td.r{ color:var(--muted); text-align:right; padding-right:.7rem; font-weight:500; }

.note{
  border-radius:16px; padding:.9rem 1.1rem; margin:.4rem 0 1.1rem; font-size:.92rem;
  background:rgba(255,184,77,.10); border:1px solid rgba(255,184,77,.45); color:#FFE0B0;
}

/* tabel & kode */
[data-testid="stDataFrame"]{ border-radius:16px; overflow:hidden; border:1px solid var(--border); }
[data-testid="stCode"] pre{ border-radius:16px; }

@media (max-width:760px){
  .hero{ padding:1.4rem 1.2rem; } .hero h1{ font-size:1.55rem; }
}
@media (prefers-reduced-motion:reduce){
  *, *::before, *::after{ animation:none !important; transition:none !important; }
}
</style>
"""


def hex_rgba(hex_color, alpha):
    h = hex_color.lstrip("#")
    r, g, b = int(h[0:2], 16), int(h[2:4], 16), int(h[4:6], 16)
    return f"rgba({r},{g},{b},{alpha})"


def batang(label, nilai, teks, warna="#FF7A1A"):
    """Satu batang horizontal. nilai 0..1."""
    lebar = max(0.0, min(1.0, nilai)) * 100
    return (f'<div class="bar" style="--c:{warna}"><div class="top"><span>{label}</span>'
            f'<span>{teks}</span></div><div class="track"><div class="fill" '
            f'style="width:{lebar:.1f}%"></div></div></div>')


def hero(judul, subjudul, chips):
    isi = "".join(f'<span class="chip{" hot" if i == len(chips) - 1 else ""}">{c}</span>'
                  for i, c in enumerate(chips))
    return (f'<div class="hero"><h1>{judul}</h1><p>{subjudul}</p>'
            f'<div class="chips">{isi}</div></div>')


def page_head(judul, sub):
    return f'<div class="page-head"><h2>{judul}</h2><p>{sub}</p></div>'


def brand():
    return ('<div class="brand"><div class="mark"></div><div><b>Peta Kemiskinan</b>'
            '<small>Sistem Cerdas TI24317</small></div></div>')
