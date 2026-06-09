import subprocess
import tempfile
import os


MAX_STDIN_SIZE = 1024 * 1024

MAX_STDOUT_SIZE = 10000
MAX_STDERR_SIZE = 10000
MAX_TOTAL_LOG_SIZE = 20000


def truncate_output(output, limit):

    if len(output) > limit:

        return (
            output[:limit],
            True
        )

    return output, False


def execute_python(code, stdin_data=""):

    if len(stdin_data.encode("utf-8")) > MAX_STDIN_SIZE:

        return {
            "stdout": "",
            "stderr": "Input exceeds 1 MB limit",
            "returncode": -1
        }

    with tempfile.NamedTemporaryFile(
        delete=False,
        prefix="executor_",
        suffix=".js",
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

        stdout, stdout_truncated = truncate_output(
            result.stdout,
            MAX_STDOUT_SIZE
        )

        stderr, stderr_truncated = truncate_output(
            result.stderr,
            MAX_STDERR_SIZE
        )

        if len(stdout) + len(stderr) > MAX_TOTAL_LOG_SIZE:

            remaining = MAX_TOTAL_LOG_SIZE - len(stdout)

            stderr = stderr[:remaining]

            stderr_truncated = True

        return {
            "stdout": stdout,
            "stderr": stderr,
            "returncode": result.returncode,
            "stdout_truncated": stdout_truncated,
            "stderr_truncated": stderr_truncated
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
        prefix="executor_",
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

        stdout, stdout_truncated = truncate_output(
            result.stdout,
            MAX_STDOUT_SIZE
        )

        stderr, stderr_truncated = truncate_output(
            result.stderr,
            MAX_STDERR_SIZE
        )

        if len(stdout) + len(stderr) > MAX_TOTAL_LOG_SIZE:

            remaining = MAX_TOTAL_LOG_SIZE - len(stdout)

            stderr = stderr[:remaining]

            stderr_truncated = True

        return {
            "stdout": stdout,
            "stderr": stderr,
            "returncode": result.returncode,
            "stdout_truncated": stdout_truncated,
            "stderr_truncated": stderr_truncated
        }

    except subprocess.TimeoutExpired:

        return {
            "stdout": "",
            "stderr": "Execution Timed Out",
            "returncode": -1
        }

    finally:

        os.remove(filename)