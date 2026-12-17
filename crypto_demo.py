import base64
import hashlib

# === Эксперимент А: Base64 ===
text = "Учебный проект"
encoded = base64.b64encode(text.encode("utf-8")).decode("utf-8")
decoded = base64.b64decode(encoded).decode("utf-8")
print("=== Эксперимент А: Base64 ===")
print("Исходная строка:", text)
print("Base64:", encoded)
print("Восстановлено:", decoded)

# === Эксперимент Б: SHA-256 ===
with open("example.txt", "w", encoding="utf-8") as f:
    f.write("Учебный текст для проверки целостности")

def sha256_of_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        h.update(f.read())
    return h.hexdigest()

hash1 = sha256_of_file("example.txt")
print("\n=== Эксперимент Б: SHA-256 ===")
print("Хеш до изменения:", hash1)

with open("example.txt", "r", encoding="utf-8") as f:
    content = f.read()
content = content.replace("Учебный", "Учебныи", 1)
with open("example.txt", "w", encoding="utf-8") as f:
    f.write(content)

hash2 = sha256_of_file("example.txt")
print("Хеш после изменения:", hash2)
print("Хеши совпадают:", hash1 == hash2)