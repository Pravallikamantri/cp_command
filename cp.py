import os
import shutil
src = input("Enter source file path: ")
dest = input("Enter destination file path: ")
if os.path.isfile(src):
    shutil.copy(src, dest)
    print("File copied successfully.")
else:
    print("Source file not found.")