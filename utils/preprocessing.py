from reportlab.lib.styles import getSampleStyleSheet
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer


def create_pdf_report(
    filename,
    transcript,
    summary,
    topics,
    keywords
):
    """
    Create a PDF report containing the podcast analysis.
    """

    document = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    elements = []

    # ---------------------------
    # Title
    # ---------------------------

    elements.append(
        Paragraph(
            "<b>Automated Podcast Transcription and Topic Segmentation Report</b>",
            styles["Title"]
        )
    )

    elements.append(Spacer(1, 20))

    # ---------------------------
    # Summary
    # ---------------------------

    elements.append(
        Paragraph("<b>Summary</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(summary, styles["BodyText"])
    )

    elements.append(Spacer(1, 15))

    # ---------------------------
    # Keywords
    # ---------------------------

    elements.append(
        Paragraph("<b>Keywords</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(", ".join(keywords), styles["BodyText"])
    )

    elements.append(Spacer(1, 15))

    # ---------------------------
    # Topics
    # ---------------------------

    elements.append(
        Paragraph("<b>Topic Segments</b>", styles["Heading2"])
    )

    for topic in topics:

        elements.append(
            Paragraph(
                f"<b>{topic['title']}</b>",
                styles["Heading3"]
            )
        )

        elements.append(
            Paragraph(
                topic["content"],
                styles["BodyText"]
            )
        )

        elements.append(Spacer(1, 10))

    # ---------------------------
    # Transcript
    # ---------------------------

    elements.append(
        Paragraph("<b>Full Transcript</b>", styles["Heading2"])
    )

    elements.append(
        Paragraph(transcript, styles["BodyText"])
    )

    document.build(elements)