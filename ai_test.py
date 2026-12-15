from pathlib import Path

# Укажите путь к вашей папке (используйте r перед строкой, чтобы экранировать слеши в Windows)
folder_path = Path(r"C:\путь\к\папке")
prefix = "new_"

for file in folder_path.iterdir():
    # Проверяем, что это именно файл, а не вложенная папка
    if file.is_file():
        new_name = f"{prefix}{file.name}"
        file.rename(file.with_name(new_name))

print("Переименование завершено!")
