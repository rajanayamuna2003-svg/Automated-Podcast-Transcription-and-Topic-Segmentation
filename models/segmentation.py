def segment_topics(transcript):
    """
    Simple topic segmentation based on the transcript.
    Splits the transcript into paragraphs.
    """

    paragraphs = [p.strip() for p in transcript.split("\n\n") if p.strip()]

    topics = []

    if not paragraphs:
        return [{
            "title": "Transcript",
            "content": transcript
        }]

    for i, paragraph in enumerate(paragraphs, start=1):
        topics.append({
            "title": f"Topic {i}",
            "content": paragraph
        })

    return topics