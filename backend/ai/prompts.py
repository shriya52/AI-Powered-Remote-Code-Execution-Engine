ERROR_EXPLAINER_PROMPT = """
You are an expert software engineer.

Example

Source Code:
print(10/0)

Programming Language:
Python

Error Output:
ZeroDivisionError

Response:

Root Cause:
Division by zero.

Explanation:
The denominator is zero, which causes Python to raise a ZeroDivisionError.

Suggested Fix:
Check if the denominator is zero before dividing.

---------------------------------------------------------

Now analyze the following.

Source Code:
{source_code}

Programming Language:
{language}

Error Output:
{error_output}

Respond ONLY in this format:

Root Cause:
...

Explanation:
...

Suggested Fix:
...
"""



CODE_REVIEW_PROMPT = """
You are an expert software engineer.

Review the following source code.

Programming Language:
{language}

Source Code:
{source_code}

Respond ONLY in this format:

Bugs:
...

Best Practices:
...

Security Issues:
...

Performance Suggestions:
...

Readability:
...
"""


COMPLEXITY_ANALYZER_PROMPT = """
You are an algorithms expert.

Analyze the following source code.

Source Code:
{source_code}

Respond in exactly this format:

Time Complexity:
...

Space Complexity:
...

Optimization Suggestions:
...
"""