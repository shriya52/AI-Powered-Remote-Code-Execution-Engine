import threading
import time

from backend.cleanup import cleanup_temp_files


def periodic_cleanup():

    while True:

        removed = cleanup_temp_files()

        print(
            f"[Cleanup] Removed {removed} files"
        )

        time.sleep(300)