import os
import requests
import time

MP_DIR = "/Users/nikolaiiaroshenko/Desktop/Python/Stepik/moneymaker/.mp/"


def download_placeholder_images():
    if not os.path.exists(MP_DIR):
        os.makedirs(MP_DIR)
        print(f"✅ Создана папка: {MP_DIR}")

    # Используем LoremFlickr - он проще отдает картинки по ключевым словам
    base_url = "https://loremflickr.com/1080/1920/train,railway"

    for i in range(5):
        file_path = os.path.join(MP_DIR, f"{i}.png")
        try:
            print(f"📥 Загрузка картинки {i} (поезд)...")
            # Добавляем random параметр, чтобы картинки были разными
            response = requests.get(f"{base_url}?lock={i}", timeout=15)

            if response.status_code == 200:
                with open(file_path, "wb") as f:
                    f.write(response.content)
                print(f"✅ Сохранено: {file_path}")
            else:
                print(f"❌ Ошибка сервера: {response.status_code}")
        except Exception as e:
            print(f"⚠️ Ошибка сети: {e}")

        # Небольшая пауза, чтобы не забанили
        time.sleep(1)


if __name__ == "__main__":
    download_placeholder_images()
    print("\n🚀 Готово! Теперь в папке .mp должно быть 5 картинок.")
    print("Запускай основной скрипт (опция 1).")