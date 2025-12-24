from typing import List, Dict

def chunk_text(
    documents: List[Dict],
    chunk_size: int = 500,
    overlap: int = 100
) -> List[Dict]:
    """
    Split documents into overlapping text chunks.

    Input:
    [
        {
            "text": "...",
            "metadata": {...}
        }
    ]

    Output:
    [
        {
            "text": "chunk text",
            "metadata": {
                ...,
                "chunk_index": 0
            }
        }
    ]
    """
    chunks = []

    for doc in documents:
        text = doc["text"]
        metadata = doc["metadata"]

        start = 0
        chunk_index = 0

        while start < len(text):
            end = start + chunk_size
            chunk_text = text[start:end]

            if chunk_text.strip():
                chunk_metadata = metadata.copy()
                chunk_metadata["chunk_index"] = chunk_index

                chunks.append({
                    "text": chunk_text.strip(),
                    "metadata": chunk_metadata
                })

            start += chunk_size - overlap
            chunk_index += 1

    return chunks
