from pathlib import Path
import frontmatter

from app.core.chunking import chunk_postmortem
from app.core.embeddings import embed
from app.services.endee import endee

print("🚀 Ingestion script started")


def load_postmortem(path: Path):
    post = frontmatter.load(path)
    return {
        "metadata": post.metadata,
        "text": post.content
    }


def main():
    BASE_DIR = Path(__file__).resolve().parent.parent
    POSTMORTEMS_DIR = BASE_DIR / "data" / "postmortems"

    files = list(POSTMORTEMS_DIR.glob("*.md"))
    print(f"📄 Found {len(files)} postmortem files")

    for file in files:
        print(f"➡️ Processing {file.name}")

        postmortem = load_postmortem(file)
        chunks = chunk_postmortem(
            postmortem["text"],
            postmortem["metadata"]
        )

        print(f"   Generated {len(chunks)} chunks")

        for chunk in chunks:
            vector = embed(chunk["text"])

            endee.insert(
                index="incidents",
                vector=vector,
                metadata=chunk["metadata"],
                document=chunk["text"]
            )

        print(f"✅ Ingested {file.name}")


if __name__ == "__main__":
    main()
