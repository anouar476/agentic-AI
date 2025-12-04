from functions.get_file_content import get_file_content

print("get_file_content(\"calculator\", \"lorem.txt\"):")
result1 = get_file_content("calculator", "lorem.txt")
print(f"Length: {len(result1)} characters")
if len(result1) >= 10000:
    print("File was truncated as expected")
    print(f"Last 100 characters: {result1[-100:]}")
else:
    print("File was not truncated")
print()

print("get_file_content(\"calculator\", \"main.py\"):")
result2 = get_file_content("calculator", "main.py")
print(result2)
print()

print("get_file_content(\"calculator\", \"pkg/calculator.py\"):")
result3 = get_file_content("calculator", "pkg/calculator.py")
print(result3)
print()

print("get_file_content(\"calculator\", \"/bin/cat\"):")
result4 = get_file_content("calculator", "/bin/cat")
print(f"Result: {result4}")
print()

print("get_file_content(\"calculator\", \"pkg/does_not_exist.py\"):")
result5 = get_file_content("calculator", "pkg/does_not_exist.py")
print(f"Result: {result5}")
