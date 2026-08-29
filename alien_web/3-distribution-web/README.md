# AlienPy — Phần 3: Trang web phân phối (`3-distribution-web/`)

## 1. Cấu trúc thư mục

```
3-distribution-web/
├── index.html            # Landing page (dark mode)
├── style.css             # Toàn bộ style (không phụ thuộc framework ngoài)
├── alien_compiler.zip    # File tải về #1 (từ Phần 1)
├── alien_extension.zip   # File tải về #2 (từ Phần 2)
└── README.md
```

> Trang này **thuần HTML/CSS**, không cần build step, không cần Node —
> mở thẳng `index.html` bằng trình duyệt là xem được ngay.

## 2. Xem thử ở máy local

```bash
cd 3-distribution-web
python3 -m http.server 8000
# Mở trình duyệt: http://localhost:8000
```

## 3. Lưu trữ file .zip miễn phí bằng GitHub Releases

Thay vì host file zip trực tiếp trên Netlify (giới hạn dung lượng free tier
và không tối ưu cho file binary lớn như `alien.exe`), cách chuẩn là dùng
**GitHub Releases** để lưu trữ file, sau đó trỏ nút tải trên landing page
sang link đó.

### Các bước:

1. Tạo 1 repository trên GitHub (ví dụ: `alienpy-lang`).
2. Push toàn bộ mã nguồn dự án lên repo đó:
   ```bash
   git init
   git add .
   git commit -m "AlienPy v1.0"
   git branch -M main
   git remote add origin https://github.com/<username>/alienpy-lang.git
   git push -u origin main
   ```
3. Vào tab **Releases** trên trang GitHub của repo → **"Create a new release"**.
4. Đặt tag (ví dụ `v1.0.0`), tiêu đề, mô tả.
5. Kéo thả 2 file `alien_compiler.zip` và `alien_extension.zip` vào ô
   **"Attach binaries"** → bấm **Publish release**.
6. GitHub sẽ cấp cho mỗi file 1 link tải trực tiếp, dạng:
   ```
   https://github.com/<username>/alienpy-lang/releases/download/v1.0.0/alien_compiler.zip
   https://github.com/<username>/alienpy-lang/releases/download/v1.0.0/alien_extension.zip
   ```
7. Mở `index.html`, tìm 2 thẻ `<a href="alien_compiler.zip" ...>` và
   `<a href="alien_extension.zip" ...>`, thay `href` bằng 2 link GitHub
   Release ở trên (giữ nguyên file `.zip` cục bộ nếu bạn vẫn muốn tải
   trực tiếp từ Netlify — cả 2 cách đều hoạt động).

## 4. Deploy landing page miễn phí bằng Netlify

### Cách 1 — Kéo thả (nhanh nhất, không cần Git)

1. Truy cập [https://app.netlify.com/drop](https://app.netlify.com/drop).
2. Kéo thả toàn bộ thư mục `3-distribution-web/` vào trang đó.
3. Netlify tự động deploy và cấp cho bạn 1 URL dạng
   `https://<ten-ngau-nhien>.netlify.app` ngay lập tức.

### Cách 2 — Liên kết với GitHub (tự động deploy khi push code mới)

1. Đăng nhập [Netlify](https://app.netlify.com) bằng tài khoản GitHub.
2. **"Add new site" → "Import an existing project"** → chọn repo
   `alienpy-lang` đã tạo ở Bước 3.
3. Cấu hình build:
   - **Base directory:** `3-distribution-web`
   - **Build command:** (để trống — không cần build)
   - **Publish directory:** `3-distribution-web`
4. Bấm **Deploy site**. Từ giờ, mỗi lần bạn `git push`, Netlify sẽ tự
   động deploy lại trang.
5. (Tuỳ chọn) Vào **Site settings → Domain management** để đổi sang tên
   miền tuỳ chỉnh hoặc subdomain đẹp hơn, ví dụ `alienpy.netlify.app`.

## 5. Đóng gói toàn bộ thư mục thành `alien_web.zip`

Tại thư mục gốc `alienpy-project/`, chạy:

**macOS / Linux:**

```bash
cd alienpy-project
zip -r alien_web.zip 3-distribution-web/
```

**Windows (PowerShell):**

```powershell
cd alienpy-project
Compress-Archive -Path "3-distribution-web" -DestinationPath "alien_web.zip"
```

---

## Tổng kết cấu trúc dự án hoàn chỉnh

```
alienpy-project/
├── 1-interpreter-cli/     -> alien_compiler.zip   (Phần 1)
├── 2-vscode-extension/    -> alien_extension.zip  (Phần 2)
├── 3-distribution-web/    -> alien_web.zip         (Phần 3)
├── alien_compiler.zip
├── alien_extension.zip
└── alien_web.zip
```

Cả 3 gói `.zip` này chính là 3 file bạn cần đăng lên GitHub Releases và
trỏ nút tải trên landing page (Netlify) tới chúng.
