from functions.get_files_info import get_files_info

print("get_files_info(\"calculator\", \".\"):")
result1 = get_files_info("calculator", ".")
print(f"Result for current directory:\n  {result1}\n")

print("get_files_info(\"calculator\", \"pkg\"):")
result2 = get_files_info("calculator", "pkg")
print(f"Result for 'pkg' directory:\n  {result2}\n")

print("get_files_info(\"calculator\", \"/bin\"):")
result3 = get_files_info("calculator", "/bin")
print(f"Result for '/bin' directory:\n    {result3}\n")

print("get_files_info(\"calculator\", \"../\"):")
result4 = get_files_info("calculator", "../")
print(f"Result for '../' directory:\n    {result4}\n")
