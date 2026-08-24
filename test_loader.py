import sys
from pathlib import Path

# Add src to Python path
sys.path.insert(0, str(Path(__file__).parent / "src"))

from rag.loaders.text_loader import TextLoader


def main():
    file_path = "data/os_notes.txt"
    print(f"Loading document from: {file_path}")
    print("=" * 50)

    try:
        text = TextLoader.load(file_path)
        print(text)
        print("=" * 50)
        print(f"SUCCESS: Successfully loaded {len(text)} characters from {file_path}")
    except Exception as e:
        print(f"ERROR: Failed to load file: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
