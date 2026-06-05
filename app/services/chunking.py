def paragraph_chunk(
    text: str
):

    paragraphs = text.split("\n\n")

    return [
        p.strip()
        for p in paragraphs
        if p.strip()
    ]