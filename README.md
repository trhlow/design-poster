# design-poster

design-poster là skill cho AI agent thiết kế poster in: poster đồ án tốt nghiệp, luận văn, NCKH, poster hội nghị, poster ngày trưng bày dự án, khổ A0, A1, A2, dọc hoặc ngang. Skill đi từ brief tới tệp in được, dựng trong Figma hoặc công cụ khác.

## Cách hoạt động

Bạn nhờ agent làm poster cho đồ án, hoặc than poster hiện tại "rối quá", "nhìn như AI làm". Agent thấy việc khớp mô tả của skill nên tự gọi skill, bạn không cần gõ lệnh.

Poster được thiết kế quanh ba phép thử: người đi ngang nói được dự án là gì sau 3 giây; người đọc hiểu vấn đề, cách làm, kết quả và phần còn thiếu sau 30 giây mà không cần tác giả đứng cạnh; tác giả chỉ theo được thứ tự khi thuyết trình 3 phút.

Agent hỏi trước mục đích, người xem, khổ giấy, mẫu của khoa và tư liệu thật (ảnh chụp sản phẩm, số đo, logo). Nó viết một câu thông điệp và toàn bộ chữ trước khi dàn trang, rồi đề xuất hai ba ý tưởng bằng phác thảo ASCII để bạn chọn trước khi dựng. Hình chính lấy từ chính thế giới của dự án (phòng thi, thiết bị, bản đồ), không dùng bố cục thẻ, dải số lớn hay lưới icon nhìn như AI làm.

Skill có bảng cỡ chữ theo khổ giấy, quy tắc màu, biểu đồ, logo, danh sách kiểm tra trước khi in (tràn khung, chồng chữ, số liệu có nguồn, QR quét được) và thông số in (bleed 3 mm, 300 dpi, PDF/X-4). Mã QR tạo bằng `scripts/qr_svg.py`: xuất SVG vector rồi tự giải mã lại để chứng minh mã mở đúng link.

## Cài đặt

### Claude Code

```bash
/plugin marketplace add trhlow/design-poster
```

Sau đó (gửi riêng):

```bash
/plugin install design-poster@design-poster
```

Từ terminal: `claude plugin marketplace add trhlow/design-poster` rồi `claude plugin install design-poster@design-poster`. Gọi tay bằng `/design-poster:design-poster`, hoặc chỉ cần mô tả việc cần làm.

### Codex, Cursor, Gemini CLI, GitHub Copilot, OpenCode, Antigravity

Cài bằng CLI [skills](https://github.com/vercel-labs/skills) (cần Node.js):

```bash
npx skills add trhlow/design-poster -g
```

Thêm `-a codex`, `-a cursor`, `-a gemini-cli`... để chỉ định agent. Bỏ `-g` để chỉ cài vào dự án hiện tại.

### Chép tay

Chép thư mục `skills/design-poster` vào thư mục skill của agent, ví dụ `~/.claude/skills/` cho Claude Code, `~/.agents/skills/` cho Codex.

### claude.ai

Tải `design-poster.zip` ở trang [Releases](https://github.com/trhlow/design-poster/releases/latest) rồi đưa lên phần Skills của claude.ai.

### Yêu cầu

- Python 3 và `segno` (`pip install segno`) để tạo mã QR. Thêm `zxing-cpp` và `numpy` để script tự giải mã kiểm tra; thiếu thì script bỏ qua bước kiểm và báo.
- Dựng trong Figma: cần Figma MCP server. Không có thì agent dựng bằng công cụ khác, các quy tắc thiết kế vẫn dùng được.

## Bên trong có gì

```
skills/design-poster/
  SKILL.md                      quy trình 8 bước, từ brief tới in
  references/research.md        nghiên cứu, hướng dẫn của các trường, yêu cầu của khoa ở Việt Nam, nguồn
  references/print-and-sizes.md khổ giấy, cỡ chữ theo khổ, QR, thông số tệp in
  references/figma-build.md     cách dựng poster qua Figma MCP và các bẫy thường gặp
  scripts/qr_svg.py             tạo QR SVG vector và kiểm tra giải mã
```

## Nguyên tắc

- Không bịa số liệu: con số nào cũng phải có nguồn thật; thiếu thì hỏi.
- Mẫu và quy định của khoa thắng mọi quy tắc trong skill.
- Chọn ý tưởng bằng phác thảo trước, dựng sau.
- Xem ảnh chụp toàn poster sau mỗi thay đổi lớn và đo tràn khung, không đoán.

## Đóng góp

Thấy lỗi hoặc muốn bổ sung yêu cầu poster của trường bạn thì mở issue tại https://github.com/trhlow/design-poster/issues, kèm văn bản gốc của quy định. Trước khi sửa, đọc [AGENTS.md](AGENTS.md).

## Cập nhật

- Claude Code: `claude plugin marketplace update design-poster`, rồi `claude plugin update design-poster@design-poster` và khởi động lại.
- Cài bằng `npx skills`: `npx skills update`.

## Giấy phép

MIT. Xem [LICENSE](LICENSE).

## English

design-poster is an agent skill for designing printed posters: academic and conference posters, capstone and thesis posters, project showcase posters, A0 to A2. It walks the agent from brief to print-ready file: one takeaway message, a concept drawn from the project's own world (proposed as ASCII sketches before building), reading order and grid, type sizes per paper size, colour, real figures and charts, logos, QR codes, a pre-print checklist and the print spec (bleed, dpi, PDF/X). It lists the layout defaults that make a poster look AI-made so the agent avoids them, and includes notes for building in Figma via MCP.

Install in Claude Code with `/plugin marketplace add trhlow/design-poster`, then `/plugin install design-poster@design-poster`. For Codex, Cursor, Gemini CLI, GitHub Copilot and others: `npx skills add trhlow/design-poster -g`. The QR script needs Python 3 and `segno`; `zxing-cpp` and `numpy` enable the decode check. The skill is written in English with Vietnamese faculty requirements included.
