# Tự Động Hóa Viết Kịch Bản & Tạo Phụ Đề Bằng AI Miễn Phí (`batch-edge-tts`)

Công cụ Python chuyển đổi hàng loạt file kịch bản `.txt` thành âm thanh `.mp3` và phụ đề `.srt` hoàn toàn miễn phí bằng thư viện [`edge-tts`](https://github.com/rany2/edge-tts).

## Tính năng
- Xử lý hàng loạt file `.txt` trong thư mục `input_txt/`.
- Tự động xuất file âm thanh `.mp3` và phụ đề `.srt` tương ứng vào thư mục `output_media/`.
- Hỗ trợ chạy song song có giới hạn (`MAX_CONCURRENT`) để tăng tốc mà tránh bị chặn IP.
- Tự động thử lại khi gặp lỗi mạng (`MAX_RETRIES`).
- Bỏ qua các file `.txt` rỗng.

## Cài đặt

```bash
pip install -r requirements.txt
```

## Cách sử dụng

1. Tạo thư mục `input_txt` (hoặc chạy script lần đầu để tự tạo) và bỏ các file `.txt` cần đọc vào đó.
2. Chạy script:

```bash
python main.py
```

3. Lấy kết quả `.mp3` và `.srt` trong thư mục `output_media/`.

## Cấu hình

Chỉnh sửa trực tiếp các hằng số ở đầu file `main.py`:

| Biến | Mặc định | Mô tả |
| :--- | :--- | :--- |
| `INPUT_DIR` | `"input_txt"` | Thư mục chứa file `.txt` đầu vào |
| `OUTPUT_DIR` | `"output_media"` | Thư mục xuất file `.mp3` và `.srt` |
| `VOICE` | `"vi-VN-HoaiMyNeural"` | Giọng đọc (`vi-VN-HoaiMyNeural` - Nữ, `vi-VN-NamMinhNeural` - Nam) |
| `RATE` | `"+0%"` | Tốc độ đọc (VD: `"+15%"`, `"-10%"`) |
| `VOLUME` | `"+0%"` | Âm lượng (VD: `"+10%"`, `"-5%"`) |
| `MAX_CONCURRENT` | `5` | Số file xử lý song song tối đa |
| `MAX_RETRIES` | `3` | Số lần thử lại nếu lỗi mạng |
