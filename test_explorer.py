from tools.codebase_explorer import list_python_files

files = list_python_files("workspace")

print("Python files found:")

for file in files:
    print(file)