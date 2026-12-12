import logging

logger = logging.getLogger()
if logger.handlers:
    # Running in Lambda
    logger.setLevel(logging.INFO)
else:
    # Running as plain Python
    logging.basicConfig(level=logging.INFO)
