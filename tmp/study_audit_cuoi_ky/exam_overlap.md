# Câu trùng và biến thể đã đối chiếu

So sánh theo câu dẫn, dữ kiện và yêu cầu cần làm. Cùng chủ đề hoặc cùng sơ đồ với dữ kiện khác được ghi là biến thể. Thống kê chính theo 161 lượt xuất hiện, kể cả câu lặp. Các mã CK dùng vị trí câu xuất hiện; CK01 vị trí 20 in nhầm nhãn Câu 40.

## 1. Trùng câu dẫn và dữ kiện trong bốn PDF cuối kỳ

| Nhóm | Câu | Căn cứ đối chiếu |
|---|---|---|
| Subnet lớp C | CK01 C22 tr. 4 / CK04 C8 tr. 2 | Cùng hỏi số subnet và số host với mask 255.255.255.192; vị trí và một phương án có điều chỉnh. |
| Thiết bị và broadcast | CK03 C7 tr. 2 / CK03 C17 tr. 3 | Cùng câu hỏi thiết bị nối mạng, kiểm soát broadcast và cùng nhóm lựa chọn. |
| Broadcast kiểu classful | CK03 C15 tr. 3 / CK03 C33 tr. 5 | Cùng câu hỏi địa chỉ broadcast lớp B và nhóm lựa chọn, thứ tự khác nhau. |

Ba nhóm trùng rõ trên gồm sáu lượt, trong đó hai cặp lặp nội bộ CK03. Không lấy phép trừ ba lượt này làm số câu độc lập của tập tài liệu vì còn có các biến thể cùng đề.

## 2. Các biến thể nổi bật giữa các đề

| Câu | Nội dung giống nhau và chỗ khác cần lưu ý |
|---|---|
| CK01 C1 / CK04 C32 | Cùng 217.65.82.153 và mask 255.255.255.248; một câu hỏi cùng subnet, câu kia hỏi **không** cùng subnet. |
| CK01 C5 / CK04 C12 | Bảng bốn dòng longest-prefix cùng cấu trúc; địa chỉ đích khác. |
| CK01 C18 / CK04 C9 | Cùng server NAT, cặp port ngoài và câu hỏi gói trả về số 1; bảng ánh xạ LAN khác, CK04 còn mâu thuẫn giữa bảng và câu dẫn. |
| CK01 C12 / CK02 C15 | Nội dung thông tin DHCP cấp, một câu hỏi thông tin có thể cấp, câu kia hỏi phương án không được cấp. |
| CK01 C32–34 / CK02 C23–25 | Dạng bài Dijkstra gồm khởi tạo, cây chi phí thấp nhất, bảng chuyển tiếp; đọc đồ thị riêng của từng đề. |
| CK02 C6 / CK03 C30 | Hỏi thuật toán định tuyến RIP, CK02 ghép thêm OSPF. |
| CK02 C32–33 / CK04 C29–30 | Mảnh IP thứ ba có offset 370, MF=0, header 20 byte; total length khác (1240/1260), hỏi MTU và payload gốc. Cần nêu giả thiết về hai mảnh đầu. |
| CK01 C37–39 / CK04 C33–34 | Sơ đồ mạng tương tự với nhiều host, switch, router; địa chỉ và vị trí được hỏi khác. |
| CK02 C37–38 / CK04 C39–40 | Sơ đồ hai LAN qua router với địa chỉ giống nhau, hỏi các trường hoặc chiều truyền khác. |

Các câu về bảng MAC, đồ thị định tuyến, TCP Reno và kiểm lỗi xuất hiện nhiều dạng. Dùng từng bộ dữ kiện từ hình gốc thay vì ghi nhớ phương án của câu tương tự.

## 3. So với năm PDF giữa kỳ đã chọn

Đã đối chiếu phần câu hỏi với bản đọc năm PDF E01/E02/E03/E08/E10 ở hồ sơ giữa kỳ (172 lượt riêng). Có **2 lượt câu cuối kỳ trùng rõ đề dẫn và dữ kiện** dưới đây; hai nguồn giữa kỳ tương ứng E08/E10 đã khớp SHA256 manifest.

| Câu cuối kỳ | Câu giữa kỳ | Đối chiếu |
|---|---|---|
| CK01 C23 tr. 4 | E08 C39 tr. 4 | Cùng hỏi kỹ thuật phát hiện lỗi gói tin, cùng bộ checksum/Seq/ACK/timer, đảo thứ tự lựa chọn. |
| CK02 C36 tr. 7 | E10 C36 tr. 4 | Cùng tình huống Alice truy cập web bốn lần, mã 200, 304, 404, 502 và cùng yêu cầu xác định số lần xem thành công. |

Ví dụ biến thể kiến thức cũ: CK03 C29 so với E08 C16/E10 C28 (chức năng FTP); CK02 C11 so với E03 C27 (TCP flow control); CK02 C9 so với E03 C14 (cookie). Các dạng này được dùng khi ôn lại, không cộng vào số lượt trùng rõ. E02/E03 có SHA256 khác bản kiểm kê ban đầu; khi dùng cụ thể phải đối chiếu trang câu hỏi nguồn hiện có.

Kết luận 2 lượt là số câu trùng rõ đã xác nhận từ các bản đọc hiện có. Văn bản OCR cũ có thể không giữ đủ chữ/sơ đồ để xác nhận các trường hợp khác. Thống kê kiến thức thuộc Ch1–3 của cuối kỳ có 36 lượt, bao gồm phần chưa học trong phạm vi giữa kỳ cũ.
