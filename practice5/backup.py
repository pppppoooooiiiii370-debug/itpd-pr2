import os
import zipfile
from datetime import datetime

def create_backup(source_dir, output_dir="backups"):
    if not os.path.exists(source_dir):
        print(f"Ошибка: папка {source_dir} не найдена.")
        return

    if not os.path.exists(output_dir):
        os.makedirs(output_dir)

    date_str = datetime.now().strftime("%Y-%m-%d_%H-%M-%S")
    zip_name = os.path.join(output_dir, f"backup_{date_str}.zip")

    try:
        with zipfile.ZipFile(zip_name, 'w', zipfile.ZIP_DEFLATED) as zipf:
            for root, dirs, files in os.walk(source_dir):
                if '.git' in root or '__pycache__' in root:
                    continue
                for file in files:
                    file_path = os.path.join(root, file)
                    arcname = os.path.relpath(file_path, source_dir)
                    zipf.write(file_path, arcname)
        print(f"Архив успешно создан: {zip_name}")
    except Exception as e:
        print(f"Ошибка при создании архива: {e}")

if __name__ == "__main__":
    create_backup(".")