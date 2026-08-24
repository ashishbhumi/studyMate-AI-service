import logging
from pathlib import Path
from typing import Union

logger = logging.getLogger(__name__)


class TextLoader:
    """Reusable loader for reading UTF-8 text content from local files."""

    def __init__(self, file_path: Union[str, Path]):
        self.file_path = Path(file_path)

    @classmethod
    def load(cls, file_path: Union[str, Path]) -> str:
        """
        Load UTF-8 text content from the specified file path.

        Args:
            file_path: Path to the text file (str or Path)

        Returns:
            The loaded text content as a string

        Raises:
            FileNotFoundError: If the file does not exist
            ValueError: If the path is not a file
        """
        path = Path(file_path)
        if not path.exists():
            logger.error(f"Text file not found: {path}")
            raise FileNotFoundError(f"File not found: {path}")

        if not path.is_file():
            logger.error(f"Path is not a valid file: {path}")
            raise ValueError(f"Path is not a file: {path}")

        logger.info(f"Successfully loaded file from: {path}")
        return path.read_text(encoding="utf-8")
