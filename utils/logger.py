import logging


def get_logger(name: str) -> logging.Logger:
    """Module logger; pytest's log_file settings decide where it goes."""
    return logging.getLogger(name)
