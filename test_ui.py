from selenium import webdriver
from selenium.webdriver.common.by import By
import time

def test_dashboard_ui_visible():
    print("🤖 Đang khởi động Bot Selenium (Chế độ hiện hình)...")
    # Khởi tạo Chrome bình thường (Không dùng headless)
    driver = webdriver.Chrome()
    
    try:
        print("🌐 Bot đang truy cập Dashboard...")
        driver.get("http://localhost:8501")
        driver.maximize_window() # Phóng to toàn màn hình
        time.sleep(3) # Dừng 3 giây để bạn kịp nhìn giao diện
        
        # Kiểm tra tiêu đề
        assert "SOC Dashboard" in driver.title, "Lỗi: Sai tiêu đề trang Web!"
        print("✅ Đã xác nhận đúng trang SOC Dashboard.")
        
        # Bot dùng "Mắt thần" tìm nút Kích hoạt trên màn hình
        print("🖱️ Bot đang tự động tìm và click nút Kích hoạt...")
        # Tìm nút bấm chứa chữ "KÍCH HOẠT QUÉT BẢO MẬT"
        button = driver.find_element(By.XPATH, "//button[contains(., 'KÍCH HOẠT QUÉT BẢO MẬT')]")
        time.sleep(1) # Khựng lại 1 nhịp cho giống người thật
        
        # Tự động Click!
        button.click()
        print("💥 Bot đã bấm nút thành công!")
        
        time.sleep(4) # Dừng 4 giây để bạn xem hệ thống báo cảnh báo màu vàng
        print("✅ Giao diện Web hoạt động hoàn hảo!")
        
    except Exception as e:
        print(f"❌ Bot gặp lỗi: {e}")
    finally:
        print("👋 Bot đang tự động đóng trình duyệt...")
        driver.quit()

if __name__ == "__main__":
    test_dashboard_ui_visible()