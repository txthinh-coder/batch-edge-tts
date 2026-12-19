import asyncio
from pathlib import Path
import edge_tts

# --- CẤU HÌNH ---
INPUT_DIR = "input_txt"       # Thư mục chứa file .txt đầu vào
OUTPUT_DIR = "output_media"   # Thư mục xuất file .mp3 và .srt
VOICE = "vi-VN-HoaiMyNeural"  # Nữ: vi-VN-HoaiMyNeural | Nam: vi-VN-NamMinhNeural
RATE = "+0%"                  # Tốc độ đọc (VD: "+15%", "-10%")
VOLUME = "+0%"                # Âm lượng (VD: "+10%", "-5%")
MAX_CONCURRENT = 5            # Giới hạn số file chạy song song (tránh bị chặn IP)
MAX_RETRIES = 3               # Số lần thử lại nếu lỗi mạng

async def process_file(txt_path: Path, output_dir: Path, semaphore: asyncio.Semaphore):
    """Đọc 1 file txt và xuất ra mp3 + srt với cơ chế giới hạn luồng và tự thử lại"""
    async with semaphore:
        text = txt_path.read_text(encoding="utf-8").strip()
        if not text:
            print(f"⚠️ Bỏ qua file rỗng: {txt_path.name}")
            return

        base_name = txt_path.stem
        mp3_path = output_dir / f"{base_name}.mp3"
        srt_path = output_dir / f"{base_name}.srt"

        for attempt in range(1, MAX_RETRIES + 1):
            try:
                print(f"⏳ Đang xử lý: {txt_path.name} (Lần {attempt})...")
                communicate = edge_tts.Communicate(text, VOICE, rate=RATE, volume=VOLUME)
                submaker = edge_tts.SubMaker()

                with open(mp3_path, "wb") as audio_file:
                    async for chunk in communicate.stream():
                        if chunk["type"] == "audio":
                            audio_file.write(chunk["data"])
                        elif chunk["type"] == "WordBoundary":
                            submaker.feed(chunk)

                with open(srt_path, "w", encoding="utf-8") as srt_file:
                    srt_file.write(submaker.get_srt())

                print(f"✅ Hoàn thành: {base_name}.mp3 & {base_name}.srt")
                return
            except Exception as e:
                print(f"⚠️ Lỗi ở {txt_path.name} (Lần {attempt}): {e}")
                if attempt < MAX_RETRIES:
                    await asyncio.sleep(2 * attempt)  # Chờ vài giây trước khi thử lại
                else:
                    print(f"❌ Thất bại hoàn toàn: {txt_path.name}")

async def main():
    input_path = Path(INPUT_DIR)
    output_path = Path(OUTPUT_DIR)

    input_path.mkdir(exist_ok=True)
    output_path.mkdir(exist_ok=True)

    txt_files = list(input_path.glob("*.txt"))
    if not txt_files:
        print(f"❌ Không tìm thấy file .txt nào trong thư mục '{INPUT_DIR}'.")
        return

    print(f"Tìm thấy {len(txt_files)} file. Bắt đầu xử lý (tối đa {MAX_CONCURRENT} luồng)...\n")

    semaphore = asyncio.Semaphore(MAX_CONCURRENT)
    tasks = [process_file(file, output_path, semaphore) for file in txt_files]
    await asyncio.gather(*tasks)

    print("\n🎉 Đã xử lý xong toàn bộ!")

if __name__ == "__main__":
    asyncio.run(main())
