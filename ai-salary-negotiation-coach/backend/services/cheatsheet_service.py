import json
import io
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from reportlab.lib.units import inch
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from models.offer_analysis import OfferAnalysis


def generate_cheatsheet_pdf(offer: OfferAnalysis) -> bytes:
    buffer = io.BytesIO()
    doc = SimpleDocTemplate(buffer, pagesize=letter,
                           topMargin=0.5*inch, bottomMargin=0.5*inch,
                           leftMargin=0.6*inch, rightMargin=0.6*inch)

    styles = getSampleStyleSheet()
    elements = []

    # Custom styles
    title_style = ParagraphStyle('CustomTitle', parent=styles['Title'],
                                  fontSize=20, textColor=HexColor('#059669'),
                                  spaceAfter=6)
    subtitle_style = ParagraphStyle('CustomSubtitle', parent=styles['Normal'],
                                     fontSize=11, textColor=HexColor('#64748B'),
                                     spaceAfter=12, alignment=TA_CENTER)
    heading_style = ParagraphStyle('CustomHeading', parent=styles['Heading2'],
                                    fontSize=13, textColor=HexColor('#1E293B'),
                                    spaceBefore=10, spaceAfter=6)
    body_style = ParagraphStyle('CustomBody', parent=styles['Normal'],
                                 fontSize=10, leading=14, spaceAfter=4)
    bold_style = ParagraphStyle('BoldBody', parent=body_style, fontName='Helvetica-Bold')

    # Title
    elements.append(Paragraph("Salary Negotiation Cheat Sheet", title_style))
    elements.append(Paragraph(f"{offer.job_title} — {offer.company_name or 'Your Company'}", subtitle_style))
    elements.append(Spacer(1, 8))

    # Offer Summary
    elements.append(Paragraph("📋 Offer Summary", heading_style))
    summary_data = [
        ["Position:", offer.job_title],
        ["Company:", offer.company_name or "N/A"],
        ["Location:", f"{offer.city}, {offer.country}"],
        ["Offered Salary:", f"${offer.offered_salary:,.0f} {offer.currency}"],
        ["Fairness:", f"{offer.fairness_rating.replace('_', ' ').title()} (Score: {offer.fairness_score}/100)"],
    ]
    summary_table = Table(summary_data, colWidths=[1.5*inch, 4.5*inch])
    summary_table.setStyle(TableStyle([
        ('FONTNAME', (0, 0), (0, -1), 'Helvetica-Bold'),
        ('FONTSIZE', (0, 0), (-1, -1), 10),
        ('VALIGN', (0, 0), (-1, -1), 'TOP'),
        ('BOTTOMPADDING', (0, 0), (-1, -1), 4),
    ]))
    elements.append(summary_table)
    elements.append(Spacer(1, 8))

    # Market Benchmark
    elements.append(Paragraph("📊 Market Benchmark", heading_style))
    elements.append(Paragraph(f"<b>Low:</b> ${offer.market_low:,.0f} | <b>Mid:</b> ${offer.market_mid:,.0f} | <b>High:</b> ${offer.market_high:,.0f}", body_style))
    elements.append(Paragraph("<i>⚠️ AI-estimated benchmarks. Verify with Glassdoor, LinkedIn Salary, or Levels.fyi</i>", ParagraphStyle('Disclaimer', parent=body_style, fontSize=8, textColor=HexColor('#94A3B8'))))
    elements.append(Spacer(1, 6))

    # Counter Offer Range
    elements.append(Paragraph("💰 Recommended Counter Offer", heading_style))
    if offer.recommended_counter_min and offer.recommended_counter_max:
        elements.append(Paragraph(
            f"<b>${offer.recommended_counter_min:,.0f} — ${offer.recommended_counter_max:,.0f}</b>",
            ParagraphStyle('Counter', parent=bold_style, fontSize=14, textColor=HexColor('#059669'))
        ))
    elements.append(Spacer(1, 4))

    # Talking Points
    elements.append(Paragraph("🎯 Key Talking Points", heading_style))
    try:
        points = json.loads(offer.talking_points) if offer.talking_points else []
    except json.JSONDecodeError:
        points = []
    for point in points[:5]:
        elements.append(Paragraph(f"• {point}", body_style))
    elements.append(Spacer(1, 6))

    # Counter Justification
    if offer.counter_justification:
        elements.append(Paragraph("📝 Justification", heading_style))
        elements.append(Paragraph(offer.counter_justification[:500], body_style))
        elements.append(Spacer(1, 6))

    # Benefits Advice
    elements.append(Paragraph("🔄 If Salary Is Firm", heading_style))
    try:
        benefits = json.loads(offer.benefits_advice) if offer.benefits_advice else {}
    except json.JSONDecodeError:
        benefits = {}
    if isinstance(benefits, dict):
        if benefits.get("if_salary_firm"):
            elements.append(Paragraph(f"• {benefits['if_salary_firm']}", body_style))
        for ask in benefits.get("recommended_asks", [])[:3]:
            elements.append(Paragraph(f"• Ask for: {ask}", body_style))
    elements.append(Spacer(1, 6))

    # What NOT to say
    elements.append(Paragraph("🚫 What NOT to Say", heading_style))
    donts = [
        "Don't say 'I need more money' — say 'Based on my research, the market rate is...'",
        "Don't give a range — give your target number and justify it",
        "Don't accept on the spot — say 'I'd like a day to review'",
        "Don't mention personal financial needs as justification",
    ]
    for dont in donts:
        elements.append(Paragraph(f"• {dont}", body_style))

    doc.build(elements)
    return buffer.getvalue()
