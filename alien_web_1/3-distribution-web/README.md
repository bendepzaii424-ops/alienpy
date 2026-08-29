# AlienPy — Trang web phân phối (`3-distribution-web/`)

## 1. Cấu trúc thư mục

```
3-distribution-web/
├── index.html            # Landing page (dark mode) — chỉ 2 nút tải
├── style.css             # Toàn bộ style
├── alien_compiler.zip    # File tải về #1 (từ Phần 1)
├── alien_extension.zip   # File tải về #2 (từ Phần 2)
└── README.md
```

> Trang chỉ có **đúng 2 nút tải**: `alien_compiler.zip` và
> `alien_extension.zip`. Không có mục tải mã nguồn của chính trang web.

## 2. Xem thử ở máy local

```bash
cd 3-distribution-web
python3 -m http.server 8000
# Mở trình duyệt: http://localhost:8000
```

## 3. Lưu trữ 2 file .zip miễn phí bằng GitHub Releases

1. Push toàn bộ mã nguồn dự án lên 1 repo GitHub.
2. Vào tab **Releases** → **"Create a new release"**.
3. Đặt tag (ví dụ `v1.0.0`) → kéo thả `alien_compiler.zip` và
   `alien_extension.zip` vào ô **"Attach binaries"** → **Publish release**.
4. Bạn sẽ có 2 link tải trực tiếp dạng:
   ```
   https://github.com/<username>/<repo>/releases/download/v1.0.0/alien_compiler.zip
   https://github.com/<username>/<repo>/releases/download/v1.0.0/alien_extension.zip
   ```
5. Mở `index.html`, thay `href="alien_compiler.zip"` và
   `href="alien_extension.zip"` bằng 2 link trên nếu muốn trỏ về GitHub
   thay vì file cục bộ (cả 2 cách đều hoạt động được).

## 4. Deploy landing page miễn phí bằng Netlify

**Cách nhanh nhất — kéo thả:**
1. Vào [https://app.netlify.com/drop](https://app.netlify.com/drop).
2. Kéo thả thư mục `3-distribution-web/` vào đó.
3. Nhận URL dạng `https://<ten>.netlify.app` ngay lập tức.

**Cách liên kết GitHub (auto-deploy mỗi lần push):**
1. Đăng nhập Netlify bằng GitHub → **"Import an existing project"**.
2. Cấu hình:
   - Base directory: `3-distribution-web`
   - Build command: (để trống)
   - Publish directory: `3-distribution-web`
3. **Deploy site**.
