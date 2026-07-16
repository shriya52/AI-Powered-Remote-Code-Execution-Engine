from prompts import ERROR_EXPLAINER_PROMPT

prompt = ERROR_EXPLAINER_PROMPT.format(
    source_code="""
def divide(a,b):
    return a/b
""",
    language="Python",
    error_output="ZeroDivisionError"
)

print(prompt)