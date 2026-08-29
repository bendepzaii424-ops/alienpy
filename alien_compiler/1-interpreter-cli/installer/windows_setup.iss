; ---------------------------------------------------------------------------
; AlienPy - Windows Installer Script (Inno Setup)
; Chức năng: copy alien.exe vào Program Files và tự động thêm vào PATH.
;
; Cách build:
;   1. Cài Inno Setup: https://jrsoftware.org/isinfo.php
;   2. Đặt file "alien.exe" (build từ PyInstaller, xem README.md) vào
;      cùng thư mục với file .iss này (hoặc sửa lại đường dẫn Source bên dưới).
;   3. Chạy: ISCC windows_setup.iss
;   4. Kết quả: file AlienPySetup.exe trong thư mục Output/
; ---------------------------------------------------------------------------

#define MyAppName "AlienPy"
#define MyAppVersion "1.0"
#define MyAppExeName "alien.exe"

[Setup]
AppName={#MyAppName}
AppVersion={#MyAppVersion}
DefaultDirName={autopf}\{#MyAppName}
DefaultGroupName={#MyAppName}
OutputDir=Output
OutputBaseFilename=AlienPySetup
Compression=lzma2
SolidCompression=yes
ArchitecturesInstallIn64BitMode=x64
DisableProgramGroupPage=yes

[Files]
; Giả định alien.exe (build bằng PyInstaller) nằm cùng thư mục với script này.
Source: "alien.exe"; DestDir: "{app}"; Flags: ignoreversion

[Registry]
; Thêm thư mục cài đặt vào biến môi trường PATH của hệ thống (machine-wide).
Root: HKLM; Subkey: "SYSTEM\CurrentControlSet\Control\Session Manager\Environment"; \
    ValueType: expandsz; ValueName: "Path"; \
    ValueData: "{olddata};{app}"; \
    Check: NeedsAddPath('{app}')

[Code]
// Kiểm tra xem đường dẫn đã có trong PATH chưa, tránh thêm trùng lặp
function NeedsAddPath(Param: string): boolean;
var
  OrigPath: string;
begin
  if not RegQueryStringValue(HKEY_LOCAL_MACHINE,
    'SYSTEM\CurrentControlSet\Control\Session Manager\Environment',
    'Path', OrigPath)
  then begin
    Result := True;
    exit;
  end;
  Result := Pos(';' + Param + ';', ';' + OrigPath + ';') = 0;
end;
