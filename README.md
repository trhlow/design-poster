<a id="readme-top"></a>

<div align="center">
  <h1>design-poster</h1>

  <p>
    Skill cho Claude Code thiết kế poster in: poster đồ án tốt nghiệp, luận văn, NCKH, hội nghị và ngày trưng bày dự án, khổ A0 đến A2.<br>
    Đi từ brief tới tệp in được, dựa trên hướng dẫn của các trường, nghiên cứu về poster và yêu cầu của khoa ở Việt Nam.
  </p>

  <p>
    <a href="#cài-đặt"><strong>Cài đặt</strong></a>
    &middot;
    <a href="skills/design-poster/SKILL.md">Nội dung skill</a>
    &middot;
    <a href="https://github.com/trhlow/design-poster/issues">Báo lỗi</a>
  </p>

  <p>
    <img src="https://img.shields.io/badge/Claude%20Code-plugin-D97757?logo=claude&logoColor=white" alt="Plugin Claude Code">
    <img src="https://img.shields.io/badge/version-1.0.0-blue" alt="Phiên bản 1.0.0">
    <a href="https://github.com/trhlow/design-poster/actions/workflows/test.yml"><img src="https://github.com/trhlow/design-poster/actions/workflows/test.yml/badge.svg" alt="Kiểm thử tự động"></a>
    <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-green" alt="Giấy phép MIT"></a>
  </p>
</div>

<details>
  <summary><strong>Mục lục</strong></summary>

1. [Giới thiệu](#giới-thiệu)
2. [Tính năng](#tính-năng)
3. [Cài đặt](#cài-đặt)
4. [Cách dùng](#cách-dùng)
5. [Phát triển và kiểm thử](#phát-triển-và-kiểm-thử)
6. [Cấu trúc thư mục](#cấu-trúc-thư-mục)
7. [Tài liệu](#tài-liệu)
8. [Góp ý](#góp-ý)
9. [Giấy phép](#giấy-phép)
10. [Tác giả](#tác-giả)
11. [Lời cảm ơn](#lời-cảm-ơn)

</details>

## Giới thiệu

Poster được đọc khi người xem đứng cách một đến năm mét và quyết định trong khoảng ba giây có dừng lại hay không. Phần lớn poster đồ án hỏng ở chỗ quá nhiều chữ, quá ít khoảng trắng và không có điểm nhìn chính: trong 55 poster sinh viên đoạt giải ở hội nghị AGU 2015 đến 2019, trung bình mỗi poster có 787 chữ và chỉ 43,6 % có lưới đều (Faulkes, 2023). Khi nhờ AI làm, kết quả thường rơi vào vài bố cục mặc định: dải nền tối chữ vàng, thẻ bo góc giống hệt nhau, dải số to thay cho kết quả.

design-poster giúp:

- sinh viên làm poster đồ án, luận văn, NCKH đúng yêu cầu của khoa và đọc được từ xa;
- người trình bày ở hội nghị rút công trình thành một thông điệp và một hình chính;
- người đang có poster "rối quá", "nhìn như AI làm" biết chính xác lỗi nằm ở đâu và sửa theo hướng nào.

Skill viết bằng tiếng Anh, có phần yêu cầu poster của khoa ở Việt Nam (ĐH KHTN TP.HCM, HUTECH) và nhận yêu cầu bằng tiếng Việt.

> [!NOTE]
> Mẫu và quy định của khoa hay hội nghị luôn thắng các quy tắc trong skill. Skill không tự bịa số liệu: con số nào trên poster cũng phải lấy từ tư liệu thật của bạn.

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Tính năng

### Thiết kế

- Ba phép thử cho mọi lựa chọn: hiểu dự án là gì sau 3 giây, nắm vấn đề, cách làm, kết quả sau 30 giây, thuyết trình theo được trong 3 phút.
- Hỏi brief trước khi dựng: mục đích, người xem, khổ giấy, mẫu của khoa, tư liệu thật.
- Viết một câu thông điệp và toàn bộ chữ trước khi dàn trang, giới hạn 300 đến 500 chữ cho A1, tới 800 chữ cho A0.
- Đề xuất hai ba ý tưởng bằng phác thảo ASCII để bạn chọn trước khi dựng; hình chính lấy từ chính thế giới của dự án và chiếm 40 đến 60 % diện tích.
- Liệt kê các bố cục mặc định khiến poster trông như AI làm để tránh.

### Thông số

- Bảng cỡ chữ theo vai trò và khổ giấy A0, A1, A2 (ví dụ chữ thân 22 đến 28 pt ở A1, tối thiểu 14 đến 16 pt).
- Kích thước khung theo pixel ở 72, 150 và 300 dpi cho A0 đến A3.
- Thông số in: bleed 3 mm, vùng an toàn 5 mm, ảnh 300 dpi, xuất PDF/X-4.

### Mã QR và kiểm tra

- `scripts/qr_svg.py` tạo mã QR tĩnh dạng SVG vector (nhập vào Figma hay Illustrator vẫn sắc nét), rồi giải mã lại để chứng minh mã mở đúng link.
- Danh sách kiểm tra trước khi in: tràn khung, chồng chữ, đường dẫn chú thích cắt qua chữ, số liệu có nguồn, logo là tệp thật.

### Dựng trong Figma

- Ghi chú cách dựng poster qua Figma MCP: khung 1 px = 1 pt, auto-layout cho khối chữ, đo tràn khung bằng số, và các bẫy thường gặp khi resize.

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Cài đặt

### Yêu cầu

- [Claude Code](https://docs.claude.com/en/docs/claude-code/overview).
- Python 3 và `segno` để tạo mã QR; thêm `zxing-cpp` và `numpy` để script tự giải mã kiểm tra (thiếu thì script bỏ qua bước kiểm và báo).
- Figma MCP server nếu muốn Claude dựng poster thẳng trong Figma. Không có thì các quy tắc thiết kế vẫn dùng được với công cụ khác.

### Các bước

1. Trong Claude Code, thêm marketplace của repo này:
   ```bash
   /plugin marketplace add trhlow/design-poster
   ```
2. Cài plugin (gửi riêng, sau lệnh trên):
   ```bash
   /plugin install design-poster@design-poster
   ```
3. Cài thư viện cho script QR:
   ```bash
   pip install segno zxing-cpp numpy
   ```
4. Khởi động lại Claude Code. Gõ `/design-poster:design-poster` thấy skill hiện ra là đã cài xong.

Từ terminal thì dùng `claude plugin marketplace add trhlow/design-poster` và `claude plugin install design-poster@design-poster`.

### Cập nhật

```bash
claude plugin marketplace update design-poster
claude plugin update design-poster@design-poster
```

Sau đó khởi động lại Claude Code.

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Cách dùng

Không cần gõ lệnh: mô tả việc cần làm, Claude thấy khớp mô tả của skill thì tự gọi. Ví dụ:

```text
Làm poster A1 dọc cho đồ án tốt nghiệp của nhóm, khoa yêu cầu có logo trường, GVHD và MSSV.
Ảnh chụp màn hình và kết quả test tải ở thư mục docs/.
```

```text
Poster này nhìn rối và giống AI làm quá, sửa giúp mình.
```

Claude sẽ hỏi những gì còn thiếu trong brief, đưa hai ba phác thảo ý tưởng để bạn chọn, dựng poster, chụp lại toàn bộ để kiểm, rồi báo những gì còn mở (khổ giấy, bản in thử, tư liệu thiếu).

Script QR cũng chạy riêng được:

```bash
python skills/design-poster/scripts/qr_svg.py https://github.com/trhlow/design-poster qr.svg
```

Kết quả đúng:

```text
wrote qr.svg; decodes to https://github.com/trhlow/design-poster
```

Tùy chọn: `--dark #0b2730` đổi màu mô-đun tối, `--ecc l|m|q|h` đổi mức sửa lỗi (mặc định `q`).

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Phát triển và kiểm thử

Cần Python 3, `segno`, `zxing-cpp`, `numpy`, `pyyaml` và Claude Code.

| Kiểm tra | Lệnh | Kết quả (08/12/2026) |
|---|---|---|
| Manifest của plugin | `claude plugin validate --strict .` | đạt |
| Mã QR tạo ra giải mã đúng URL | `python skills/design-poster/scripts/qr_svg.py https://github.com/trhlow/design-poster qr-test.svg` | đạt |
| Frontmatter của SKILL.md là YAML hợp lệ | xem [test.yml](.github/workflows/test.yml) | đạt |

GitHub Actions chạy hai kiểm tra sau trên Ubuntu, Windows và macOS sau mỗi lần push. Quy tắc sửa repo và cách phát hành bản mới ở [AGENTS.md](AGENTS.md).

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Cấu trúc thư mục

```
├── .claude-plugin/          plugin.json, marketplace.json cho Claude Code
├── .github/workflows/       kiểm thử tự động trên ba hệ điều hành
├── skills/design-poster/
│   ├── SKILL.md             quy trình 8 bước, từ brief tới in
│   ├── references/          nghiên cứu, khổ giấy và cỡ chữ, cách dựng trong Figma
│   └── scripts/qr_svg.py    tạo QR SVG và kiểm tra giải mã
├── AGENTS.md                quy tắc khi sửa repo
└── LICENSE
```

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Tài liệu

| Tài liệu | Tệp |
|---|---|
| Quy trình thiết kế, quy tắc chữ, màu, hình, logo, QR, kiểm tra và in | [SKILL.md](skills/design-poster/SKILL.md) |
| Nghiên cứu về poster, điểm chung của các hướng dẫn đại học, yêu cầu của khoa ở Việt Nam, nguồn | [research.md](skills/design-poster/references/research.md) |
| Khổ giấy, cỡ chữ theo khổ, kích thước QR, thông số tệp in | [print-and-sizes.md](skills/design-poster/references/print-and-sizes.md) |
| Dựng poster qua Figma MCP và các bẫy thường gặp | [figma-build.md](skills/design-poster/references/figma-build.md) |

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Góp ý

Repo nhận đóng góp. Thấy lỗi, hoặc muốn bổ sung yêu cầu poster của trường bạn, thì mở [issue](https://github.com/trhlow/design-poster/issues) kèm văn bản gốc của quy định. Muốn sửa trực tiếp: fork, tạo nhánh, đọc [AGENTS.md](AGENTS.md), chạy các lệnh ở mục [Phát triển và kiểm thử](#phát-triển-và-kiểm-thử), rồi mở pull request. Sửa nội dung trong `skills/` thì tăng `version` trong `.claude-plugin/plugin.json`.

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Giấy phép

Phát hành theo [giấy phép MIT](LICENSE). Các hướng dẫn và bài nghiên cứu trích trong `research.md` thuộc về tác giả của chúng; repo chỉ tóm tắt và ghi nguồn.

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Tác giả

**Trần Hoàng Long**

- GitHub: [@trhlow](https://github.com/trhlow)

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>

## Lời cảm ơn

- [Colin Purrington, "Designing conference posters"](https://colinpurrington.com/tips/poster-design/): phần lớn quy tắc về số chữ, khoảng trắng và biểu đồ.
- [MIT AeroAstro CommLab, "Research Posters"](https://mitcommlab.mit.edu/aeroastro/commkit/research-posters/): tiêu đề nói kết luận, hình chính làm điểm neo, phép thử 20 đến 30 giây.
- [Better Posters](https://betterposters.blogspot.com/) và Faulkes (2023): các lỗi lặp lại trên poster thật.
- [segno](https://github.com/heuer/segno) và [zxing-cpp](https://github.com/zxing-cpp/zxing-cpp): tạo và giải mã mã QR.
- [Best-README-Template](https://github.com/othneildrew/Best-README-Template): bố cục của README này.

<p align="right">(<a href="#readme-top">về đầu trang</a>)</p>
