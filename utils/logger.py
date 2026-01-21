import logging

def get_logger():
    logger = logging.getLogger("QA_Automation")
    logger.setLevel(logging.INFO)

    if not logger.handlers:
        handler = logging.FileHandler("execution.log")
        formatter = logging.Formatter(
            "%(asctime)s - %(levelname)s - %(message)s"
        )
        handler.setFormatter(formatter)
        logger.addHandler(handler)

    return logger
