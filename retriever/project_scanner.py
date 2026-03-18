import os

IGNORE_DIRS = {
    ".git",
    "__pycache__",
    "node_modules",
    "venv",
    ".idea",
    ".vscode"
}

IGNORE_FILES = {
    ".DS_Store"
}


def scan_project(root_path):
    """
    Scan the project and return list of file paths
    """

    file_list = []

    for root, dirs, files in os.walk(root_path):

        # remove ignored directories
        dirs[:] = [d for d in dirs if d not in IGNORE_DIRS]

        for file in files:

            if file in IGNORE_FILES:
                continue

            full_path = os.path.join(root, file)

            file_list.append(full_path)

    return file_list


def read_file(file_path):
    """
    Read file content
    """

    try:
        with open(file_path, "r", encoding="utf-8") as f:
            return f.read()

    except Exception:
        return None


def get_project_map(root_path):
    """
    Return dictionary with file paths and contents
    """

    project_map = {}

    files = scan_project(root_path)

    for file in files:

        content = read_file(file)

        if content:
            project_map[file] = content

    return project_map