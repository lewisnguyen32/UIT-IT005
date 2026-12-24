# Chương 5 — nhật ký học và kết quả tự kiểm

[Mốc hiện tại](../memory.md) · [Nguồn T5](nguon-va-pham-vi-cuoi-ky.md)

## Bước 17 — 23/12/2026

- LMS5_1 tr. 4–9 (đối chiếu T5 tr. 5–10): đã giảng tổng quan tầng liên kết (node, link, frame, chuyển datagram giữa hai nút liền kề vật lý; mỗi chặng có thể dùng giao thức liên kết khác nhau), các dịch vụ (framing/MAC, truy cập kênh, truyền tin cậy theo liên kết, kiểm soát lưu lượng, phát hiện/sửa lỗi, half-duplex vs full-duplex), và triển khai trong NIC (đóng gói ở bên gửi, kiểm tra lỗi và tách datagram lên tầng Network ở bên nhận).
- 6 câu tự kiểm (5 trắc nghiệm gồm 1 câu nguồn đề `CK03 C38` tr. 6 + 4 tự soạn, và 1 câu ngắn tự soạn):
  1. (`CK03 C38`, tr. 6) Phương thức cả hai bên đồng thời gửi dữ liệu đi (Full-duplex / Half-duplex / Simplex).
  2. (Tự soạn) Đơn vị dữ liệu và nhiệm vụ chính của tầng liên kết.
  3. (Tự soạn) Datagram đi qua nhiều chặng liên kết (Wi-Fi → Ethernet/ISP) có dùng chung hay khác giao thức tầng 2.
  4. (Tự soạn) Phân biệt phát hiện lỗi và sửa lỗi ở tầng liên kết.
  5. (Tự soạn) Nơi triển khai tầng liên kết (NIC) và xử lý ở bên nhận.
  6. (Tự soạn – ngắn) Vì sao truyền tin cậy tầng liên kết hay dùng trên liên kết không dây mà hiếm dùng trên có dây?
- Kết quả (23/12/2026): **6/6 đúng hoàn toàn** (`1A, 2C, 3B, 4B, 5B`; C6 giải thích đúng Wi-Fi/không dây có tỷ lệ lỗi cao hơn rất nhiều so với có dây).
- Tiến độ chính Ch5 đạt **1/13 (7,69%)**; không còn câu đang chờ ở bước 17.

## Bước 18 — 23/12/2026

- LMS5_2 tr. 2–4 (đối chiếu T5 tr. 12–14): đã giảng nguyên lý D/EDC (không đảm bảo 100%, EDC lớn giúp phát hiện/sửa tốt hơn); kiểm tra chẵn lẻ Parity chẵn 1 chiều (phát hiện lỗi bit đơn / số bit đảo lẻ, sót số bit đảo chẵn) và 2 chiều (phát hiện và sửa 1 bit lỗi qua giao điểm hàng–cột sai chẵn lẻ); Internet checksum (khối 16 bit, cộng vòng bit nhớ và lấy bù 1; khớp không đảm bảo 100% không có lỗi).
- 6 câu tự kiểm (4 câu trắc nghiệm nguồn đề + 2 câu tự soạn ngắn) đã trả lời và chữa (23/12/2026):
  1. (`CK02 C2`, tr. 1) Tầng OSI có cơ chế phát hiện và sửa lỗi khi dữ liệu nhận bị sai.
  2. (`CK01 C21`, tr. 4) Kỹ thuật phát hiện và sửa lỗi một bit đơn.
  3. (`CK02 C40`, tr. 8) Tìm vị trí bit lỗi trong ma trận parity 2 chiều 3×5.
  4. (`CK01 C6`, tr. 2) Tìm vị trí bit lỗi trong ma trận parity 2 chiều 10 bytes (5×16).
  5. (Tự soạn) Tính bit parity chẵn 1 chiều cho `1011001` và xét trường hợp đảo đúng 2 bit.
  6. (Tự soạn) Tính checksum (cộng bù 1 có cộng vòng) cho hai khối 4-bit `1101` và `0110`.
- Kết quả: **6/6 đúng hoàn toàn** (`1C, 2C, 3B, 4B`; C5 đúng `0` và không phát hiện; C6 đúng `1011`).
- Tiến độ chính Ch5 đạt **2/13 (15,38%)**; không còn câu đang chờ ở bước 18.

## Bước 19 — 23/12/2026

- LMS5_2 tr. 5–6 (đối chiếu T5 tr. 15–16, hình `T5_p016.png`): đã giảng CRC (D, bộ sinh G dài r+1 bit, phần dư R dài r bit = độ dài G − 1, công thức $R = \text{remainder}[D \cdot 2^r / G]$, chia nhị phân modulo-2 bằng XOR không nhớ, giữ đủ r bit gồm số 0 đầu; bên nhận chia `<D, R>` cho G kiểm tra dư 0; phát hiện mọi lỗi cụm ngắn hơn độ dài G, không tự sửa lỗi; cảnh báo bẫy đề đặt độ dài G là r). Ví dụ gốc `D = 101110`, `G = 1001` → `R = 011`, gửi `101110011`.
- 5 câu tự kiểm (4 câu trắc nghiệm nguồn đề + 1 câu tính tự soạn):
  1. (`CK02 C34`, tr. 7) `G = 1001`, `D = 10011101` → tìm `R`.
  2. (`CK01 C36`, tr. 7) `G = 10011`, chọn chuỗi dữ liệu bên nhận qua kiểm tra CRC (không lỗi).
  3. (`CK04 C25`, tr. 4) `D = 10110011110011`, `G = 10001001` (gồm r bit) → phát hiện tất cả lỗi có chiều dài bé hơn bao nhiêu?
  4. (`CK04 C26`, tr. 5) Công thức tính mã CRC `R` với dữ kiện câu 3.
  5. (Tự soạn) `D = 11010`, `G = 1011` → tính `R` và chuỗi gửi `<D, R>`.
- Kết quả (23/12/2026): **4/5 đúng** (`1D, 2B, 3B` đúng; C4 sửa sang `4D` vẫn sai, đúng là `4A` $D \cdot 2^{r-1}/G$ vì đề `CK04` đặt `G` dài `r` bit; **C5 đúng hoàn toàn** `R = 010`, `<D, R> = 11010010`).
- Tiến độ chính Ch5 đạt **3/13 (23,08%)**; không còn câu đang chờ ở bước 19.

## Bước 20 — 23/12/2026

- **Cập nhật 24/12/2026: người học xác nhận chưa học bước 20.** Bài soạn ngày 23/12 không tính là đã học; khi tiếp tục thì giảng từ đầu.
- Nội dung cần giảng, LMS5_3 tr. 2–6, 19 (đối chiếu T5 tr. 18–23, 39): liên kết điểm–điểm vs quảng bá (dùng chung), khái niệm xung đột (collision) và giao thức đa truy cập (MAC — phân biệt với địa chỉ MAC); 3 nhóm lớn (phân hoạch kênh, truy cập ngẫu nhiên, truyền luân phiên); phân hoạch kênh TDMA (khe thời gian), FDMA (dải tần số) và nhận diện CDMA (Code Division Multiple Access); ưu/nhược điểm (công bằng, không xung đột khi tải cao; lãng phí khe/tần số nhàn rỗi khi tải thấp, 1 nút chỉ được `1/N` kênh).
- Đã soạn sẵn 6 câu tự kiểm (5 trắc nghiệm gồm 1 câu nguồn đề `CK03 C24` tr. 4 + 4 tự soạn, và 1 câu ngắn tự soạn), **chưa trả lời/chữa**, dùng sau khi giảng:
  1. (`CK03 C24`, tr. 4) `CDMA` là viết tắt của cụm từ nào.
  2. (Tự soạn) Hiện tượng hai hoặc nhiều nút truyền đồng thời trên kênh broadcast gây chồng lấn tín hiệu.
  3. (Tự soạn) Ba nhóm lớn của giao thức đa truy cập (MAC).
  4. (Tự soạn) Trong LAN 6 trạm dùng TDMA, chỉ trạm 1, 3, 4 gửi thì khe của 2, 5, 6 xử lý thế nào.
  5. (Tự soạn) Giao thức chia kênh thành các dải tần số cố định (FDMA).
  6. (Tự soạn – ngắn) Vì sao TDMA/FDMA không hiệu quả khi tải thấp (chỉ 1 nút cần truyền)?
- Tiến độ chính Ch5 giữ **3/13 (23,08%)** do bước 20 chưa học; học, tự kiểm và chữa xong rồi sang **bước 21 (ALOHA)**.
