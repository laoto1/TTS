import os
from pathlib import Path

def generate_list(base_folder="voices", output_file="voices_list.txt"):
    """
    Quét tất cả các file .onnx trong tất cả các thư mục con của thư mục chỉ định.
    Ghi đường dẫn tương đối (ví dụ: vi/ten_file.onnx) vào file text.
    Bỏ qua các file .json hoặc các định dạng không liên quan.
    """
    base = Path(base_folder)
    if not base.exists():
        print(f"⚠️ Không tìm thấy thư mục '{base_folder}' ở thư mục gốc!")
        return
    
    # Tìm toàn bộ file có đuôi .onnx trong thư mục hiện tại và thư mục con
    onnx_files = []
    for f in base.rglob("*.onnx"):
        if f.is_file():
            # Lấy đường dẫn tương đối (vd: vi/ten-file.onnx)
            rel_path = f.relative_to(base).as_posix()
            onnx_files.append(rel_path)
    
    # Sắp xếp theo bảng chữ cái cho đẹp
    onnx_files.sort()
    
    if not onnx_files:
        print(f"⚠️ Không tìm thấy file .onnx nào trong '{base_folder}'!")
        return

    # Ghi danh sách ra file ngay trong thư mục "voices/"
    output_path = base / output_file
    with open(output_path, "w", encoding="utf-8") as f:
        f.write("\n".join(onnx_files))
        
    print(f"✅ Đã tạo thành công '{output_path}'!")
    print(f"🎙 Tổng cộng: {len(onnx_files)} giọng đọc đa ngôn ngữ.")
    print("-" * 40)
    for name in onnx_files:
        print(f" - {name}")

if __name__ == "__main__":
    # Chạy script tự động quét thư mục "voices"
    print("🚀 Đang quét cấu trúc thư mục voices...")
    generate_list()
    input("\nBấm Enter để thoát...")
