
# PYTHON FILE HANDLING

from pathlib import Path

file_path = Path("notes.txt")


# 1. Write to File
with open(file_path, "w", encoding="utf-8") as file:
    file.write("Python File Handling\n")


# 2. Append to File
with open(file_path, "a", encoding="utf-8") as file:
    file.write("Learning Python.\n")
    file.write("Practicing File Operations.\n")


# 3. Read File
with open(file_path, "r", encoding="utf-8") as file:
    print("File Content:")
    print(file.read())


# 4. Read Line by Line
with open(file_path, "r", encoding="utf-8") as file:
    print("Individual Lines:")

    for line in file:
        print(line.strip())


# 5. Check File Exists
if file_path.exists():
    print("File exists.")

    # 6. File Information
    print("File Name:", file_path.name)
    print("File Size:", file_path.stat().st_size, "bytes")


# 7. Delete File (Uncomment to execute)
# file_path.unlink()
