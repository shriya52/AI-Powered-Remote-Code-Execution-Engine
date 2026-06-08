import subprocess
import tempfile
import os


def execute_python(code):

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