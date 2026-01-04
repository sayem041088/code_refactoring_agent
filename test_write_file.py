# test_write_file.py

from functions.write_file_content import write_file
if __name__ == "__main__":
    print("Test 1: overwrite existing file")
    print(write_file(
        "calculator",
        "lorem.txt",
        "wait, this isn't lorem ipsum"
    ))
    print()

    print("Test 2: create file in subdirectory")
    print(write_file(
        "calculator",
        "pkg/morelorem.txt",
        "lorem ipsum dolor sit amet"
    ))
    print()

    print("Test 3: attempt to escape working directory")
    print(write_file(
        "calculator",
        "/tmp/temp.txt",
        "this should not be allowed"
    ))
