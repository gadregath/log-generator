import logging
import random
import sys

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

try:
    log_number = int(input("How many logs do you want to generate? "))
except ValueError:
    print("The logs number must be an integer")
    sys.exit(1)

if log_number <= 0:
    print("The logs number must be bigger than 0")
    sys.exit(1)
    
log_entries = list(log_messages.items())
for _ in range(log_number):
    log_type, log_message = random.choice(log_entries)
    log_type(log_message)