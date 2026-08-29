// ---------------------------------------------------------------------------
// AlienPy VS Code Extension - extension.js
// ---------------------------------------------------------------------------
// Chức năng chính:
//   1. Đăng ký lệnh "alienpy.runFile" (nút 👽 trên thanh công cụ editor).
//   2. Khi bấm nút: lấy đường dẫn file .alien đang mở, gọi lệnh hệ thống
//      `alien <file>` (đã được cài đặt vào PATH ở Phần 1).
//   3. Kết quả stdout/stderr được đổ vào 1 Output Channel riêng ("AlienPy"),
//      không lẫn vào Terminal hay Output Channel khác.
// ---------------------------------------------------------------------------

const vscode = require("vscode");
const { exec } = require("child_process");
const path = require("path");

/**
 * Được VS Code gọi khi extension được kích hoạt
 * (activationEvents: onLanguage:alienpy trong package.json).
 * @param {vscode.ExtensionContext} context
 */
function activate(context) {
  // Tạo 1 Output Channel riêng cho AlienPy, tách biệt khỏi các log khác.
  const outputChannel = vscode.window.createOutputChannel("AlienPy");

  // Đăng ký lệnh "alienpy.runFile" — được gọi khi người dùng bấm nút 👽
  const runFileCommand = vscode.commands.registerCommand(
    "alienpy.runFile",
    () => {
      const editor = vscode.window.activeTextEditor;

      if (!editor) {
        vscode.window.showErrorMessage(
          "👽 AlienPy: Không có file nào đang mở."
        );
        return;
      }

      const document = editor.document;
      const filePath = document.fileName;

      if (!filePath.endsWith(".alien")) {
        vscode.window.showWarningMessage(
          "👽 AlienPy: File hiện tại không có đuôi .alien."
        );
        return;
      }

      // Lưu file trước khi chạy để đảm bảo thực thi đúng nội dung mới nhất
      document.save().then(() => {
        runAlienFile(filePath, outputChannel);
      });
    }
  );

  context.subscriptions.push(runFileCommand);
  context.subscriptions.push(outputChannel);
}

/**
 * Gọi lệnh hệ thống `alien <filePath>` và stream kết quả ra Output Channel.
 * @param {string} filePath - đường dẫn tuyệt đối tới file .alien
 * @param {vscode.OutputChannel} outputChannel
 */
function runAlienFile(filePath, outputChannel) {
  outputChannel.clear();
  outputChannel.show(true); // true = giữ focus ở editor, không cướp focus
  outputChannel.appendLine(`👽 Đang chạy: ${path.basename(filePath)}`);
  outputChannel.appendLine("-----------------------------------------");

  // Gọi lệnh "alien" đã được thêm vào PATH hệ thống ở bước cài đặt (Phần 1).
  // Dùng dấu ngoặc kép quanh filePath để xử lý đường dẫn có khoảng trắng.
  const command = `alien "${filePath}"`;

  exec(command, { cwd: path.dirname(filePath) }, (error, stdout, stderr) => {
    if (stdout) {
      outputChannel.append(stdout);
    }
    if (stderr) {
      outputChannel.append(stderr);
    }
    if (error) {
      outputChannel.appendLine("");
      outputChannel.appendLine(`[Lỗi] Không thể chạy lệnh 'alien': ${error.message}`);
      outputChannel.appendLine(
        "👉 Kiểm tra lại: lệnh 'alien' đã được cài đặt và thêm vào PATH hệ thống chưa? (xem README Phần 1)"
      );
      vscode.window.showErrorMessage(
        "👽 AlienPy: Lỗi khi thực thi. Xem chi tiết ở Output Channel 'AlienPy'."
      );
    } else {
      outputChannel.appendLine("-----------------------------------------");
      outputChannel.appendLine("✅ Hoàn tất.");
    }
  });
}

/**
 * Được VS Code gọi khi extension bị deactivate (dọn dẹp tài nguyên nếu cần).
 */
function deactivate() {}

module.exports = {
  activate,
  deactivate,
};
