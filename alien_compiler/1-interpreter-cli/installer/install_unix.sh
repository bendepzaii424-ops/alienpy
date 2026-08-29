#!/usr/bin/env bash
# ---------------------------------------------------------------------------
# AlienPy - Trình cài đặt cho macOS / Linux
# Copy binary "alien" (build bằng PyInstaller) vào /usr/local/bin,
# thư mục này đã nằm sẵn trong PATH mặc định trên hầu hết hệ thống Unix.
#
# Cách dùng:
#   1. Build binary trước (xem README.md): pyinstaller --onefile --name alien alien_compiler.py
#   2. Copy file dist/alien vào cùng thư mục với script này (hoặc sửa BINARY_PATH bên dưới)
#   3. chmod +x install_unix.sh && sudo ./install_unix.sh
# ---------------------------------------------------------------------------

set -e

BINARY_NAME="alien"
BINARY_PATH="./${BINARY_NAME}"
INSTALL_DIR="/usr/local/bin"

if [ ! -f "$BINARY_PATH" ]; then
    echo "[Lỗi] Không tìm thấy file binary '$BINARY_PATH'."
    echo "Hãy build trước bằng: pyinstaller --onefile --name alien alien_compiler.py"
    exit 1
fi

if [ "$(id -u)" -ne 0 ]; then
    echo "[Lỗi] Cần quyền admin. Vui lòng chạy lại với: sudo ./install_unix.sh"
    exit 1
fi

echo "Đang cài đặt AlienPy vào ${INSTALL_DIR}..."
cp "$BINARY_PATH" "${INSTALL_DIR}/${BINARY_NAME}"
chmod +x "${INSTALL_DIR}/${BINARY_NAME}"

echo "Cài đặt hoàn tất!"
echo "Kiểm tra bằng lệnh: alien --help  (hoặc: alien <file.alien>)"
