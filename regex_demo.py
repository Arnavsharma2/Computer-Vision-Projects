import re

text = "Hello, world. This, is a test."

print("Original text:", text)
print()

# Split with capturing group - includes separators AND empty strings
result1 = re.split(r'([,.]|\s)', text)
print("With capturing group r'([,.]|\\s)':")
print(result1)
print()

# Split without capturing group - doesn't include separators
result2 = re.split(r'[,.]|\s', text)
print("Without capturing group r'[,.]|\\s':")
print(result2)
print()

# Filter out empty strings
result3 = [x for x in result1 if x]
print("Filtered (removing empty strings):")
print(result3)
print()

# Alternative: match consecutive delimiters together
result4 = re.split(r'([,.\s]+)', text)
print("Matching consecutive delimiters r'([,.\\s]+)':")
print(result4)
print()

# Visualize the splits
print("Detailed breakdown of 'Hello, world':")
parts = re.split(r'([,.]|\s)', "Hello, world")
for i, part in enumerate(parts):
    print(f"  [{i}] = {repr(part)}")
    if part == '':
        print("      ^ This empty string appears between the comma and space")

