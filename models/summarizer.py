def generate_summary(transcript):
    """
    Generate a simple summary and keywords from the transcript.
    """

    # Clean transcript
    text = " ".join(transcript.split())

    # First 3 sentences as summary
    sentences = text.split(".")
    summary = ".".join(sentences[:3]).strip()

    if not summary:
        summary = text[:500]

    # Extract simple keywords
    words = text.split()

    stop_words = {
        "the", "is", "a", "an", "and", "or", "to", "of", "in", "on",
        "for", "with", "that", "this", "it", "are", "was", "were",
        "be", "as", "at", "by", "from", "has", "have", "had"
    }

    freq = {}

    for word in words:
        word = word.lower().strip(".,!?()[]{}\"'")
        if len(word) > 3 and word not in stop_words:
            freq[word] = freq.get(word, 0) + 1

    keywords = sorted(freq, key=freq.get, reverse=True)[:10]

    return summary, keywords