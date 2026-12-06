"""TruthLens: run with  streamlit run app.py"""
import hashlib
import html
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
sys.path.insert(0, str(ROOT))

import numpy as np
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
import streamlit as st

from ocr import MIN_WORDS_FOR_MODEL, OCRUnavailable, extract_text
from predict import explain_logreg, models_available, predict_all, summarize
from ui import CSS, chips, feature_card, verdict_card

RES = ROOT / "results"
NAMES = {"logreg": "Logistic Regression", "svm": "SVM", "random_forest": "Random Forest"}
VARIANT_ORDER = ["original", "source", "author", "url", "combined"]

st.set_page_config(page_title="TruthLens", page_icon="🛡️", layout="wide")
st.markdown(CSS, unsafe_allow_html=True)
st.session_state.setdefault("page", "Home")


def plot_style(fig):
    fig.update_layout(template="plotly_white", paper_bgcolor="rgba(0,0,0,0)", plot_bgcolor="rgba(0,0,0,0)",
                      font=dict(color="#34294f"), margin=dict(l=10, r=10, t=40, b=10),
                      colorway=["#7652D6", "#A58AE8", "#C7B7F2"])
    return fig


# ------------------------------------------------------------------ header / navigation
c1, c2 = st.columns([1, 1.5])
c1.markdown('<div class="brand">✦ Truth<span>Lens</span></div>', unsafe_allow_html=True)
c2.radio("Navigation", ["Home", "News Detector", "Analysis"], key="page", horizontal=True,
         label_visibility="collapsed")


# ------------------------------------------------------------------ page 1: home
def home():
    st.markdown("""
    <section class="hero-wrap">
      <div>
        <div class="eyebrow">✦ AI-powered news pattern analysis</div>
        <h1 class="hero-title">Welcome to<br><span class="grad">TruthLens</span></h1>
        <p class="hero-copy">Look beyond the headline. Explore the language patterns behind news, compare machine-learning models, and understand what influences each prediction.</p>
      </div>
      <div class="hero-art">
        <div class="news-preview">
          <div class="preview-top"><span>TRUTHLENS · NEWS INSIGHT</span><span class="preview-pill">AI analysis</span></div>
          <div style="font-weight:800;color:#2b2144;font-size:1.1rem;line-height:1.4">Understand the story behind the words.</div>
          <div class="preview-line"></div><div class="preview-line mid"></div><div class="preview-line short"></div>
          <div class="preview-result"><span style="font-size:1.2rem">✦</span><span>Prediction patterns · Model comparison · Explanations</span></div>
        </div>
      </div>
    </section>
    """, unsafe_allow_html=True)
    cta1, cta2, _ = st.columns([1.15, 1.25, 4])
    with cta1:
        st.button("Get started →", type="primary", use_container_width=True,
                  on_click=lambda: st.session_state.update(page="News Detector"))
    with cta2:
        st.markdown('<a href="#discover-truthlens" style="display:inline-block;padding:10px 16px;border:1px solid #ded6ef;border-radius:11px;color:#6748c2;text-decoration:none;font-weight:650;text-align:center;width:100%">Explore the platform ↓</a>', unsafe_allow_html=True)

    st.markdown("""
    <section class="section" id="discover-truthlens">
      <div class="section-kicker">About the project</div>
      <div class="section-title">A clearer way to examine news patterns</div>
      <p class="section-copy">TruthLens is an explainable machine-learning prototype that analyses article text and screenshot extracts. It compares predictions from multiple models and highlights words that influenced the Logistic Regression model.</p>
    </section>
    """, unsafe_allow_html=True)
    feats = [("🎯", "Analyse", "Explore patterns associated with genuine and misleading news."),
             ("💡", "Explain", "See which words influence a model's prediction."),
             ("▥", "Compare", "Compare Logistic Regression, SVM and Random Forest."),
             ("⌕", "Investigate", "Explore model performance, dataset bias and shortcuts.")]
    cols = st.columns(4, gap="medium")
    for col, item in zip(cols, feats):
        col.markdown(feature_card(*item), unsafe_allow_html=True)

    st.markdown("""
    <section class="section">
      <div class="section-kicker">How it works</div>
      <div class="section-title">From article to explanation</div>
      <p class="section-copy">A simple workflow that makes the model's process easier to understand.</p>
    </section>
    """, unsafe_allow_html=True)
    steps = [("01", "Provide news text", "Paste an English article or upload a screenshot for text extraction."),
             ("02", "Compare model outputs", "Three trained classifiers analyse the text using learned patterns."),
             ("03", "Explore the explanation", "Review influential words and understand where models agree or differ.")]
    for col, (num, title, desc) in zip(st.columns(3, gap="medium"), steps):
        col.markdown(f'<div class="step-card"><div class="step-no">STEP {num}</div><b>{title}</b><p>{desc}</p></div>', unsafe_allow_html=True)

    st.markdown("""
    <section class="section">
      <div class="section-kicker">Under the hood</div>
      <div class="section-title">Three machine-learning models</div>
      <p class="section-copy">TruthLens compares different classification approaches. Model agreement is informative, but it is not independent factual verification.</p>
    </section>
    """, unsafe_allow_html=True)
    models = [("LR", "Logistic Regression", "Linear text classifier"), ("SVM", "Support Vector Machine", "Margin-based classifier"), ("RF", "Random Forest", "Ensemble of decision trees")]
    for col, (short, title, desc) in zip(st.columns(3, gap="medium"), models):
        col.markdown(f'<div class="model-card"><div style="display:inline-flex;width:42px;height:42px;align-items:center;justify-content:center;border-radius:13px;background:#f0ebff;color:#6849c3;font-weight:850">{short}</div><b>{title}</b><span>{desc}</span></div>', unsafe_allow_html=True)

    st.markdown("""
    <section class="section">
      <div class="cta-band">
        <div class="section-kicker">Start exploring</div>
        <div class="section-title">Ready to look beyond the headline?</div>
        <p class="section-copy" style="margin:0 auto 1.2rem">Analyse an article, compare model outputs and explore the words that shape a prediction.</p>
      </div>
    </section>
    <div class="footer-note">TruthLens · An explainable fake-news pattern classification prototype<br>Predictions are not fact-checks and should not be treated as proof that a claim is true or false.</div>
    """, unsafe_allow_html=True)
    st.button("Start analysing news →", type="primary", use_container_width=False,
              on_click=lambda: st.session_state.update(page="News Detector"))


# ------------------------------------------------------------------ page 2: detector
@st.cache_data(show_spinner=False, max_entries=20)
def run_ocr(data: bytes):
    return extract_text(data)


def highlight(text, fake, real):
    """
    Highlight influential words from the Logistic Regression model.
    """

    cls = {}

    for terms, c in ((fake, "f"), (real, "r")):

        for term, _ in terms:
            cls[" ".join(term.lower().split())] = c

    if not cls:
        return html.escape(text)

    alts = sorted(cls, key=len, reverse=True)

    pat = re.compile(
        r"(?<!\w)("
        + "|".join(
            r"\s+".join(map(re.escape, t.split()))
            for t in alts
        )
        + r")(?!\w)",
        re.IGNORECASE
    )

    out = []
    last = 0

    for m in pat.finditer(text):

        out.append(html.escape(text[last:m.start()]))

        term_key = " ".join(
            m.group(1).lower().split()
        )

        out.append(
            f'<mark class="{cls[term_key]}">'
            f'{html.escape(m.group(1))}</mark>'
        )

        last = m.end()

    out.append(html.escape(text[last:]))

    return "".join(out)


def detector():

    st.markdown("## News Detector")

    st.caption(
        "Paste a news article or upload a screenshot "
        "to analyse its writing patterns."
    )

    mode = st.segmented_control(
        "Input",
        ["Paste text", "Upload screenshot"],
        default="Paste text",
        label_visibility="collapsed"
    ) or "Paste text"

    text = ""

    # --------------------------------------------------------------
    # INPUT: PASTE TEXT
    # --------------------------------------------------------------

    if mode == "Paste text":

        text = st.text_area(
            "Article text",
            height=220,
            placeholder=f"Paste at least {MIN_WORDS_FOR_MODEL} words..."
        )

    # --------------------------------------------------------------
    # INPUT: UPLOAD SCREENSHOT
    # --------------------------------------------------------------

    else:

        up = st.file_uploader(
            "News screenshot",
            type=["png", "jpg", "jpeg", "webp"]
        )

        if up:

            data = up.getvalue()

            try:

                with st.spinner("Reading the image..."):
                    res = run_ocr(data)

            except OCRUnavailable as e:

                st.error(str(e))
                return

            except Exception as e:

                st.error(f"Could not read this image: {e}")
                return

            for w in res.warnings:
                st.warning(w)

            key = hashlib.md5(data).hexdigest()

            if (
                st.session_state.get("ocr_key") != key
                or "ocr_text" not in st.session_state
            ):

                st.session_state.update(
                    ocr_key=key,
                    ocr_text=res.text
                )

            text = st.text_area(
                "Extracted text (edit to fix OCR mistakes)",
                key="ocr_text",
                height=220
            )

    # --------------------------------------------------------------
    # ANALYSE NEWS
    # --------------------------------------------------------------

    if st.button("✦ Analyse News", type="primary"):

        if len(text.split()) < MIN_WORDS_FOR_MODEL:

            st.error(
                f"Please provide at least {MIN_WORDS_FOR_MODEL} words."
            )
            return

        if not models_available():

            st.info(
                "The three WELFake models were not found. "
                "Please check your models folder."
            )
            return

        try:

            with st.spinner("Analysing..."):

                st.session_state["analysis"] = {
                    "text": text,
                    "rows": predict_all(text),
                    "expl": explain_logreg(text)
                }

        except Exception as e:

            st.session_state.pop("analysis", None)

            st.error(f"Could not analyse this text: {e}")
            return

    # --------------------------------------------------------------
    # DISPLAY RESULTS
    # --------------------------------------------------------------

    a = st.session_state.get("analysis")

    if not a:
        return

    if text.strip() != a["text"].strip():

        st.info(
            "The text has changed since the last analysis. "
            "Click Analyse News to update the result."
        )
        return

    rows = a["rows"]

    # Separate IFND and WELFake predictions

    ifnd_rows = [
        r for r in rows
        if r["model"] == "IFND Logistic Regression"
    ]

    welfake_rows = [
        r for r in rows
        if r["model"] != "IFND Logistic Regression"
    ]

    st.write("")

    # --------------------------------------------------------------
    # PRIMARY ASSESSMENT: IFND
    # --------------------------------------------------------------

    st.markdown("### IFND-based news assessment")

    if ifnd_rows:

        ifnd = ifnd_rows[0]

        if ifnd["label"] == "FAKE":

            st.warning(
                f"IFND model prediction: **Likely Fake** "
                f"(P(fake) = {ifnd['p_fake']:.1%})"
            )

        else:

            st.success(
                f"IFND model prediction: **Likely Genuine** "
                f"(P(fake) = {ifnd['p_fake']:.1%})"
            )

        st.caption(
            f"Classification threshold: {ifnd['threshold']:.4f}. "
            "This is a model prediction, not independent fact verification."
        )

    else:

        st.info(
            "IFND model is unavailable. "
            "Showing WELFake model predictions only."
        )

    # --------------------------------------------------------------
    # WELFAKE MODEL COMPARISON
    # --------------------------------------------------------------

    st.markdown("### WELFake model comparison")

    if welfake_rows:

        cols = st.columns(len(welfake_rows))

        for col, r in zip(cols, welfake_rows):

            with col:

                label_class = (
                    "lblf" if r["label"] == "FAKE"
                    else "lblr"
                )

                st.markdown(
                    f'<div class="card">'
                    f'<b>{r["model"]}</b><br>'
                    f'<span class="{label_class}">'
                    f'{r["label"]}</span></div>',
                    unsafe_allow_html=True
                )

                if r["score_type"] == "probability":

                    st.progress(
                        r["p_fake"],
                        text=f'P(fake) = {r["p_fake"]:.2f}'
                    )

                else:

                    st.progress(
                        r["p_fake"],
                        text=(
                            f'Score = {r["p_fake"]:.2f} '
                            '(uncalibrated, not a probability)'
                        )
                    )

    # --------------------------------------------------------------
    # MODEL DISAGREEMENT
    # --------------------------------------------------------------

    if ifnd_rows and welfake_rows:

        ifnd_label = ifnd_rows[0]["label"]

        welfake_labels = [
            r["label"] for r in welfake_rows
        ]

        if any(
            label != ifnd_label
            for label in welfake_labels
        ):

            st.warning(
                "Models disagree. The WELFake-trained models and "
                "IFND-trained model may respond differently to "
                "dataset-specific language patterns. "
                "Review the predictions cautiously."
            )

        else:

            st.info(
                "All four models produced the same classification label."
            )

    st.caption(
        "Predictions reflect learned language patterns. "
        "They do not establish whether an article's claims "
        "are factually true or false."
    )

    # --------------------------------------------------------------
    # LOGISTIC REGRESSION EXPLANATION
    # --------------------------------------------------------------

    fake, real = a["expl"]

    st.markdown(
        "#### Explanation: top influential words "
        "(WELFake Logistic Regression)"
    )

    st.markdown(
        f'<div class="card">'
        f'<b>Pushing toward FAKE</b><br>'
        f'{chips(fake, "f")}<br><br>'
        f'<b>Pushing toward REAL</b><br>'
        f'{chips(real, "r")}'
        f'</div>',
        unsafe_allow_html=True
    )

    # --------------------------------------------------------------
    # HIGHLIGHTED ARTICLE TEXT
    # --------------------------------------------------------------

    st.markdown("#### Highlighted text")

    st.html(
        f'<div class="card marked">'
        f'{highlight(a["text"], fake, real)}'
        f'</div>'
    )

    # --------------------------------------------------------------
    # EVIDENCE VERIFICATION NOTICE
    # --------------------------------------------------------------

    st.markdown(
        '<div class="card muted" style="margin-top:14px">'
        '🔎 <b>Evidence verification</b> '
        '(supported / contradicted / unverified) is not connected yet. '
        'It will appear here as a separate result.'
        '</div>',
        unsafe_allow_html=True
    )


# ------------------------------------------------------------------
# ------------------------------------------------------------------ page 3: analysis
def analysis():
    st.markdown("## Model & Research Analysis")
    st.caption("Every figure here is read from your own results files.")
    mp = RES / "metrics.csv"
    if not mp.exists():
        st.info("No results yet. Add your experiment outputs to the `results` folder, then reload this page."); return
    m = pd.read_csv(mp)
    m["model"] = m["model"].map(NAMES).fillna(m["model"])
    test = m[m["split"] == "test"]
    order = [v for v in VARIANT_ORDER if v in set(test["variant"])]
    t1, t2, t3 = st.tabs(["Model Performance", "Shortcut Audit", "Cross-Dataset Test"])

    with t1:
        v = st.selectbox("Text variant", order)
        d = test[test["variant"] == v]
        st.dataframe(d[["model", "accuracy", "precision", "recall", "f1", "roc_auc"]].round(4), hide_index=True,
                     use_container_width=True)
        long = d.melt(id_vars="model", value_vars=["accuracy", "precision", "recall", "f1"])
        fig = px.bar(long, x="variable", y="value", color="model", barmode="group", title="Test-set metrics",
                     text_auto=".3f")
        fig.update_yaxes(range=[0, 1.05])
        st.plotly_chart(plot_style(fig), use_container_width=True)
        cm_path = RES / "confusion.json"
        if cm_path.exists():
            with open(cm_path) as fh:
                cm_all = json.load(fh)
            mdl = st.selectbox("Confusion matrix for", list(d["model"]))
            code = {n: k for k, n in NAMES.items()}[mdl]
            key = f"{v}|{code}"
            if key not in cm_all:
                st.info(f"No confusion matrix stored for {key}."); return
            z = np.array(cm_all[key])
            fig = go.Figure(go.Heatmap(z=z, x=["REAL", "FAKE"], y=["REAL", "FAKE"], text=z, texttemplate="%{text}",
                                       colorscale="Purples", showscale=False))
            fig.update_layout(title=f"{mdl} ({v})", xaxis_title="Predicted", yaxis_title="Actual")
            fig.update_yaxes(autorange="reversed")
            st.plotly_chart(plot_style(fig), use_container_width=True)

    with t2:
        metric = st.radio("Metric", ["f1", "accuracy"], horizontal=True)
        fig = px.bar(test, x="variant", y=metric, color="model", barmode="group",
                     category_orders={"variant": order}, title=f"Test {metric} by masking variant", text_auto=".3f")
        fig.update_yaxes(range=[0, 1.05])
        st.plotly_chart(plot_style(fig), use_container_width=True)
        cp = RES / "mask_coverage.csv"
        if cp.exists():
            st.markdown("**How many test articles each mask changed**")
            st.dataframe(pd.read_csv(cp), hide_index=True)
        tp = RES / "lr_top_terms_original.csv"
        if tp.exists():
            v2 = st.selectbox("Top Logistic Regression terms for", order, key="terms_v")
            p = RES / f"lr_top_terms_{v2}.csv"
            if p.exists():
                st.dataframe(pd.read_csv(p).round(3), hide_index=True, use_container_width=True)
        st.caption("A drop after masking suggests the model relied on that marker. Masking can also remove "
                   "legitimate signal, so interpret the drop together with the coverage table.")

    with t3:
        cd = RES / "cross_dataset.csv"
        if cd.exists():
            st.dataframe(pd.read_csv(cd).round(4), hide_index=True, use_container_width=True)
        else:
            st.info("Cross-dataset results (trained on WELFake, tested on ISOT) will appear here once that experiment is run.")


{"Home": home, "News Detector": detector, "Analysis": analysis}[st.session_state["page"]]()
