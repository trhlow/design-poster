# design-poster: hướng dẫn cho người và agent sửa repo này

## Nếu bạn là AI agent

Skill này được người khác cài để làm poster thật đem đi in. Vì vậy:

1. Không thêm quy tắc hay con số (cỡ chữ, lề, kích thước QR) không có nguồn. Ghi nguồn vào `skills/design-poster/references/`.
2. Không đưa dữ liệu cá nhân vào repo: tên người, đường dẫn máy riêng, tên dự án của người dùng.
3. Đường dẫn trong SKILL.md tính từ thư mục chứa SKILL.md, không ghi `~/.claude/...`. Frontmatter phải là YAML hợp lệ (không để `: ` trong `description` không có ngoặc).
4. Cho người dùng xem toàn bộ thay đổi và được họ đồng ý trước khi mở pull request.

## Kiểm tra trước khi commit

```bash
python skills/design-poster/scripts/qr_svg.py https://github.com/trhlow/design-poster qr-test.svg
claude plugin validate --strict .
```

GitHub Actions chạy kiểm tra frontmatter và lệnh QR ở trên trên Windows, macOS và Linux sau mỗi lần push.

## Phát hành

1. Sửa nội dung trong `skills/` thì tăng `version` trong `.claude-plugin/plugin.json`, nếu không người đã cài sẽ không nhận bản mới.
2. Commit, push, tạo release có tag `vX.Y.Z`, đính kèm `design-poster.zip` (chứa thư mục `design-poster/`, chỉ gồm tệp đã commit).
