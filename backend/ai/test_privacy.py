from privacy import sanitize_code

code = """
# Secret comment

api_key = "sk-123456789"

email = "alice@test.com"

print("Hello")
"""

print(sanitize_code(code))