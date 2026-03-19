import shutil, os

os.makedirs("Dest", exist_ok=True)
shutil.copy("../file_handling/sample.txt", "Dest/sample.txt")
print("Copied to Dest folder")
