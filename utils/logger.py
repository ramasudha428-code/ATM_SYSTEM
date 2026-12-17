# ==========================================
# Logger
# ==========================================

import os
from datetime import datetime

LOG_FOLDER = "logs"
LOG_FILE = os.path.join(LOG_FOLDER, "atm.log")


def write_log(message):
    """
    Save activity into atm.log.
    """

    if not os.path.exists(LOG_FOLDER):
        os.makedirs(LOG_FOLDER)

    with open(LOG_FILE, "a") as file:
        file.write(
            f"{datetime.now().strftime('%d-%m-%Y %H:%M:%S')} - {message}\n"
        )
