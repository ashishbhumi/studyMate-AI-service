import logging
from typing import List
from langchain_text_splitters import RecursiveCharacterTextSplitter

logger = logging.getLogger(__name__)


class TextSplitter:
    """Reusable text splitter for chunking text documents into smaller chunks."""

    def __init__(self, chunk_size: int = 500, chunk_overlap: int = 100):
        self.chunk_size = chunk_size
        self.chunk_overlap = chunk_overlap
        self._splitter = RecursiveCharacterTextSplitter(
            chunk_size=chunk_size,
            chunk_overlap=chunk_overlap,
            length_function=len,
            is_separator_regex=False,
        )

    def split(self, text: str) -> List[str]:
        """
        Split raw plain text into a list of text chunks.

        Args:
            text: Input plain text string

        Returns:
            List of chunk strings
        """
        if not text:
            return []

        chunks = self._splitter.split_text(text)
        logger.info(
            f"Split text into {len(chunks)} chunks "
            f"(chunk_size={self.chunk_size}, chunk_overlap={self.chunk_overlap})"
        )
        return chunks
