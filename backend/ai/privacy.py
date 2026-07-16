import re


def sanitize_code(code: str):

    # Remove API keys
    code = re.sub(
        r"sk-[A-Za-z0-9]+",
        "[REDACTED_API_KEY]",
        code
    )

    # Remove emails
    code = re.sub(
        r"[A-Za-z0-9._%+-]+@[A-Za-z0-9.-]+\.[A-Za-z]{2,}",
        "[REDACTED_EMAIL]",
        code
    )

    # Remove localhost IPs
    code = re.sub(
        r"127\.0\.0\.1",
        "[LOCALHOST]",
        code
    )

    # Remove comments
    code = re.sub(
        r"#.*",
        "",
        code
    )

    return code