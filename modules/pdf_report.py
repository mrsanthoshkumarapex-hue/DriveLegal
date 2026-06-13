import os
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet

BASE_DIR = os.path.abspath(os.path.join(os.path.dirname(__file__), ".."))


def generate_pdf(score, category, risk):

    output_path = os.path.join(BASE_DIR, "DriveLegal_Report.pdf")
    pdf = SimpleDocTemplate(output_path)

    styles = getSampleStyleSheet()

    content = []

    title = Paragraph(
        "DriveLegal AI Safety Report",
        styles['Title']
    )

    content.append(title)

    content.append(Spacer(1, 20))

    content.append(
        Paragraph(
            f"Safety Score : {score}",
            styles['Normal']
        )
    )

    content.append(
        Paragraph(
            f"Driver Category : {category}",
            styles['Normal']
        )
    )

    content.append(
        Paragraph(
            f"Risk Prediction : {risk}",
            styles['Normal']
        )
    )

    pdf.build(content)

    return output_path