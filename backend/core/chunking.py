# app/core/chunking.py
def chunk_postmortem(text, metadata):
    sections = split_by_headers(text)
    chunks = []

    for section, content in sections.items():
        if len(content) < 50:
            continue

        chunks.append({
            "text": content,
            "metadata": {
                **metadata,
                "chunk_type": section.lower()
            }
        })
    return chunks
