import sys
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from rag.loaders.text_loader import TextLoader
from rag.chunking.text_splitter import TextSplitter


def main():
    file_path = "data/os_notes.txt"

    # Step 1: Load file using TextLoader
    text = TextLoader.load(file_path)

    # Step 2: Pass text into TextSplitter
    splitter = TextSplitter(chunk_size=500, chunk_overlap=100)
    chunks = splitter.split(text)

    # Step 3 & 4: Print results in specified format
    print("=" * 50)
    print(f"Total Chunks : {len(chunks)}")
    print("=" * 50)
    print()

    for idx, chunk in enumerate(chunks, 1):
        print(f"Chunk {idx}")
        print("-" * 30)
        print(chunk)
        print()


if __name__ == "__main__":
    main()
