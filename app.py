import streamlit as st
import pandas as pd
import joblib
import plotly.express as px
import time

# ==========================================
# 1. CẤU HÌNH TRANG & GIAO DIỆN (UI/UX)
# ==========================================
st.set_page_config(
    page_title="SOC Dashboard | Cyber Forensics",
    page_icon="🛡️",
    layout="wide",
    initial_sidebar_state="expanded"
)

# NHÚNG CSS TÙY CHỈNH ĐỂ GIAO DIỆN "NGẦU" HƠN
st.markdown("""
    <style>
    /* Ẩn menu mặc định của Streamlit cho chuyên nghiệp */
    #MainMenu {visibility: hidden;}
    footer {visibility: hidden;}
    header {visibility: hidden;}
    
    /* Thiết kế nút bấm phân tích màu đỏ nhấp nháy */
    div.stButton > button:first-child {
        background-color: #ff3b3b;
        color: white;
        width: 100%;
        font-size: 16px;
        font-weight: 800;
        border-radius: 8px;
        border: 2px solid #ff3b3b;
        padding: 12px;
        transition: all 0.3s ease;
        box-shadow: 0 4px 15px rgba(255, 59, 59, 0.4);
    }
    div.stButton > button:first-child:hover {
        background-color: transparent;
        color: #ff3b3b;
        border: 2px solid #ff3b3b;
        box-shadow: 0 0 20px rgba(255, 59, 59, 0.8);
    }
    
    /* Thẻ Metrics Card */
    div[data-testid="metric-container"] {
        background-color: #1e1e2e;
        border: 1px solid #333344;
        padding: 15px;
        border-radius: 10px;
        box-shadow: 0 4px 6px rgba(0,0,0,0.3);
    }
    
    /* Tùy chỉnh màu chữ Sidebar */
    [data-testid="stSidebar"] {
        background-color: #0f111a;
        border-right: 1px solid #2a2d3d;
    }
    </style>
""", unsafe_allow_html=True)

# ==========================================
# 2. THANH ĐIỀU KHIỂN BÊN TRÁI (SIDEBAR)
# ==========================================
st.sidebar.markdown("<h2 style='text-align: center; color: #00ff9d;'>🟢 HỆ THỐNG ONLINE</h2>", unsafe_allow_html=True)
st.sidebar.markdown("---")

st.sidebar.markdown("### ⚙️ Cấu hình Lõi AI")
model_choice = st.sidebar.selectbox(
    "Lựa chọn Model Phân tích:",
    ("Random Forest (Khuyên dùng)", "Decision Tree (Nhanh)", "K-Nearest Neighbors")
)

model_dict = {
    "Random Forest (Khuyên dùng)": "models/rf_model.pkl",
    "Decision Tree (Nhanh)": "models/dt_model.pkl",
    "K-Nearest Neighbors": "models/knn_model.pkl"
}

st.sidebar.markdown("### 📂 Nạp Dữ Liệu Cảm Biến")
uploaded_files = st.sidebar.file_uploader(
    "Kéo thả các file log (.csv) vào đây", 
    type="csv", 
    accept_multiple_files=True
)

st.sidebar.markdown("<br>", unsafe_allow_html=True)
analyze_button = st.sidebar.button("🚀 KÍCH HOẠT QUÉT BẢO MẬT")

st.sidebar.markdown("---")
st.sidebar.caption("© 2026 - Đồ án phát triển bởi: Trường Minh")

# ==========================================
# 3. GIAO DIỆN CHÍNH (MAIN CONTENT)
# ==========================================
st.title("🛡️ TRUNG TÂM ĐIỀU HÀNH AN TOÀN THÔNG TIN (SOC)")
st.markdown("Giám sát lưu lượng mạng thời gian thực & Phân tích tấn công DoS/DDoS bằng AI.")

# Khởi tạo các biến giữ chỗ cho giao diện
metric_col1, metric_col2, metric_col3, metric_col4 = st.columns(4)
with metric_col1:
    metric_total = st.empty()
with metric_col2:
    metric_safe = st.empty()
with metric_col3:
    metric_danger = st.empty()
with metric_col4:
    metric_status = st.empty()

# Đặt giá trị mặc định khi chưa chạy
metric_total.metric("Tổng Số Gói Tin", "0")
metric_safe.metric("Lưu Lượng Sạch", "0")
metric_danger.metric("Cảnh Báo Tấn Công", "0")
metric_status.metric("Trạng Thái Hệ Thống", "SẴN SÀNG", delta_color="off")

st.markdown("---")

# ==========================================
# 4. LUỒNG XỬ LÝ DỮ LIỆU & AI
# ==========================================
if analyze_button:
    if not uploaded_files:
        st.warning("⚠️ Đội trưởng ơi! Chưa nạp file log mạng thì AI quét bằng niềm tin à? Kéo thả file vào cột bên trái nhé!")
    else:
        # Hiệu ứng quét dữ liệu
        progress_bar = st.progress(0)
        status_text = st.empty()
        
        for i in range(100):
            time.sleep(0.01)
            progress_bar.progress(i + 1)
            status_text.markdown(f"**Đang nạp Model {model_choice} và phân tích {len(uploaded_files)} file logs... {i+1}%**")
        
        status_text.empty()
        progress_bar.empty()
        
        # Bắt đầu xử lý
        all_data = []
        try:
            model = joblib.load(model_dict[model_choice])
        except FileNotFoundError:
            st.error("🚨 Không tìm thấy file Model AI! Chạy lệnh `python train_model.py` trước nhé.")
            st.stop()
            
        for file in uploaded_files:
            # --- 1. KIỂM THỬ RÀNG BUỘC ĐẦU VÀO (NEGATIVE TESTING) ---
            if file.size == 0:
                st.error(f"❌ LỖI BẢO MẬT: File '{file.name}' trống rỗng (0 bytes). Đã chặn luồng xử lý!")
                continue 
            
            if file.size > 200 * 1024 * 1024:
                st.warning(f"⚠️ CẢNH BÁO: File '{file.name}' vượt quá 200MB. Vui lòng chia nhỏ file.")
                continue

            file.seek(0)
            try:
                df = pd.read_csv(file)
            except Exception as e:
                st.error(f"❌ LỖI ĐỊNH DẠNG: File '{file.name}' không phải là file CSV hợp lệ. Chi tiết: {e}")
                continue
            
            # Đồng bộ tên cột
            df = df.rename(columns={
                ' Flow Packets/s': 'PPS',
                ' SYN Flag Count': 'SYN',
                ' Flow Duration': 'Duration',
                ' Packet Length Mean': 'Packet_Size'
            })
            
            # Kiểm tra tính toàn vẹn dữ liệu
            required_columns = ['PPS', 'SYN', 'Duration', 'Packet_Size']
            if not all(col in df.columns for col in required_columns):
                st.error(f"❌ DỮ LIỆU HỎNG: File '{file.name}' thiếu các trường đặc trưng ({required_columns}).")
                continue
                
            # --- 2. LUỒNG XỬ LÝ AI ---
            features = df[['PPS', 'SYN', 'Duration', 'Packet_Size']].fillna(0)
            predictions = model.predict(features.values)
            
            df['Nguồn Log'] = file.name
            df['Loại Tấn Công'] = predictions
            df['Trạng thái'] = df['Loại Tấn Công'].apply(lambda x: "An Toàn" if str(x) in ["An Toàn", "0"] else "Nguy Hiểm")
            
            all_data.append(df)
            
        final_df = pd.concat(all_data, ignore_index=True)
        
        # Cập nhật số liệu lên các Thẻ Metrics
        total_flows = len(final_df)
        danger_flows = len(final_df[final_df['Trạng thái'] == 'Nguy Hiểm'])
        safe_flows = total_flows - danger_flows
        
        metric_total.metric("Tổng Số Gói Tin", f"{total_flows:,}")
        metric_safe.metric("Lưu Lượng Sạch", f"{safe_flows:,}")
        metric_danger.metric("Cảnh Báo Tấn Công", f"{danger_flows:,}", delta="- RỦI RO CAO" if danger_flows > 0 else "An Toàn", delta_color="inverse")
        metric_status.metric("Trạng Thái Hệ Thống", "ĐANG BỊ TẤN CÔNG 🚨" if danger_flows > 0 else "BẢO MẬT 🟢", delta_color="off")

        # ==========================================
        # 5. TRỰC QUAN HÓA (VISUALIZATION)
        # ==========================================
        tab1, tab2, tab3 = st.tabs(["👁️‍🗨️ Radar Giám Sát (Clustering)", "📋 Bảng Phân Tích Chi Tiết", "⚔️ MITRE ATT&CK Playbook"])
        
        with tab1:
            st.markdown(f"#### Biểu đồ phân tán lưu lượng mạng (AI Model: `{model_choice}`)")
            
            # Vẽ biểu đồ chuẩn Dark Mode của Plotly, đổi trục Y thành Packet_Size để biểu đồ bung rộng
            fig = px.scatter(
                final_df, 
                x="PPS", 
                y="Packet_Size", 
                color="Trạng thái",
                color_discrete_map={"Nguy Hiểm": "#ff3b3b", "An Toàn": "#00ff9d"},
                hover_data=["Nguồn Log", "Loại Tấn Công", "SYN", "Duration"],
                opacity=0.7
            )
            
            fig.update_traces(marker=dict(size=8, line=dict(width=0.5, color='white')))
            fig.update_layout(
                template="plotly_dark", # Giao diện đen bóng xịn sò
                plot_bgcolor="rgba(0,0,0,0)",
                paper_bgcolor="rgba(0,0,0,0)",
                xaxis_title="Tốc độ gửi gói tin (Packets/Second)",
                yaxis_title="Kích thước gói tin trung bình (Bytes)",
                legend_title="Cảnh báo AI",
                margin=dict(l=0, r=0, t=30, b=0),
                hovermode="closest"
            )
            st.plotly_chart(fig, use_container_width=True)

        with tab2:
            st.markdown("#### Nhật ký điều tra số (Forensics Log)")
            # Tạo hàm bôi màu dòng trong bảng Pandas
            def highlight_danger(row):
                if row['Trạng thái'] == 'Nguy Hiểm':
                    return ['background-color: rgba(255, 59, 59, 0.2); color: #ff3b3b'] * len(row)
                else:
                    return ['background-color: rgba(0, 255, 157, 0.1); color: #00ff9d'] * len(row)
            
            display_cols = ['Nguồn Log', 'PPS', 'Packet_Size', 'SYN', 'Duration', 'Trạng thái', 'Loại Tấn Công']
            styled_df = final_df[display_cols].style.apply(highlight_danger, axis=1)
            
            st.dataframe(styled_df, height=450, use_container_width=True)

        with tab3:
            col_mitre, col_action = st.columns(2)
            with col_mitre:
                st.info("### 🛡️ Kỹ Thuật Tấn Công (MITRE ATT&CK)")
                st.write("**ID:** `T1498` - Network Denial of Service")
                st.write("**Mô tả:** Đối tượng đang cố gắng làm cạn kiệt tài nguyên mạng (Băng thông, CPU Router) bằng cách gửi một lượng lớn lưu lượng rác (High PPS) với kích thước gói tin dị thường.")
            
            with col_action:
                st.error("### ⚡ Kịch Bản Ứng Cứu (SOAR Playbook)")
                st.write("1. **Block IP:** Ra lệnh Firewall chặn lập tức các dải IP có lượng PPS > 100,000.")
                st.write("2. **Rate Limiting:** Bật cơ chế giới hạn băng thông trên thiết bị Load Balancer.")
                st.write("3. **Sinkhole:** Chuyển hướng các luồng 'Nguy Hiểm' vào hệ thống Honeypot để phân tích thêm.")
                if danger_flows > 0:
                    st.button("🔴 THỰC THI CHẶN FIREWALL TỰ ĐỘNG (Demo)", type="primary")

elif not uploaded_files:
    # Giao diện chờ khi chưa nạp file
    st.info("👈 Hệ thống đang ở trạng thái chờ. Vui lòng nạp log mạng ở thanh công cụ bên trái và Kích hoạt quét.")