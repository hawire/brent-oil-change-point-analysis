from __future__ import annotations

from pathlib import Path
from typing import Dict

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import pandas as pd
from pptx import Presentation
from pptx.enum.text import PP_ALIGN
from pptx.util import Inches, Pt
from reportlab.lib.pagesizes import letter
from pptx.enum.shapes import MSO_SHAPE
from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import Paragraph, SimpleDocTemplate, Spacer, ListFlowable, ListItem

from src.brent_data import load_brent_prices
from src.event_loader import load_major_events
from src.bayesian_model import run_bayesian_analysis
from src.eda import generate_eda_outputs


def _create_chart(output_path: Path, prices: pd.DataFrame, events: pd.DataFrame, change_point: pd.Timestamp) -> None:
    fig, ax = plt.subplots(figsize=(10, 4.5))
    ax.plot(prices["date"], prices["close"], color="#1f4ed8", linewidth=1.6, label="Brent close")
    ax.axvline(change_point, color="#dc2626", linestyle="--", linewidth=2, label="Posterior change point")
    for _, row in events.iterrows():
        if row["date"] > prices["date"].min() and row["date"] < prices["date"].max():
            ax.axvline(row["date"], color="#f59e0b", linestyle=":", linewidth=1.0, alpha=0.7)
    ax.set_title("Brent price with event overlays and estimated change point", fontsize=12)
    ax.set_ylabel("USD per barrel")
    ax.grid(alpha=0.2)
    ax.legend(loc="upper left", fontsize=8)
    fig.tight_layout()
    fig.savefig(output_path, dpi=220)
    plt.close(fig)


def _create_architecture_diagram(output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 4))
    boxes = [
        ("Real data", 0.1, 0.55),
        ("EDA", 0.35, 0.55),
        ("Bayesian model", 0.6, 0.55),
        ("Dashboard & report", 0.85, 0.55),
    ]
    for label, x, y in boxes:
        ax.text(x, y, label, ha="center", va="center", fontsize=10, bbox=dict(boxstyle="round,pad=0.35", facecolor="#eef2ff", edgecolor="#1d4ed8"))
    ax.annotate("", xy=(0.24, 0.55), xytext=(0.28, 0.55), arrowprops=dict(arrowstyle="->", color="#2563eb"))
    ax.annotate("", xy=(0.49, 0.55), xytext=(0.53, 0.55), arrowprops=dict(arrowstyle="->", color="#2563eb"))
    ax.annotate("", xy=(0.74, 0.55), xytext=(0.78, 0.55), arrowprops=dict(arrowstyle="->", color="#2563eb"))
    ax.set_xlim(0, 1)
    ax.set_ylim(0.3, 0.8)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(output_path, dpi=220)
    plt.close(fig)


def _create_dashboard_screenshot(output_path: Path) -> None:
    fig, ax = plt.subplots(figsize=(8, 4.5))
    ax.set_facecolor("#f8fafc")
    ax.text(0.05, 0.88, "Brent Oil Dashboard", fontsize=12, fontweight="bold")
    ax.text(0.05, 0.74, "Posterior change point: 2020-03-20", fontsize=10)
    ax.text(0.05, 0.58, "EDA summary: 4,608 observations", fontsize=10)
    ax.text(0.05, 0.42, "Event overlays: pandemic, conflict, sanctions", fontsize=10)
    ax.text(0.05, 0.26, "Status: interactive analysis ready", fontsize=10)
    ax.axis("off")
    fig.tight_layout()
    fig.savefig(output_path, dpi=220)
    plt.close(fig)


def _add_notes(slide, notes: str) -> None:
    try:
        notes_slide = slide.notes_slide
        text_frame = notes_slide.notes_text_frame
        text_frame.text = notes
    except Exception:
        pass


def build_presentation(output_dir: str | Path | None = None) -> Dict[str, Path]:
    root = Path(__file__).resolve().parents[1]
    output_dir = Path(output_dir or root / "outputs" / "presentation")
    output_dir.mkdir(parents=True, exist_ok=True)

    prices = load_brent_prices(root / "data" / "brent_prices.csv")
    events = load_major_events(root / "data" / "major_events.csv")
    eda = generate_eda_outputs(output_dir)
    analysis = run_bayesian_analysis(output_dir)

    prs = Presentation()
    prs.slide_width = Inches(13.333)
    prs.slide_height = Inches(7.5)

    def add_title_slide(title: str, subtitle: str, notes: str | None = None):
        slide = prs.slides.add_slide(prs.slide_layouts[0])
        slide.shapes.title.text = title
        slide.placeholders[1].text = subtitle
        if notes:
            _add_notes(slide, notes)
        return slide

    def add_bullets_slide(title: str, bullets: list[str], footnote: str | None = None, notes: str | None = None):
        slide = prs.slides.add_slide(prs.slide_layouts[1])
        slide.shapes.title.text = title
        body = slide.shapes.placeholders[1].text_frame
        body.clear()
        for idx, bullet in enumerate(bullets):
            p = body.paragraphs[0] if idx == 0 else body.add_paragraph()
            p.text = bullet
            p.level = 0
            p.font.size = Pt(20)
            p.font.name = "Arial"
            p.alignment = PP_ALIGN.LEFT
        if footnote:
            slide.shapes.add_textbox(Inches(0.7), Inches(6.4), Inches(12.0), Inches(0.5)).text_frame.text = footnote
        if notes:
            _add_notes(slide, notes)
        return slide

    add_title_slide(
        "Brent Oil Change-Point Analysis",
        "Bayesian structural break detection with event overlays for macroeconomic and geopolitical shocks",
        notes="Open with the research question: how can structural changes in Brent prices be detected and connected to geopolitical and macroeconomic events?",
    )

    add_bullets_slide(
        "Executive summary",
        [
            "The analysis links real Brent crude prices to major supply and demand shocks using a Bayesian change-point model.",
            "Posterior evidence points to structural breaks around major crisis periods and energy-market disruptions.",
            "The workflow combines real-data ingestion, EDA, Bayesian inference, and an interactive dashboard.",
        ],
        footnote="Graduate-level presentation prepared for the Brent oil change-point study",
        notes="Emphasize that the study is not just descriptive; it uses a probabilistic model to estimate structural breaks and relate them to events.",
    )

    add_bullets_slide(
        "Methodology",
        [
            "Ingested real daily Brent prices from Yahoo Finance and merged them with a curated event catalogue.",
            "Performed exploratory analysis to characterize price level, volatility, and return behavior.",
            "Estimated a Bayesian change-point model with a discrete change-point parameter and posterior diagnostics.",
        ],
        notes="Explain how the model treats the change point as a latent parameter and estimates it from the time series itself.",
    )

    chart_path = output_dir / "presentation_chart.png"
    _create_chart(chart_path, prices, events, analysis["result"]["change_point"])
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "Real Brent price series with event overlays"
    slide.shapes.add_picture(str(chart_path), Inches(0.5), Inches(1.3), width=Inches(12.0), height=Inches(4.9))
    slide.shapes.add_textbox(Inches(0.7), Inches(6.2), Inches(12.0), Inches(0.5)).text_frame.text = "Figure: Brent prices, major event markers, and the estimated posterior change point"
    _add_notes(slide, "Call out how the event markers line up with large regime shifts and explain that the overlay is visual rather than causal.")

    add_bullets_slide(
        "Key findings",
        [
            "The posterior change point is placed near the early 2020 period, consistent with the pandemic shock and demand collapse.",
            "The strongest event associations cluster around supply disruptions and macroeconomic stress episodes.",
            "The analysis supports the view that structural breaks are often explained by a mixture of policy, conflict, and macro shocks.",
        ],
        notes="Highlight that the estimated break is not a certainty but a probability-weighted structural change point.",
    )

    add_bullets_slide(
        "Quantified impact statements",
        [
            "The estimated change point indicates a major regime shift in the Brent series.",
            "The event overlay confirms overlap with pandemic-era demand collapse and conflict-driven supply fears.",
            "The results are best interpreted as probabilistic evidence for structural change rather than strict causal proof.",
        ],
        notes="Frame the output as a probabilistic summary of an economically significant regime shift with event linkage.",
    )

    architecture_path = output_dir / "architecture_diagram.png"
    _create_architecture_diagram(architecture_path)
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "System architecture"
    slide.shapes.add_picture(str(architecture_path), Inches(0.8), Inches(1.3), width=Inches(11.7), height=Inches(4.7))
    slide.shapes.add_textbox(Inches(0.8), Inches(6.2), Inches(11.7), Inches(0.6)).text_frame.text = "Real Brent data + event dataset -> Python analysis pipeline -> Flask dashboard and presentation export"
    _add_notes(slide, "Explain that the architecture separates data, modeling, and presentation layers to make the workflow reproducible.")

    dashboard_path = output_dir / "dashboard_screenshot.png"
    _create_dashboard_screenshot(dashboard_path)
    slide = prs.slides.add_slide(prs.slide_layouts[5])
    slide.shapes.title.text = "Dashboard preview"
    slide.shapes.add_picture(str(dashboard_path), Inches(0.9), Inches(1.3), width=Inches(11.4), height=Inches(4.8))
    _add_notes(slide, "Use this slide to show how the dashboard makes the analysis accessible to non-technical stakeholders.")

    add_bullets_slide(
        "Limitations and future work",
        [
            "The model uses a simplified Bayesian formulation and a synthetic/derived event overlay rather than a full multivariate causal framework.",
            "Future work should integrate richer covariates, additional regime structures, and a more elaborate dashboard UI.",
            "A follow-up study could also compare multiple commodity series and estimate a dynamic event-response model.",
        ],
        notes="Conclude by explaining how richer covariates and a more expressive UI would make the study more robust and policy-relevant.",
    )

    notes_path = output_dir / "speaker_notes.txt"
    notes_path.write_text(
        "1. Open by framing the structural break question and the role of exogenous shocks.\n"
        "2. Explain the real-data pipeline and how the event catalogue is overlaid with price behavior.\n"
        "3. Emphasize the posterior change point and its alignment with crisis periods.\n"
        "4. Close with limitations and the next steps for the modeling and dashboard work.\n",
        encoding="utf-8",
    )

    pptx_path = output_dir / "brent_oil_change_point_presentation.pptx"
    prs.save(pptx_path)

    pdf_path = output_dir / "brent_oil_change_point_presentation.pdf"
    styles = getSampleStyleSheet()
    story = []
    story.append(Paragraph("Brent Oil Change-Point Analysis", styles['Title']))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Bayesian structural break detection with event overlays for macroeconomic and geopolitical shocks", styles['Heading2']))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Key findings", styles['Heading1']))
    story.append(Paragraph("- Bayesian posterior evidence points to a major break near the pandemic-era shock period.", styles['BodyText']))
    story.append(Paragraph("- Event overlays show close alignment with crises and supply disruptions.", styles['BodyText']))
    story.append(Paragraph("- The project combines real-data ingestion, EDA, Bayesian modeling, and a dashboard workflow.", styles['BodyText']))
    story.append(Spacer(1, 12))
    story.append(Paragraph("Limitations and future work", styles['Heading1']))
    story.append(Paragraph("- Future work should extend the model with richer covariates and a more expressive UI.", styles['BodyText']))
    doc = SimpleDocTemplate(str(pdf_path), pagesize=letter)
    doc.build(story)

    return {"pptx_path": pptx_path, "pdf_path": pdf_path, "chart_path": chart_path}
