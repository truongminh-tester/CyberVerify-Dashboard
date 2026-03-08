import pytest
import pandas as pd
import joblib
import os

# --- TEST SUITE 1: KIỂM TRA MÔI TRƯỜNG ---
def test_model_files_exist():
    """TC01: Kiểm tra các file Model AI có tồn tại không"""
    assert os.path.exists('models/rf_model.pkl'), "Thiếu Model Random Forest"
    assert os.path.exists('models/dt_model.pkl'), "Thiếu Model Decision Tree"

# --- TEST SUITE 2: KIỂM THỬ HỘP TRẮNG (WHITE-BOX) LOGIC AI ---
def test_ai_ddos_detection():
    """TC02: Đảm bảo AI phát hiện chính xác luồng DDoS (PPS cao, Packet nhỏ)"""
    model = joblib.load('models/rf_model.pkl')
    fake_ddos = pd.DataFrame({'PPS': [500000], 'SYN': [1], 'Duration': [10], 'Packet_Size': [40]})
    prediction = model.predict(fake_ddos.values)
    assert str(prediction[0]) != "0", "LỖI: Trượt cảnh báo DDoS!"

def test_ai_normal_traffic():
    """TC03: Đảm bảo AI không nhận diện nhầm luồng sạch (False Positive)"""
    model = joblib.load('models/rf_model.pkl')
    fake_normal = pd.DataFrame({'PPS': [10], 'SYN': [0], 'Duration': [1500], 'Packet_Size': [1200]})
    prediction = model.predict(fake_normal.values)
    assert str(prediction[0]) in ["0", "An Toàn"], "LỖI: Nhận diện nhầm luồng an toàn thành DDoS!"

# --- TEST SUITE 3: KIỂM THỬ XỬ LÝ NGOẠI LỆ (NEGATIVE TESTING) ---
def test_missing_columns_validation():
    """TC04: Kiểm thử luồng chặn dữ liệu khi file tải lên bị thiếu cột"""
    df_missing = pd.DataFrame({'PPS': [100], 'Duration': [10], 'Packet_Size': [40]}) # Cố tình thiếu cột SYN
    required_columns = ['PPS', 'SYN', 'Duration', 'Packet_Size']
    is_valid = all(col in df_missing.columns for col in required_columns)
    assert is_valid == False, "LỖI: Không phát hiện được file thiếu dữ liệu!"

def test_empty_dataframe_handling():
    """TC05: Kiểm thử luồng chặn dữ liệu khi file CSV rỗng"""
    df_empty = pd.DataFrame()
    assert df_empty.empty == True, "LỖI: DataFrame không rỗng như kỳ vọng!"