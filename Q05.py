# Q5. Demonstrate valid and invalid Python identifiers
# Valid identifiers follow Python naming rules.
valid_names = ["student_name", "roll_no", "_total", "marks2"]

# These are invalid examples: they start with a digit, contain a space,
# contain a hyphen, or use a Python keyword.
invalid_names = ["2marks", "student name", "total-marks", "class"]

print("Valid identifiers:")
for name in valid_names:
    print(name, "->", name.isidentifier())

print("\nInvalid identifiers:")
for name in invalid_names:
    print(name, "->", name.isidentifier())
