# python
from functions.write_file import write_file
from functions.get_file_content import get_file_content

print(write_file("calculator", "notes.txt", "hello world"))
print(get_file_content("calculator", "notes.txt"))

print(write_file("calculator", "/etc/hosts", "nope"))  # should Error:
