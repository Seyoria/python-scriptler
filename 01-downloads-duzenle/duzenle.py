from pathlib import Path
import shutil
klasor = Path.home() / "Downloads"
kategoriler = {
    "Resimler": [".jpg", ".jpeg", ".png", ".gif", ".webp", ".svg", ".jfif"],
    "Belgeler": [".pdf", ".docx", ".txt", ".xlsx"],
    "Videolar": [".mp4", ".mkv", ".mov"],
    "Muzik": [".mp3", ".wav"],
    "Arsivler": [".zip", ".rar", ".7z"],
    "Programlar": [".exe", ".msi"],
    "Kodlar": [".html", ".lua", ".luau"],
}
for dosya in klasor.iterdir():
    if dosya.is_file():
        for ad, uzantilar in kategoriler.items():
            if dosya.suffix.lower() in uzantilar:
                hedef = klasor / ad
                hedef.mkdir(exist_ok=True)
                shutil.move(str(dosya), str(hedef / dosya.name))
                break
