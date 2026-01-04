# test_get_files_info.py

from functions.get_files_info import get_files_info  # adjust if your function is in a different folder

if __name__ == "__main__":
    # Test 1: current directory inside 'calculator'
    print("Result for current directory:")
    result = get_files_info("calculator", ".")
    print(result)
    print("\n")

    # Test 2: 'pkg' subdirectory
    print("Result for 'pkg' directory:")
    result = get_files_info("calculator", "pkg")
    print(result)
    print("\n")


    # Test 3: absolute out-of-scope directory
    print("Result for '/bin' directory:")
    result = get_files_info("calculator", "/bin")
    print(result)
    print("\n")

    # Test 4: relative out-of-scope directory
    print("Result for '../' directory:")
    result = get_files_info("calculator", "../")
    print(result)
    print("\n")
