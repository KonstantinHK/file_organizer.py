
import os
import shutil

folder = "downloads"

types = {
    "images": [".png", ".jpg"],
    "documents": [".pdf", ".docx"],
    "scripts": [".py"]
}

for file in os.listdir(folder):
    path = os.path.join(folder, file)

    if os.path.isfile(path):
        for category, extensions in types.items():
            if any(file.endswith(ext) for ext in extensions):
                dest = os.path.join(folder, category)
                os.makedirs(dest, exist_ok=True)
                shutil.move(path, os.path.join(dest, file))
