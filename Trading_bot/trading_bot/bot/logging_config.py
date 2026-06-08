import logging
import os

# keeping logs in a separate folder so they dont clutter root
LOG_DIR = "logs"

def setup_logger(name="trading_bot"):
    os.makedirs(LOG_DIR, exist_ok=True)
    log_path = os.path.join(LOG_DIR, "bot.log")

    logger = logging.getLogger(name)
    logger.setLevel(logging.DEBUG)

    # dont add handlers again if already set up
    if logger.handlers:
        return logger

    fmt = logging.Formatter(
        "%(asctime)s | %(levelname)-8s | %(message)s",
        datefmt="%Y-%m-%d %H:%M:%S"
    )

    # file handler - debug level so we get everything
    fh = logging.FileHandler(log_path)
    fh.setLevel(logging.DEBUG)
    fh.setFormatter(fmt)

    # console handler - only info and above, dont want spam
    ch = logging.StreamHandler()
    ch.setLevel(logging.INFO)
    ch.setFormatter(fmt)

    logger.addHandler(fh)
    logger.addHandler(ch)

    return logger
