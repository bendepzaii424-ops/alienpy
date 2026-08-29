# AlienPy — Phần 1: Trình thông dịch CLI (`1-interpreter-cli/`)

## 1. Cấu trúc thư mục

```
1-interpreter-cli/
├── alien_compiler.py     # Trình thông dịch chính (transpile + exec)
├── examples/
│   └── hello.alien        # File mẫu để kiểm thử
├── installer/
│   ├── windows_setup.iss  # Script Inno Setup (Windows)
│   └── install_unix.sh    # Script cài đặt cho Mac/Linux
└── README.md
```

## 2. Chạy thử trực tiếp bằng Python (không cần đóng gói)

```bash
python3 alien_compiler.py examples/hello.alien
# Thêm --show-translation để xem mã Python đã dịch
python3 alien_compiler.py examples/hello.alien --show-translation
```

## 3. Đóng gói thành file thực thi bằng PyInstaller

### 3.1. Cài đặt PyInstaller

```bash
pip install pyinstaller
```

### 3.2. Build file nhị phân duy nhất

**Windows** (chạy trong PowerShell/CMD, cho ra `dist\alien.exe`):

```bash
pyinstaller --onefile --name alien alien_compiler.py
```

**macOS / Linux** (cho ra `dist/alien`):

```bash
pyinstaller --onefile --name alien alien_compiler.py
```

Cờ `--onefile` gom toàn bộ interpreter Python + thư viện vào **một** file
thực thi duy nhất, người dùng cuối không cần cài Python.

Sau khi build xong, file nằm ở: `dist/alien` (Unix) hoặc `dist/alien.exe`
(Windows). Bạn có thể copy file này vào thư mục `installer/` để đóng gói.

## 4. Tích hợp vào bộ cài đặt (thêm vào PATH hệ thống)

### 4.1. Windows — dùng Inno Setup

Cài [Inno Setup](https://jrsoftware.org/isinfo.php), sau đó dùng file
`installer/windows_setup.iss` (đã kèm sẵn trong thư mục này) để build ra
1 file `AlienPySetup.exe`. Script này:
- Copy `alien.exe` vào `C:\Program Files\AlienPy`
- Tự động thêm đường dẫn đó vào biến môi trường `PATH` của hệ thống

Build bằng dòng lệnh (nếu đã cài Inno Setup CLI `ISCC.exe`):

```bash
ISCC installer/windows_setup.iss
```

### 4.2. macOS / Linux — dùng Shell Script

Chạy file `installer/install_unix.sh` (đã kèm sẵn) để copy binary vào
`/usr/local/bin` (nằm sẵn trong PATH mặc định của hầu hết hệ thống):

```bash
chmod +x installer/install_unix.sh
sudo ./installer/install_unix.sh
```

Sau khi cài xong, kiểm tra bằng:

```bash
alien examples/hello.alien
```

## 5. Đóng gói toàn bộ thư mục thành `alien_compiler.zip`

Sau khi đã build xong binary và các script cài đặt, chạy lệnh sau tại
thư mục gốc `alienpy-project/` để nén **toàn bộ** thư mục
`1-interpreter-cli/` (bao gồm binary + installer) thành 1 file zip độc lập:

**Trên macOS / Linux:**

```bash
cd alienpy-project
zip -r alien_compiler.zip 1-interpreter-cli/
```

**Trên Windows (PowerShell):**

```powershell
cd alienpy-project
Compress-Archive -Path "1-interpreter-cli" -DestinationPath "alien_compiler.zip"
```

Kết quả: file `alien_compiler.zip` sẵn sàng để đăng lên GitHub Releases
hoặc trang web phân phối (Phần 3).
