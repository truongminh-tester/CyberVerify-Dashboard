import pandas as pd
import joblib
import os
from sklearn.ensemble import RandomForestClassifier
from sklearn.tree import DecisionTreeClassifier
from sklearn.neighbors import KNeighborsClassifier

os.makedirs('models', exist_ok=True)

print("📂 1. Đang đọc kho dữ liệu train_massive.csv...")
df = pd.read_csv('data/train_massive.csv')

# Chuẩn hóa nhãn
def clean_label(l):
    l = str(l).upper()
    if 'BENIGN' in l: return 'An Toàn'
    if 'DDOS' in l: return 'DDoS'
    return 'DoS'

df['Label_Clean'] = df[' Label'].apply(clean_label)

print("✂️ 2. Đang tạo file Demo nhỏ để test Dashboard...")
# Lấy ngẫu nhiên một ít dữ liệu mỗi loại gộp lại làm file test
demo_df = pd.concat([
    df[df['Label_Clean'] == 'An Toàn'].sample(n=500, random_state=42),
    df[df['Label_Clean'] == 'DoS'].sample(n=300, random_state=42),
    df[df['Label_Clean'] == 'DDoS'].sample(n=200, random_state=42)
])
demo_df.to_csv('data/demo_test.csv', index=False)
print("   ✅ Đã tạo file: data/demo_test.csv (Dùng file này để upload lên Web nhé!)")

print("⚖️ 3. Đang cân bằng dữ liệu để AI học...")
# Lấy mỗi loại 50,000 dòng để train cho nhanh mà vẫn cực kỳ chính xác
size = 50000
train_df = pd.concat([
    df[df['Label_Clean'] == 'An Toàn'].sample(n=min(size, len(df[df['Label_Clean'] == 'An Toàn']))),
    df[df['Label_Clean'] == 'DoS'].sample(n=min(size, len(df[df['Label_Clean'] == 'DoS']))),
    df[df['Label_Clean'] == 'DDoS'].sample(n=min(size, len(df[df['Label_Clean'] == 'DDoS'])))
])

X = train_df[[' Flow Packets/s', ' SYN Flag Count', ' Flow Duration', ' Packet Length Mean']]
y = train_df['Label_Clean']

print("🧠 4. Đang huấn luyện các mô hình AI...")
# Random Forest
print("   - Đang train Random Forest...")
rf = RandomForestClassifier(n_estimators=50, n_jobs=-1, random_state=42)
rf.fit(X, y)
joblib.dump(rf, 'models/rf_model.pkl')

# Decision Tree
print("   - Đang train Decision Tree...")
dt = DecisionTreeClassifier(random_state=42)
dt.fit(X, y)
joblib.dump(dt, 'models/dt_model.pkl')

# KNN
print("   - Đang train KNN...")
knn = KNeighborsClassifier(n_neighbors=5)
knn.fit(X, y)
joblib.dump(knn, 'models/knn_model.pkl')

print("🎉 TẤT CẢ ĐÃ HOÀN TẤT! AI ĐÃ SẴN SÀNG.")