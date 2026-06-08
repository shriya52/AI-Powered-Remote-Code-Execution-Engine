import subprocess
import tempfile
import os


MAX_STDIN_SIZE = 1024 * 1024


def execute_python(code, stdin_data=""):

    if len(stdin_data.encode("utf-8")) > MAX_STDIN_SIZE:

        return {
            "stdout": "",
            "stderr": "Input exceeds 1 MB limit",
            "returncode": -1
        }

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".py",
        mode="w"
    ) as temp:

        temp.write(code)

        filename = temp.name

    try:

        result = subprocess.run(
            ["python", filename],
            input=stdin_data,
            capture_output=True,
            text=True,
            timeout=5
        )

        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }

    except subprocess.TimeoutExpired:

        return {
            "stdout": "",
            "stderr": "Execution Timed Out",
            "returncode": -1
        }

    finally:

        os.remove(filename)

def execute_javascript(code, stdin_data=""):

    if len(stdin_data.encode("utf-8")) > MAX_STDIN_SIZE:

        return {
            "stdout": "",
            "stderr": "Input exceeds 1 MB limit",
            "returncode": -1
        }

    with tempfile.NamedTemporaryFile(
        delete=False,
        suffix=".js",
        mode="w"
    ) as temp:

        temp.write(code)

        filename = temp.name

    try:

        result = subprocess.run(
            ["node", filename],
            input=stdin_data,
            capture_output=True,
            text=True,
            timeout=5
        )

        return {
            "stdout": result.stdout,
            "stderr": result.stderr,
            "returncode": result.returncode
        }

    except subprocess.TimeoutExpired:

        return {
            "stdout": "",
            "stderr": "Execution Timed Out",
            "returncode": -1
        }

    finally:

        os.remove(filename)