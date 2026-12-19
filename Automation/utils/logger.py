import logging


def get_logger(name: str) -> logging.Logger:
    """Use in any file: log = get_logger(__name__). Output format is set in pytest.ini."""
    return logging.getLogger(name)
