# Dữ liệu tạm đọc và đối chiếu nguồn cuối kỳ

Đã trích xuất 291 trang từ hai PDF T4 và T5 ngày 18/12/2026. Trang được đánh số từ 1 theo thứ tự trong PDF. Nguồn và phạm vi chi tiết được ghi ở [hồ sơ nguồn cuối kỳ](../../memory/nguon-va-pham-vi-cuoi-ky.md).

- `extract_sources.py` đọc đúng hai PDF T4/T5 đã có trong thư mục `Lý thuyết/`, ghi văn bản và kiểm kê theo trang. Sử dụng Python có pypdf.
- `manifest.json` lưu đường dẫn tương đối từ gốc NMMMT, SHA256, số trang, số ký tự, số ảnh nhúng và vị trí bản trích xuất.
- [T4.txt](T4.txt) gồm 172 trang. [T5.txt](T5.txt) gồm 119 trang. Tìm mốc `===== PDF PAGE n =====` rồi đọc đúng đoạn cần dùng.
- [ch4_analysis.md](ch4_analysis.md) và [ch5_analysis.md](ch5_analysis.md) ghi đối chiếu nội dung, mục tiêu học theo chặng và lưu ý từ nguồn.
- `visuals/` chứa ảnh render của T4 tr. 28, 51, 93, 98 và T5 tr. 16, 76, 83, 88 cùng hai ảnh ghép để xem nhanh.

Tất cả trang đều trích được văn bản. T5 tr. 76 và 88 có ít hơn 100 ký tự, chủ yếu trình bày sơ đồ, đã đối chiếu hình. Công thức, đồ thị, địa chỉ và mũi tên có thể bị sai thứ tự trong bản trích xuất. Khi giảng hoặc chữa bài cần đọc đúng hình trước khi dùng dữ kiện đó. Chạy lại script khi nguồn thay đổi hoặc thiếu bản trích xuất.

Rà chéo ngày 18/12/2026 xác nhận bản trích xuất khớp nội dung và số liệu kiểm kê từng trang PDF, SHA256 hai nguồn khớp bản nhận ban đầu. Hai subagent đã đối chiếu chéo 29 chặng, bổ sung mục tiêu tự kiểm về WFQ, CSMA/CD và các điểm đọc slide dễ nhầm trong hai bản phân tích.

Chưa có đề cuối kỳ được cung cấp. Chưa có thống kê câu hỏi, bộ phân loại hay tần suất theo chủ đề cuối kỳ. Khi có đề đã chọn, kiểm kê và phân loại riêng trong thư mục này theo quy tắc nguồn.

Kết quả sử dụng để học là [thứ tự học cuối kỳ](<../../output/Cuối kỳ/THU_TU_HOC_CUOI_KY.md>). Tiến độ cập nhật ở [memory.md](../../memory.md), kết quả chi tiết ở nhật ký chương tương ứng.
