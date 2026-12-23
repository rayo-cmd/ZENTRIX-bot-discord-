
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s | ZYTHER | %(levelname)s | %(message)s",
    handlers=[
        logging.FileHandler("zyther.log", encoding="utf-8"),
        logging.StreamHandler()
    ]
)

logger = logging.getLogger("ZYTHER")


def info(message):
    logger.info(message)


def warning(message):
    logger.warning(message)


def error(message):
    logger.error(message)
