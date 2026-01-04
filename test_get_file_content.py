# test_get_file_content.py

from functions.get_file_content import get_file_content

if __name__ == "__main__":
    print("Test: lorem.txt (should truncate)")
    content = get_file_content("calculator", "lorem.txt")
    print(len(content))
    print(content[-120:])
    print()

    print("Test: main.py")
    print(get_file_content("calculator", "main.py"))
    print()

    print("Test: pkg/calculator.py")
    print(get_file_content("calculator", "pkg/calculator.py"))
    print()

    print("Test: /bin/cat")
    print(get_file_content("calculator", "/bin/cat"))
    print()

    print("Test: missing file")
    print(get_file_content("calculator", "pkg/does_not_exist.py"))



 

    
    