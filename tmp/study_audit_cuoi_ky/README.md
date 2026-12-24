# Dữ liệu tạm đọc và đối chiếu nguồn cuối kỳ

Đã trích xuất 291 trang từ hai PDF T4 và T5 ngày 18/12/2026. Trang được đánh số từ 1 theo thứ tự trong PDF. Nguồn và phạm vi chi tiết được ghi ở [hồ sơ nguồn cuối kỳ](../../memory/nguon-va-pham-vi-cuoi-ky.md).

- `extract_sources.py` đọc đúng hai PDF T4/T5 đã có trong thư mục `Lý thuyết/`, ghi văn bản và kiểm kê theo trang. Sử dụng Python có pypdf.
- `manifest.json` lưu đường dẫn tương đối từ gốc NMMMT, SHA256, số trang, số ký tự, số ảnh nhúng và vị trí bản trích xuất.
- [T4.txt](T4.txt) gồm 172 trang. [T5.txt](T5.txt) gồm 119 trang. Tìm mốc `===== PDF PAGE n =====` rồi đọc đúng đoạn cần dùng.
- [ch4_analysis.md](ch4_analysis.md) và [ch5_analysis.md](ch5_analysis.md) ghi đối chiếu nội dung, mục tiêu học theo chặng và lưu ý từ nguồn.
- `visuals/` chứa ảnh render của T4 tr. 28, 51, 93, 98 và T5 tr. 16, 76, 83, 88 cùng hai ảnh ghép để xem nhanh.

Tất cả trang đều trích được văn bản. T5 tr. 76 và 88 có ít hơn 100 ký tự, chủ yếu trình bày sơ đồ, đã đối chiếu hình. Công thức, đồ thị, địa chỉ và mũi tên có thể bị sai thứ tự trong bản trích xuất. Khi giảng hoặc chữa bài cần đọc đúng hình trước khi dùng dữ kiện đó. Chạy lại script khi nguồn thay đổi hoặc thiếu bản trích xuất.

Rà chéo ngày 18/12/2026 xác nhận bản trích xuất khớp nội dung và số liệu kiểm kê từng trang PDF, SHA256 hai nguồn khớp bản nhận ban đầu. Hai subagent đã đối chiếu chéo 29 chặng, bổ sung mục tiêu tự kiểm về WFQ, CSMA/CD và các điểm đọc slide dễ nhầm trong hai bản phân tích.

## PDF LMS bổ sung ngày 21/12/2026

- `extract_lms_sources.py` dùng lại hàm trích PDF của `extract_sources.py`, lưu [lms_manifest.json](lms_manifest.json) với đường dẫn, SHA-256, trang và vị trí trích xuất. Bản `LMS5_4B` (LAN2) trùng hoàn toàn `LMS5_4`, chỉ trích một lần. Có 102 trang khác nhau trong 7 PDF riêng biệt (8 file PDF kể cả bản trùng).
- [LMS4_SUBNET.txt](LMS4_SUBNET.txt) (14 trang) và [LMS4_SUBNET_BT.txt](LMS4_SUBNET_BT.txt) (12 trang) bổ sung classful và bài tập mượn bit. Hình tr. 5, 8, 10, 12–14 và ví dụ/bài tập đã render trong `lms_visuals/`. Các trang mục lục chung là tr. 2 của mỗi PDF.
- [LMS5_1.txt](LMS5_1.txt) (9 tr.), [LMS5_2.txt](LMS5_2.txt) (6 tr.), [LMS5_3.txt](LMS5_3.txt) (19 tr.), [LMS5_4.txt](LMS5_4.txt) (33 tr.), [LMS5_5.txt](LMS5_5.txt) (9 tr.) là năm bộ LMS Ch5. `lms_visuals/` có các trang công thức checksum/ALOHA/CSMA, tóm tắt đa truy cập, frame Ethernet/VLAN và ví dụ DNS.
- Một số PDF có cảnh báo xref khi trích bằng pypdf; đủ số trang và có lớp văn bản, đã kiểm hình gốc ở các trang cần công thức/bảng. Dẫn theo **trang vật lý trong PDF** (số in trên slide có thể khác). So sánh phạm vi bằng tài liệu LMS và sơ đồ, giữ nguyên phân loại đề gốc. Mã nguồn, trang và quyết định phạm vi ở [hồ sơ nguồn](../../memory/nguon-va-pham-vi-cuoi-ky.md) và [thứ tự học](<../../output/Cuối kỳ/THU_TU_HOC_CUOI_KY.md>).

## Đề CK05 và giới hạn ôn tập (24/12/2026)

`CK-ThamKhao.pdf` (CK05, 5 trang ảnh, 40 câu) và ảnh giới hạn IT005 nằm trong `Cuối kỳ/`. Đọc trực tiếp từ hình, chưa tạo bản trích xuất hay JSON riêng. Phạm vi và phân loại câu ghi tại [hồ sơ nguồn](../../memory/nguon-va-pham-vi-cuoi-ky.md#phân-loại-đề-ck05); không gộp vào số liệu 161 lượt bên dưới.

## Bốn PDF đề tham chiếu cuối kỳ

- `extract_exam_sources.py`: trích đúng các trang câu hỏi đã kiểm của CK01–CK04. CK01/CK03 có lớp văn bản; CK02/CK04 là bản scan. `exam_manifest.json` lưu đường dẫn, SHA256, số trang và phạm vi trang câu hỏi.
- `CK01.txt`, `CK03.txt` lưu lớp văn bản phần câu hỏi. Màu đáp án ghi trong bản CK03 không tham gia phân loại.
- `exam_visuals/` chứa 28 ảnh trang câu hỏi và 4 ảnh ghép; xem hình gốc cho bảng MAC/NAT, đồ thị, dữ kiện bit và số liệu scan.
- [CK01_questions.json](CK01_questions.json), [CK02_questions.json](CK02_questions.json), [CK03_questions.json](CK03_questions.json), [CK04_questions.json](CK04_questions.json) lưu vị trí, nhãn in, trang, chương chính, bước chính, chủ đề, thông tin giao thoa và chỗ cần làm rõ của từng lượt câu.
- [question_classification.json](question_classification.json) tổng hợp đủ 161 lượt, 125 lượt Ch4–5 và 36 lượt Ch1–3, đã rà chéo theo nguồn. [exam_overlap.md](exam_overlap.md) lưu các câu trùng rõ và biến thể.

Bốn tài liệu được chấp nhận làm nguồn tham chiếu chưa xác minh năm/độ chính thức. Các lượt lặp vẫn được giữ trong thống kê. Khi có thêm đề, kiểm kê và phân loại riêng theo quy tắc nguồn, không dùng câu đánh dấu đáp án làm căn cứ.

Kết quả sử dụng để học là [thứ tự học cuối kỳ](<../../output/Cuối kỳ/THU_TU_HOC_CUOI_KY.md>) và [kế hoạch theo đề tham chiếu](<../../output/Cuối kỳ/KE_HOACH_ON_CUOI_KY.md>). Tiến độ cập nhật ở [memory.md](../../memory.md), kết quả chi tiết ở nhật ký chương tương ứng.
