# alienpy
# 👽 AlienPy Language v1.0.0

Chào mừng đến với **AlienPy** - Ngôn ngữ lập trình mang phong cách thực thể ngoài hành tinh độc đáo! Ngôn ngữ này giữ nguyên cơ chế quản lý khối bằng cách thụt lề (indentation) cực kỳ tường minh của Python, nhưng thay thế toàn bộ hệ thống từ khóa cốt lõi bằng các tín hiệu âm thanh Alien (`zip`, `zim`, `zem`, `ZAP`).

Dự án này bao gồm trọn gói: **Trình thông dịch độc lập (CLI)**, **Tiện ích mở rộng VS Code (Syntax Highlighting)** và **Trang web giới thiệu sản phẩm**.

---

## 🛸 1. Bảng Từ Khóa AlienPy (Đặc Tả Ngôn Ngữ)

| Từ khóa Alien | Từ khóa Python tương đương | Ý nghĩa / Chức năng |
| :--- | :--- | :--- |
| `zip` | `if` | Câu lệnh điều kiện (Nếu...) |
| `zim` | `else` | Câu lệnh rẽ nhánh ngược lại |
| `zem` | `while` | Vòng lặp điều kiện |
| `Zip` | `def` | Khai báo một hàm mới |
| `ZAP` | `print()` | Hàm phát tín hiệu / In dữ liệu ra màn hình |
| `zIp i X:` | `for i in range(X):` | Vòng lặp số chạy từ `0` đến `X-1` |

> ⚠️ **Lưu ý phân biệt chữ hoa chữ thường:** Hãy chú ý sự khác biệt giữa `zip` (if), `Zip` (def) và `zIp` (for). Trình thông dịch phân biệt rất nghiêm ngặt!

---

## 💻 2. Ví Dụ Mã Nguồn (`demo.alien`)

Dưới đây là một đoạn code hợp lệ viết bằng ngôn ngữ AlienPy:

```python
# Định nghĩa một hàm Alien
Zip chao_phi_thuyen(ten):
    ZAP("Đang kết nối tín hiệu với...")
    ZAP(ten)

# Gọi hàm
chao_phi_thuyen("Apollo 11")

# Vòng lặp số và câu lệnh điều kiện
zIp k 3:
    zip k == 1:
        ZAP("Phát hiện vật thể lạ ở vòng lập số 1!")
    zim:
        ZAP("Không gian an toàn.")
```

---

## 📦 3. Cấu Trúc Thư Mục Dự Án

Dự án được phân tách thành 3 tệp nén `.zip` độc lập để dễ dàng quản lý và phân phối lên trang web tải về:

```text
alienpy-project/
├── 1-interpreter-cli/   --> Đóng gói thành `alien_compiler.zip` (Chứa Trình thông dịch & Bộ cài PATH)
├── 2-vscode-extension/  --> Đóng gói thành `alien_extension.zip` (Chứa mã nguồn extension VS Code)
└── 3-distribution-web/  --> Đóng gói thành `alien_web.zip` (Chứa mã nguồn trang web Render/Netlify)
```

---

## 🚀 4. Hướng Dẫn Cài Đặt Cho Người Dùng

Để sử dụng ngôn ngữ này trên máy tính cá nhân, người dùng chỉ cần thực hiện 3 bước đơn giản:

### Bước 1: Cài đặt Trình thông dịch vào hệ thống
1. Tải tệp `alien_compiler.zip` từ trang web của bạn, giải nén và chạy file cài đặt (`alien_setup.exe` trên Windows hoặc chạy lệnh `./install.sh` trên Linux/macOS).
2. Bộ cài sẽ tự động cấu hình **Biến môi trường (System PATH)**. Bạn có thể mở Terminal lên và kiểm tra bằng lệnh:
   ```bash
   alien --version
   ```

### Bước 2: Tích hợp giao diện vào VS Code
1. Tải tệp `alien_extension.zip`, giải nén để lấy file `alien-lang-extension-0.0.1.vsix`.
2. Mở **VS Code** lên, nhấn tổ hợp phím `Ctrl + Shift + P` (hoặc `Cmd + Shift + P` trên Mac).
3. Gõ chữ `Install from VSIX...`, bấm chọn và tìm đến file `.vsix` vừa tải để cài đặt tự động tính năng đổi màu chữ cú pháp.

### Bước 3: Chạy mã nguồn Alien
1. Tạo một file bất kỳ có đuôi là `.alien` (Ví dụ: `ufo.alien`).
2. Viết mã nguồn tiếng Alien vào file và lưu lại.
3. Bấm vào biểu tượng hình **👽 (Icon Run)** ở góc trên bên phải thanh công cụ VS Code, kết quả chương trình sẽ tự động thực thi và trả về ở khung Output bên dưới!

---
⭐ *Gợi ý: Nếu bạn thấy dự án ngôn ngữ ngoài hành tinh này thú vị, hãy tặng cho kho chứa này 1 dấu Star nhé!*
