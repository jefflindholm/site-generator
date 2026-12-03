import os
import shutil

def copy(from_path: str, to_path: str) -> None:

    # delete all files in to_path use shutil.rmtree(to_path) and then os.makedirs(to_path)
    if os.path.exists(to_path):
        shutil.rmtree(to_path)
    os.makedirs(to_path)

    # copy all files from from_path to to_path using shutil.copy for each file
    for root, dirs, files in os.walk(from_path):
        for file in files:
            from_file = os.path.join(root, file)
            to_file = os.path.join(to_path, os.path.relpath(from_file, from_path))
            to_dir = os.path.dirname(to_file)
            if not os.path.exists(to_dir):
                os.makedirs(to_dir)
            shutil.copy(from_file, to_file) 
        for dir in dirs:
            from_dir = os.path.join(root, dir)
            to_dir = os.path.join(to_path, os.path.relpath(from_dir, from_path))
            if not os.path.exists(to_dir):
                os.makedirs(to_dir)
            copy(from_dir, to_dir)
    # recursively copy all files from from_path to to_path
