"""TruthLens UI: clean white, lavender and violet visual system."""

CSS = """
<style>
:root {
  --ink: #21183d; --muted: #756b8e; --purple: #7652d6; --purple-dark: #5636b5;
  --lavender: #f1edff; --line: #e8e1f7; --surface: #ffffff;
  --good: #16865b; --bad: #d94b68; --warm: #a66b13;
}
.stApp {
  background:
    radial-gradient(ellipse 620px 420px at 4% 4%, rgba(190,170,255,.22), transparent 72%),
    radial-gradient(ellipse 560px 420px at 96% 18%, rgba(220,207,255,.28), transparent 70%),
    radial-gradient(ellipse 680px 460px at 50% 100%, rgba(226,218,255,.22), transparent 72%),
    linear-gradient(180deg,#fbfaff 0%,#ffffff 48%,#f8f6ff 100%);
  color:var(--ink);
}
[data-testid="stHeader"] { background:rgba(251,250,255,.88); }
#MainMenu, footer { visibility:hidden; }
.block-container { max-width:1180px; padding-top:1.1rem; padding-bottom:4rem; }
.brand { color:var(--ink); font:800 1.42rem/1.2 Inter, sans-serif; letter-spacing:-.04em; padding:.45rem 0; }
.brand span { color:var(--purple); }
.muted, .stCaption { color:var(--muted)!important; }
.hero-wrap { display:grid; grid-template-columns:1.12fr .88fr; gap:3rem; align-items:center; padding:5.2rem 0 4.3rem; }
.eyebrow { display:inline-flex; align-items:center; gap:8px; padding:7px 13px; border:1px solid #e4dcfb; border-radius:999px; background:#f7f4ff; color:#6948c2; font-size:.82rem; font-weight:700; }
.hero-title { color:var(--ink); font-size:clamp(2.7rem,6vw,4.7rem); line-height:1.04; letter-spacing:-.065em; font-weight:850; margin:1.1rem 0 .9rem; }
.grad { background:linear-gradient(100deg,#6846c5,#a17de9); -webkit-background-clip:text; background-clip:text; color:transparent; }
.hero-copy { color:#6e6584; font-size:1.12rem; line-height:1.8; max-width:590px; }
.hero-art { min-height:330px; border:1px solid #e5def8; border-radius:30px; padding:28px; background:radial-gradient(circle at 75% 20%,#e9e0ff 0,transparent 42%),linear-gradient(145deg,#f7f4ff,#fff 72%); box-shadow:0 24px 70px rgba(91,62,166,.10); display:flex; align-items:center; justify-content:center; }
.news-preview { width:100%; max-width:390px; background:#fff; border:1px solid #ebe6f5; border-radius:20px; padding:22px; box-shadow:0 18px 45px rgba(49,33,92,.10); transform:rotate(-2deg); }
.preview-top { display:flex; justify-content:space-between; align-items:center; color:#8a7da5; font-size:.76rem; font-weight:700; margin-bottom:18px; }
.preview-pill { background:#f0ebff; color:#6748bf; border-radius:99px; padding:5px 9px; }
.preview-line { height:9px; border-radius:10px; background:#eeeaf5; margin:10px 0; }
.preview-line.short { width:62%; }.preview-line.mid { width:82%; }
.preview-result { display:flex; align-items:center; gap:10px; padding:12px; margin-top:20px; border-radius:13px; background:#f5f1ff; color:#6345b6; font-weight:700; font-size:.88rem; }
.section { padding:3.8rem 0; }
.section-kicker { color:#795bd0; text-transform:uppercase; letter-spacing:.13em; font-size:.75rem; font-weight:800; }
.section-title { color:var(--ink); font-size:2rem; line-height:1.2; letter-spacing:-.04em; font-weight:800; margin:.55rem 0 .65rem; }
.section-copy { color:var(--muted); line-height:1.75; max-width:720px; }
.card { background:rgba(255,255,255,.94); border:1px solid var(--line); border-radius:19px; padding:23px; box-shadow:0 8px 28px rgba(49,33,92,.055); }
.fcard {
  box-sizing:border-box; min-height:190px; height:190px; width:100%;
  display:flex; flex-direction:column; align-items:flex-start;
  padding:23px; text-align:left; border-radius:19px;
  background:rgba(255,255,255,.96);
  box-shadow:0 8px 28px rgba(49,33,92,.055);
  transition:transform .18s ease, box-shadow .18s ease;
}
.fcard:hover { transform:translateY(-3px); box-shadow:0 13px 32px rgba(81,57,145,.11); }
.fcard .i { flex:0 0 46px; width:46px; height:46px; display:flex; align-items:center; justify-content:center; border-radius:14px; background:#f0ebff; font-size:1.35rem; margin-bottom:15px; }
.fcard b { display:block; color:var(--ink); font-size:1.02rem; line-height:1.3; margin:0 0 7px; }
.fcard span { display:block; color:var(--muted); font-size:.9rem; line-height:1.5; }
.step-card { box-sizing:border-box; min-height:150px; height:100%; background:#fff; border:1px solid var(--line); border-radius:18px; padding:20px; box-shadow:0 7px 24px rgba(49,33,92,.04); }
.step-no { color:#8c6ee0; font-weight:800; font-size:.82rem; margin-bottom:12px; }
.step-card b { display:block; color:var(--ink); margin-bottom:7px; }
.step-card p { color:var(--muted); font-size:.88rem; line-height:1.6; margin:0; }
.model-card { box-sizing:border-box; min-height:150px; height:100%; background:rgba(255,255,255,.96); border:1px solid var(--line); border-radius:16px; padding:20px 17px; text-align:center; box-shadow:0 7px 24px rgba(49,33,92,.04); }
.model-card b { display:block; color:var(--ink); margin:8px 0 4px; }
.model-card span { color:var(--muted); font-size:.82rem; }
.cta-band { border-radius:24px; padding:2.5rem; background:linear-gradient(110deg,#f0ebff,#faf8ff 65%,#eee7ff); border:1px solid #e3daf9; text-align:center; }
.footer-note { color:#8b829e; font-size:.82rem; text-align:center; padding:2rem 0 0; }
.verdict { display:flex; align-items:center; gap:18px; border-radius:18px; padding:20px 22px; border:1px solid; background:#fff; }
.verdict.ok { border-color:#b9e6d2; background:#f3fbf7; }.verdict.bad { border-color:#f3c4ce; background:#fff7f8; }.verdict.mid { border-color:#f0d7a9; background:#fffbf2; }
.vi { font-size:2rem; color:var(--ink); }.vt { font:800 1.35rem/1.2 Inter,sans-serif; color:var(--ink); }.verdict.ok .vt{color:var(--good)}.verdict.bad .vt{color:var(--bad)}.verdict.mid .vt{color:var(--warm)}
.vc { margin-left:auto; text-align:right; }.vn { font:800 1.7rem/1 Inter,sans-serif; color:var(--ink); }
.lblf { color:var(--bad); font-weight:700; }.lblr { color:var(--good); font-weight:700; }
.chip { display:inline-block; margin:3px 4px 3px 0; padding:5px 11px; border-radius:99px; font-size:.86rem; border:1px solid; }
.chip.f { border-color:#f1bdc8; color:#a83b55; background:#fff4f6; }.chip.r { border-color:#b9e5cf; color:#176d4c; background:#f2fbf6; }
mark.f { background:#ffe0e6; color:#8f2943; border-radius:4px; padding:1px 3px; } mark.r { background:#dff5e9; color:#145d40; border-radius:4px; padding:1px 3px; }
.marked { line-height:1.9; white-space:pre-wrap; }
.stButton>button[kind="primary"] { background:linear-gradient(100deg,#704fd0,#9270e5); color:white; border:0; border-radius:12px; font-weight:700; padding:.62rem 1.35rem; box-shadow:0 8px 20px rgba(112,79,208,.18); }
.stButton>button[kind="primary"]:hover { background:linear-gradient(100deg,#5e3cbd,#805bd9); color:white; border:0; }
.stButton>button { border-radius:11px; }
.stTextArea textarea, .stTextInput input { background:#fff; border-color:#ded6ef; border-radius:12px; }
.stTabs [data-baseweb="tab-list"] { gap:8px; }.stTabs [aria-selected="true"] { color:#6748c2!important; }
[data-testid="stMetric"] { background:#fff; border:1px solid var(--line); border-radius:14px; padding:14px; }
@media(max-width:760px){.hero-wrap{grid-template-columns:1fr; padding:2.4rem 0}.hero-art{min-height:250px}.hero-title{font-size:2.8rem}.section{padding:2.4rem 0}.cta-band{padding:1.6rem}}
</style>
"""


def feature_card(icon, title, desc):
    return f'<div class="card fcard"><div class="i">{icon}</div><b>{title}</b><span>{desc}</span></div>'


def verdict_card(label, conf, agree, total, n_cal=None):
    kind = {"REAL": "ok", "FAKE": "bad"}.get(label, "mid")
    icon = {"REAL": "✓", "FAKE": "!"}.get(label, "?")
    title = {"REAL": "Model detected a genuine-news pattern", "FAKE": "Model detected a misinformation pattern"}.get(label, "Mixed signals: inconclusive")
    sub = (f"{agree} of {total} models agree" if label != "MIXED" else "Models disagree or are unsure. Try a longer, cleaner article.")
    note = f"Average score ({n_cal} calibrated models)" if n_cal and n_cal < total else "Average model score"
    return (f'<div class="verdict {kind}"><div class="vi">{icon}</div>'
            f'<div><div class="vt">{title}</div><div class="muted">{sub}</div></div>'
            f'<div class="vc"><div class="muted">{note}</div><div class="vn">{conf:.0%}</div></div></div>')


def chips(items, cls):
    import html
    return "".join(f'<span class="chip {cls}">{html.escape(str(t))}</span>' for t, _ in items) or '<span class="muted">None found</span>'
