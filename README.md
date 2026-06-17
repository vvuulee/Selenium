# Báo cáo Thực hành Kiểm Thử Tự Động (Selenium)

## 1. Giới thiệu
- **Mục đích:** Thực hành xây dựng kịch bản kiểm thử tự động (Automation Test).
- **Website mục tiêu:** Swag Labs (https://www.saucedemo.com/) 
- **Công cụ:** Python, Selenium WebDriver.

## 2. Kịch bản kiểm thử (Test Cases)
Dự án bao gồm 03 luồng kiểm thử cơ bản:
1. **TC01 - Đăng nhập (Login):** Điền tài khoản hợp lệ (`standard_user`) và đăng nhập thành công vào hệ thống.
2. **TC02 - Thêm vào giỏ hàng (Add to Cart):** Quét tìm và click vào nút "Add to cart", sau đó xác minh số lượng trên icon giỏ hàng đã tăng lên.
3. **TC03 - Đăng xuất (Logout):** Mở menu điều hướng và click nút Logout để quay lại màn hình đăng nhập.

## 3. Hướng dẫn chạy Script
1. Clone repository này về máy.
2. Cài đặt thư viện: `pip install selenium`
3. Chạy file script: `python Selenium.py`
