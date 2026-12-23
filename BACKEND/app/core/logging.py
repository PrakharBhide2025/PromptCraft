import logging
import sys
from pythonjsonlogger import jsonlogger


def setup_logging():
    handler = logging StreamHandler(sys.stdout)
    formatter = jsonlogger.JsonFormatter(
        '%(asctime)s %(levelname)s %(name)s %(module)s %(funcName)s %(message)s'
    )
    handler setFormatter(formatter)

    root = logging getLogger()
    root setLevel(logging.INFO)
    root.handlers = []  # prevent duplicate logs in some environments
    root addHandler(handler)
