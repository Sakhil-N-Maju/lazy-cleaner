import os
import shutil

# DIRECTORY TO CLEAN (Use '.' for current dir to be safe for testing)
TARGET_DIR = "." 

# FILE TYPES
EXTENSIONS = {
    "Images": [".jpg", ".png", ".jpeg", ".gif"],
    "Docs": [".pdf", ".txt", ".docx", ".xlsx"],
    "Installers": [".exe", ".dmg", ".pkg", ".zip", ".rar"]
}

def clean_folder():
    for filename in os.listdir(TARGET_DIR):
        if filename == "organize.py": continue # Don't move the script itself
        
        # Get extension
        _, ext = os.path.splitext(filename)
        ext = ext.lower()
        
        for folder, exts in EXTENSIONS.items():
            if ext in exts:
                # Create folder if needed
                folder_path = os.path.join(TARGET_DIR, folder)
                os.makedirs(folder_path, exist_ok=True)
                
                # Move file
                src = os.path.join(TARGET_DIR, filename)
                dst = os.path.join(folder_path, filename)
                
                # Handle duplicates
                counter = 1
                while os.path.exists(dst):
                    name, _ = os.path.splitext(filename)
                    dst = os.path.join(folder_path, f"{name}_{counter}{ext}")
                    counter += 1
                
                shutil.move(src, dst)
                print(f"Moved {filename} to {folder}")

if __name__ == "__main__":
    clean_folder()