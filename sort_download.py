# 🛬imports
import os
import shutil
from pathlib import Path

# 🌍 global variable
PATH_DOWNLOADS = Path.home()/'Downloads'  # path to downloads

# sorting categories

CATEGORIES = {
    '_Images': ['.jpg', '.jpeg', '.png', '.svg', '.webp'],
    '_Docs': ['.pdf', '.docx', '.txt', '.pptx'],
    '_Videos': ['.mp4'],
    '_Installers': ['.exe'],
    '_ZIPs': ['.zip'],
    '_Code': ['.py', '.js', '.html', '.css', '.md'],
    '_Data': ['.xlsx']
}


# 🌼functions
def get_file_cat(filename):

    all_files = os.listdir(PATH_DOWNLOADS)

    folders = [
        f for f in all_files
        if os.path.isdir(os.path.join(PATH_DOWNLOADS, f))
    ]

    print(f'📁 Folders Found: {len(folders)}')

    # ❌Ignore Sorting Folder
    if filename.startswith('_'):
        return None

    # 📁 folder
    filepath = os.path.join(PATH_DOWNLOADS, filename)
    if os.path.isdir(filename):
        return '_Folders'

    # 📄 file
    else:
        file_extension = '.' + file.split('.')[-1]
        for cat, list_keywords in CATEGORIES.items():
            if file_extension.lower() in list_keywords:
                return cat

        print(f'❓{filename} -Not Supported.File:({filename})')
        return '_Others'


# 📖 read files
def sort_downloads():
    for file in os.listdir(PATH_DOWNLOADS):
        dir_name = get_file_cat(file)

    if dir_name:
        dir_filepath = os.path.join(PATH_DOWNLOADS, dir_name)
        if not os.path.exists(dir_filepath):
            os.makedirs(dir_filepath)

        # Define Old/New path
        old_path = PATH_DOWNLOADS/file
        new_path = os.path.join(PATH_DOWNLOADS, dir_name, file)

        # Move Files
        try:
            shutil.move(old_path, new_path)
            print(f'➡️ {dir_name}/{file}')

        except Exception as e:
            print(f'❌ {dir_name}/{file}-{e}')


# main
if __name__ == '__main__':
    sort_downloads()
