# AlienPy — Phần 2: VS Code Extension (`2-vscode-extension/`)

## 1. Cấu trúc thư mục

```
2-vscode-extension/
├── package.json                    # Manifest extension (lệnh, ngôn ngữ, grammar)
├── language-configuration.json     # Comment (#), bracket matching, indentation
├── extension.js                    # Logic chính: nút 👽 -> gọi lệnh `alien`
├── syntaxes/
│   └── alien.tmLanguage.json       # TextMate Grammar tô màu cú pháp
├── .vscodeignore                   # Loại trừ file thừa khi đóng gói .vsix
└── README.md
```

## 2. Chạy thử extension ngay trong VS Code (chế độ Dev)

1. Mở thư mục `2-vscode-extension/` bằng VS Code.
2. Nhấn `F5` (hoặc menu Run > Start Debugging).
3. Một cửa sổ **Extension Development Host** mới sẽ mở ra.
4. Trong cửa sổ đó, mở 1 file `.alien` (ví dụ file mẫu ở
   `1-interpreter-cli/examples/hello.alien`) — bạn sẽ thấy:
   - Cú pháp được tô màu (`zip`, `Zip`, `zIp`, `ZAP`, `zim`, `zem` có màu riêng).
   - Icon 👽 xuất hiện ở góc trên bên phải editor (nhóm "navigation").

> **Lưu ý quan trọng:** Nút 👽 gọi lệnh hệ thống `alien`, nên trước khi test
> bạn phải hoàn tất cài đặt Phần 1 (để lệnh `alien` có sẵn trong PATH).
> Kết quả (hoặc lỗi) sẽ hiện trong tab **Output** > chọn kênh **"AlienPy"**.

## 3. Đóng gói thành file `.vsix`

### 3.1. Cài `vsce` (Visual Studio Code Extension manager)

```bash
npm install -g @vscode/vsce
```

### 3.2. Build file .vsix

Chạy tại thư mục `2-vscode-extension/`:

```bash
vsce package
```

Lệnh này sẽ kiểm tra `package.json`, đóng gói toàn bộ extension (trừ các
file trong `.vscodeignore`) thành 1 file, ví dụ:
`alienpy-language-1.0.0.vsix`.

### 3.3. Cài extension từ file .vsix (để test bản đóng gói thật)

Trong VS Code: `Ctrl+Shift+P` (hoặc `Cmd+Shift+P`) → gõ
**"Extensions: Install from VSIX..."** → chọn file `.vsix` vừa build.

Hoặc bằng dòng lệnh:

```bash
code --install-extension alienpy-language-1.0.0.vsix
```

## 4. (Tuỳ chọn) Đăng lên VS Code Marketplace

Nếu muốn public rộng rãi thay vì chỉ chia sẻ file `.vsix`:

```bash
vsce login <publisher-name>
vsce publish
```

Cần tạo Personal Access Token trên Azure DevOps trước — không bắt buộc
cho việc phân phối qua trang web riêng (Phần 3).

## 5. Đóng gói toàn bộ thư mục thành `alien_extension.zip`

Tại thư mục gốc `alienpy-project/`, chạy:

**macOS / Linux:**

```bash
cd alienpy-project
zip -r alien_extension.zip 2-vscode-extension/
```

**Windows (PowerShell):**

```powershell
cd alienpy-project
Compress-Archive -Path "2-vscode-extension" -DestinationPath "alien_extension.zip"
```

Kết quả: `alien_extension.zip` chứa toàn bộ mã nguồn extension (kèm file
`.vsix` nếu bạn đã build), sẵn sàng đăng lên trang phân phối (Phần 3).
