import asyncio
import json
import os
import re

try:
    import edge_tts
except ImportError:
    print("edge-tts yukleniyor, lutfen bekleyin...")
    os.system("pip install edge-tts")
    import edge_tts

# Ses secenegi:
# "ar-SA-HamedNeural" -> Net, tok Erkek Arapca ogretmen sesi
# "ar-SA-ZariyahNeural" -> Net Kadin Arapca ogretmen sesi
VOICE = "ar-SA-HamedNeural"
RATE = "-10%"  # Ogrencilerin net duymasi icin %10 daha tane tane okuma

def clean_arabic_for_tts(text):
    # "مَرْحَبًا بِكَ / كِ" gibi cift formlarda ana formu al
    cleaned = text.split("/")[0].strip()
    cleaned = cleaned.replace("؟", "").strip()
    return cleaned

async def generate_one(sem, item, out_dir):
    file_path = os.path.join(out_dir, f"{item['id']}.mp3")
    if os.path.exists(file_path) and os.path.getsize(file_path) > 500:
        return
    text = clean_arabic_for_tts(item["ar"])
    async with sem:
        for attempt in range(3):
            try:
                communicate = edge_tts.Communicate(text, VOICE, rate=RATE)
                await communicate.save(file_path)
                print(f"[OK] {item['id']}.mp3 -> {text} ({item['tr']})")
                return
            except Exception as e:
                if attempt == 2:
                    print(f"[HATA] {item['id']}.mp3: {e}")
                await asyncio.sleep(1)

async def main():
    out_dir = "sesler"
    os.makedirs(out_dir, exist_ok=True)

    with open("sozluk.js", "r", encoding="utf-8") as f:
        content = f.read()

    items = []
    for line in content.splitlines():
        s = line.strip()
        if s.startswith("{") and '"ar"' in s:
            if s.endswith(","):
                s = s[:-1]
            items.append(json.loads(s))

    print(f"Toplam {len(items)} kelime icin studyo kalitesinde Arapca MP3 uretiliyor...")
    sem = asyncio.Semaphore(5)
    tasks = [generate_one(sem, item, out_dir) for item in items]
    await asyncio.gather(*tasks)

    total_bytes = sum(os.path.getsize(os.path.join(out_dir, f)) for f in os.listdir(out_dir) if f.endswith(".mp3"))
    print(f"\nTAMAMLANDI! {len(items)} MP3 dosyasi 'sesler' klasorune kaydedildi.")
    print(f"Toplam boyut: {total_bytes / (1024*1024):.2f} MB (Cok hafif!)")

if __name__ == "__main__":
    asyncio.run(main())
