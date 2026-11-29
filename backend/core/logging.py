import logging


def setup_logging(level: str = "INFO") -> None:
    """Configure root logging once for the backend."""
    logging.basicConfig(
        level=level.upper(),
        format="%(asctime)s %(levelname)-8s %(name)s: %(message)s",
    )
