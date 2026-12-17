import logging
import random

logger = logging.getLogger(__name__)

logging.basicConfig(filename="example.log", 
                    encoding="utf-8", 
                    level=logging.DEBUG,
                    format="%(asctime)s %(levelname)s %(message)s",
                    datefmt="%Y-%m-%d %H:%M:%S")

log_messages = {
    logger.debug: "Processing request",
    logger.info: "Application started",
    logger.warning: "High memory usage",
    logger.error: "File not found",
    logger.critical: "System failure"
}

log_type, log_message = random.choice(list(log_messages.items()))

log_type(log_message)
