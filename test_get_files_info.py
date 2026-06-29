from functions.get_file_content import get_file_content

text = "Lorem ipsum dolor sit amet, consectetur adipiscing elit. " * 400

with open("calculator/lorem.txt", "w") as f:
    f.write(text)

result = get_file_content("calculator", "lorem.txt")
print(f"lorem.txt length: {len(result)}")
print(f"lorem.txt truncated: {'truncated' in result}")

print(get_file_content("calculator", "main.py"))
print(get_file_content("calculator", "pkg/calculator.py"))
print(get_file_content("calculator", "/bin/cat"))
print(get_file_content("calculator", "pkg/does_not_exist.py"))

#print("Result for current directory:")
#result1 = get_files_info("calculator", ".")
#print(result1)
#print("")
#print("Result for 'pkg' directory:")
#result2 = get_files_info("calculator", "pkg")
#print(result2)
#print("")
#print("Result for '/bin' directory:")
#result3 = get_files_info("calculator", "/bin")
#print(result3)
#print("")
#print("Result for '../' directory:")
#result4 = get_files_info("calculator", "../")
#print(result4)


