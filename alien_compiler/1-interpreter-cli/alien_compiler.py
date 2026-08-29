#!/usr/bin/env python3
"""
AlienPy Interpreter (alien_compiler.py)
----------------------------------------
Đọc file mã nguồn AlienPy (đuôi .alien), dịch (transpile) các từ khóa
Alien sang cú pháp Python chuẩn, rồi thực thi bằng exec().

Bảng ánh xạ từ khóa (PHÂN BIỆT HOA THƯỜNG):
    zip   -> if
    zim   -> else
    zem   -> while
    ZAP   -> print
    Zip   -> def
    zIp X N:  -> for X in range(N):

Nguyên tắc an toàn:
    - Dùng \b (word boundary) để không dịch nhầm khi từ khóa nằm
      trong 1 định danh khác (vd: "zipper" không bị biến thành "ifper").
    - Không dịch bất cứ thứ gì nằm bên trong chuỗi (string literal),
      để người dùng vẫn có thể ZAP("zip là một từ trong Alien").
"""

import sys
import os
import re


# ---------------------------------------------------------------------------
# BƯỚC 1: Bảng từ khóa
# ---------------------------------------------------------------------------
# Thứ tự áp dụng quan trọng: các từ khóa dài/đặc biệt (zIp) phải được xử lý
# bằng regex riêng (vì nó không map 1-1 sang 1 từ khóa Python), còn lại
# là các cặp map 1-1 đơn giản.
SIMPLE_KEYWORD_MAP = {
    "zip": "if",
    "zim": "else",
    "zem": "while",
    "ZAP": "print",
    "Zip": "def",
}

# Regex cho zIp <bien> <so>:  ->  for <bien> in range(<so>):
# Ví dụ:  zIp i 5:      -> for i in range(5):
#         zIp idx count: -> for idx in range(count):
ZIP_FOR_PATTERN = re.compile(
    r"\bzIp\s+([A-Za-z_][A-Za-z0-9_]*)\s+([A-Za-z0-9_]+)\s*:"
)

# Regex để tách 1 dòng thành các đoạn nằm NGOÀI chuỗi và NẰM TRONG chuỗi.
# Hỗ trợ cả nháy đơn ' và nháy kép ", có xử lý escape \" và \'.
STRING_LITERAL_PATTERN = re.compile(
    r"""(
        "(?:\\.|[^"\\])*"   |   # chuỗi nháy kép "..."
        '(?:\\.|[^'\\])*'       # chuỗi nháy đơn '...'
    )""",
    re.VERBOSE,
)


def _translate_segment(code_segment: str) -> str:
    """
    Dịch 1 đoạn code (đã đảm bảo KHÔNG chứa string literal) từ AlienPy
    sang Python, sử dụng \\b để tránh dịch nhầm vào giữa 1 định danh khác.
    """
    # 1. Xử lý cú pháp for đặc biệt trước (zIp i 5: -> for i in range(5):)
    code_segment = ZIP_FOR_PATTERN.sub(r"for \1 in range(\2):", code_segment)

    # 2. Xử lý các từ khóa map 1-1 còn lại
    for alien_kw, python_kw in SIMPLE_KEYWORD_MAP.items():
        pattern = r"\b" + re.escape(alien_kw) + r"\b"
        code_segment = re.sub(pattern, python_kw, code_segment)

    return code_segment


def translate_line(line: str) -> str:
    """
    Dịch 1 dòng mã AlienPy sang Python, giữ nguyên các chuỗi văn bản
    (string literal) không bị đụng tới.
    """
    parts = STRING_LITERAL_PATTERN.split(line)
    # re.split với group sẽ trả về xen kẽ: [code, string, code, string, ...]
    # Các phần tử là string literal sẽ khớp đúng với STRING_LITERAL_PATTERN,
    # ta chỉ dịch những phần KHÔNG phải string literal.
    translated_parts = []
    for part in parts:
        if STRING_LITERAL_PATTERN.fullmatch(part or ""):
            translated_parts.append(part)  # giữ nguyên chuỗi
        else:
            translated_parts.append(_translate_segment(part))
    return "".join(translated_parts)


def transpile_source(source_code: str) -> str:
    """Dịch toàn bộ mã nguồn AlienPy (nhiều dòng) sang Python."""
    lines = source_code.splitlines()
    translated_lines = [translate_line(line) for line in lines]
    return "\n".join(translated_lines)


def run_alien_file(filepath: str, show_translation: bool = False) -> None:
    """Đọc, dịch và thực thi 1 file .alien."""
    if not os.path.isfile(filepath):
        print(f"[Lỗi] Không tìm thấy file: {filepath}", file=sys.stderr)
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        alien_source = f.read()

    python_code = transpile_source(alien_source)

    if show_translation:
        print("----- Mã Python sau khi dịch -----")
        print(python_code)
        print("-----------------------------------")

    # Thực thi mã Python đã dịch trong 1 namespace riêng biệt
    exec_globals = {"__name__": "__main__"}
    try:
        exec(compile(python_code, filepath, "exec"), exec_globals)
    except Exception as exc:  # noqa: BLE001 - muốn bắt mọi lỗi runtime của AlienPy
        print(f"[Lỗi thực thi AlienPy] {exc}", file=sys.stderr)
        sys.exit(1)


def main() -> None:
    if len(sys.argv) < 2:
        print("Cách dùng: alien <file.alien> [--show-translation]")
        sys.exit(1)

    filepath = sys.argv[1]
    show_translation = "--show-translation" in sys.argv[2:]

    if not filepath.endswith(".alien"):
        print("[Cảnh báo] File không có đuôi .alien, vẫn tiếp tục thực thi...")

    run_alien_file(filepath, show_translation=show_translation)


if __name__ == "__main__":
    main()
