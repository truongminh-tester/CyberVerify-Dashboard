import pandas as pd
import glob
import os

# Đường dẫn đến thư mục chứa các file CSV gốc
path = 'data/raw/*.csv'
all_files = glob.glob(path)

li = []

# Các cột tương ứng trong bộ CIC-IDS-2017 (tên cột gốc có thể có khoảng trắng)
columns_to_keep = [' Flow Packets/s', ' SYN Flag Count', ' Flow Duration', ' Packet Length Mean', ' Label']

print("🚀 Đang bắt đầu đọc và gộp dữ liệu khổng lồ...")

for filename in all_files:
    # Đọc từng file, chỉ lấy các cột cần thiết để tiết kiệm RAM
    df = pd.read_csv(filename, usecols=columns_to_keep, low_memory=False)
    li.append(df)
    print(f"✅ Đã nạp xong: {filename}")

# Gộp tất cả thành 1 DataFrame duy nhất
full_df = pd.concat(li, axis=0, ignore_index=True)

# --- LÀM SẠCH DỮ LIỆU ---
# Xóa các giá trị vô hạn (Infinity) hoặc trống (NaN) thường gặp trong log mạng
full_df.replace([float('inf'), float('-inf')], pd.NA, inplace=True)
full_df.dropna(inplace=True)

# Lưu file đã làm sạch để dùng lâu dài
full_df.to_csv('data/train_massive.csv', index=False)
print(f"🎉 Hoàn tất! Đã tạo file train_massive.csv với {len(full_df)} dòng dữ liệu.")