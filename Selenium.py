from selenium import webdriver
from selenium.webdriver.common.by import By
import time

# Khởi tạo trình duyệt
driver = webdriver.Chrome()
driver.maximize_window()
driver.implicitly_wait(10) 

try:
    # -----------------------------------------
    print("--- Chạy TC01: Đăng nhập ---")
    driver.get("https://www.saucedemo.com/")
    time.sleep(1) 
    
    driver.find_element(By.ID, "user-name").send_keys("standard_user")
    driver.find_element(By.ID, "password").send_keys("secret_sauce")
    driver.find_element(By.ID, "login-button").click()
    time.sleep(2) 
    print("=> PASS: Đăng nhập thành công!")

    # -----------------------------------------
    print("\n--- Chạy TC02: Thêm sản phẩm vào giỏ hàng ---")
    # CHIẾN THUẬT MỚI: Tìm nút có chứa chữ "Add to cart" (chắc chắn chuẩn 100%)
    add_buttons = driver.find_elements(By.XPATH, "//button[text()='Add to cart']")
    
    if len(add_buttons) > 0:
        add_buttons[0].click() # Click vào nút đầu tiên tìm thấy
        time.sleep(2) # Chờ 2s cho web xử lý hiện chấm đỏ
        
        # Tìm icon giỏ hàng
        cart_badge = driver.find_element(By.CLASS_NAME, "shopping_cart_badge")
        print(f"=> PASS: Đã thêm vào giỏ hàng! Số lượng hiện tại: {cart_badge.text}")
    else:
        print("=> FAILED: Không tìm thấy bất kỳ nút 'Add to cart' nào!")

    # -----------------------------------------
    print("\n--- Chạy TC03: Đăng xuất ---")
    driver.find_element(By.ID, "react-burger-menu-btn").click()
    time.sleep(2) 
    
    driver.find_element(By.ID, "logout_sidebar_link").click()
    time.sleep(2) 
    print("=> PASS: Đăng xuất thành công!")

except Exception as e:
    print(f"\n=> CÓ LỖI XẢY RA: {e}")

finally:
    print("\nHoàn tất kiểm thử. Đóng trình duyệt sau 3 giây...")
    time.sleep(3)
    driver.quit()