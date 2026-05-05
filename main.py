import sys
import os
from file import create_directory, list_tab_files, unzip_packages, copy_unpackaged
from tableau import process_workbooks

def main():
    if len(sys.argv) < 2:
        print("Usage: python main.py <packaged_directory_path>")
        sys.exit(1)

    packaged_dir = sys.argv[1]

    if not os.path.exists(packaged_dir):
        print(f"Error: Directory '{packaged_dir}' does not exist.")
        sys.exit(1)

    if not os.path.isdir(packaged_dir):
        print(f"Error: '{packaged_dir}' is not a directory.")
        sys.exit(1)

    # Create directories
    assert create_directory("Unpackaged"), "Create directory failed"
    assert create_directory("Fields"), "Create directory failed"

    # Get lists of Tableau files
    files = list_tab_files(packaged_dir)
    assert files, "No files returned"
    print(files)
    # Unzip packaged Workbooks
    assert unzip_packages(files["twbx"], "Unpackaged"), "Unzipping failed"

    # Copy unpackaged Worbooks
    assert copy_unpackaged(files["twb"], "Unpackaged"), "Copying failed"

    # Get new list of Unpackaged Workbooks
    files = list_tab_files("Unpackaged")
    assert files, "No files returned"

    # Main Loop
    for wb in files["twb"]:
        print(wb)
        process_workbooks(wb)

if __name__ == "__main__":
    main()
