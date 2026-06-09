import os
import tempfile
import time


MAX_FILE_AGE = 3600


def cleanup_temp_files():

    temp_dir = tempfile.gettempdir()

    now = time.time()

    removed = 0

    for filename in os.listdir(temp_dir):

        if not (
            filename.startswith("executor_")
            and
            (
                filename.endswith(".py")
                or filename.endswith(".js")
            )
        ):
            continue

        path = os.path.join(temp_dir, filename)

        try:

            age = now - os.path.getmtime(path)

            if age > MAX_FILE_AGE:

                os.remove(path)

                removed += 1

        except Exception:

            pass

    return removed