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

- **Cập nhật 24/12/2026: người học xác nhận chưa học bước 20.** Bài soạn ngày 23/12 không tính là đã học. Đã giảng từ đầu ngày 24/12 và giao 6 câu tự kiểm dưới đây, người học đã trả lời đủ, **đúng 6/6, đã chữa 24/12** (câu 4 đúng nhưng chưa chắc: khe TDMA của trạm không gửi bị bỏ trống; ôn nhanh lại khi cần).
- Nội dung cần giảng, LMS5_3 tr. 2–6, 19 (đối chiếu T5 tr. 18–23, 39): liên kết điểm–điểm vs quảng bá (dùng chung), khái niệm xung đột (collision) và giao thức đa truy cập (MAC — phân biệt với địa chỉ MAC); 3 nhóm lớn (phân hoạch kênh, truy cập ngẫu nhiên, truyền luân phiên); phân hoạch kênh TDMA (khe thời gian), FDMA (dải tần số) và nhận diện CDMA (Code Division Multiple Access); ưu/nhược điểm (công bằng, không xung đột khi tải cao; lãng phí khe/tần số nhàn rỗi khi tải thấp, 1 nút chỉ được `1/N` kênh).
- Đã soạn sẵn 6 câu tự kiểm (5 trắc nghiệm gồm 1 câu nguồn đề `CK03 C24` tr. 4 + 4 tự soạn, và 1 câu ngắn tự soạn), đã trả lời và chữa:
  1. (`CK03 C24`, tr. 4) `CDMA` là viết tắt của cụm từ nào.
  2. (Tự soạn) Hiện tượng hai hoặc nhiều nút truyền đồng thời trên kênh broadcast gây chồng lấn tín hiệu.
  3. (Tự soạn) Ba nhóm lớn của giao thức đa truy cập (MAC).
  4. (Tự soạn) Trong LAN 6 trạm dùng TDMA, chỉ trạm 1, 3, 4 gửi thì khe của 2, 5, 6 xử lý thế nào.
  5. (Tự soạn) Giao thức chia kênh thành các dải tần số cố định (FDMA).
  6. (Tự soạn – ngắn) Vì sao TDMA/FDMA không hiệu quả khi tải thấp (chỉ 1 nút cần truyền)?
- Tiến độ chính Ch5 đạt **4/13 (30,77%)**; không còn câu đang chờ. Bài tiếp: **bước 21 (ALOHA)**.

## Bước 21 — 24/12/2026

- Đã giảng từ đầu (LMS5_3 tr. 7–10, 19; T5 tr. 24–28): truy cập ngẫu nhiên, Slotted ALOHA (giả định, hoạt động, S/C/E, `p(1-p)^(N-1)`, `Np(1-p)^(N-1)`, tối đa 37%), Pure ALOHA (gửi ngay, khoảng dễ xung đột `[t0-1, t0+1]`, tối đa 18%). Không suy diễn công thức Pure ALOHA\*.
- Đã giao 7 câu tự kiểm, **đang chờ trả lời**:
  1. (`CK04 C6`, tr. 2) Đặc điểm làm Pure ALOHA kém hiệu quả hơn Slotted ALOHA: A. Không đồng bộ thời gian giữa các nút; B. Truyền ngay khi có thể mà không kiểm tra đường truyền; C. Chỉ gửi 1 gói trong mỗi frame-time; D. Không kiểm tra đường truyền trước khi truyền.
  2. (Tự soạn) Slotted ALOHA, frame mới đến giữa slot 5 thì truyền khi nào.
  3. (Tự soạn) Slot 1: X,Y; 2: X; 3: trống; 4: Y,Z; 5: Y; 6: trống; 7: Z; 8: trống. Ghi S/C/E và tính tỷ lệ slot thành công.
  4. (Tự soạn) `N = 4`, `p = 0,25`: xác suất một nút cụ thể thành công và xác suất slot thành công.
  5. (Tự soạn) Pure ALOHA, frame dài 1 ms gửi lúc 5 ms; frame khác bắt đầu lúc 3,8; 4,3; 5,6; 6,2 ms, frame nào gây xung đột.
  6. (Tự soạn) Kênh 10 Mbps, 5 nút, chỉ 1 nút gửi liên tục: tốc độ với TDMA và Slotted ALOHA.
  7. (Tự soạn – ngắn) Vì sao sau xung đột phải truyền lại với xác suất `p` thay vì truyền lại ngay ở slot kế tiếp.
- Tiến độ chính Ch5 giữ **4/13 (30,77%)** đến khi trả lời và chữa xong; sau đó sang **bước 22 (CSMA, CSMA/CD)**.
- **Cập nhật phạm vi 24/12/2026** theo [giới hạn được thầy cô xác nhận](nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận): mục 5.3 chỉ cần phân biệt các loại, không cần chi tiết, tập trung CSMA/CD và CSMA/CA. Câu 1, 2, 7 là phần chính; câu 3–6 (tính toán chi tiết) tùy chọn, bước 21 tính xong khi đã trả lời và chữa phần chính. Bước 29 chuyển sang `*` nên tiến độ Ch5 tính lại là **4/12 (33,33%)**; các mốc `/13` ở trên giữ làm lịch sử.
- **Kết quả 24/12/2026** (sau khi giảng lại ngắn gọn): đã trả lời và chữa phần chính, **chưa câu nào chắc**. Câu 1: phân vân C/A, đáp án chữa là A. Câu 2: trả lời slot 4, sai; đúng là đầu slot 6. Câu 7: nêu công thức `p(1-p)^(N-1)`, đúng công thức nhưng chưa nêu lý do (gửi lại ngay thì chắc chắn lại đụng nhau; chọn ngẫu nhiên để lệch nhau). Câu 3–6 tùy chọn, chưa làm. Đã giao 2 câu kiểm lại, chờ trả lời: (a) frame đến giữa slot 8, Slotted gửi khi nào, Pure gửi khi nào; (b) A, B vừa đụng nhau, cả hai dùng `p = 1` thì slot sau ra sao. Bước 21 tính xong theo quy ước, Ch5 **5/12 (41,67%)**; chưa thành thạo, cần ôn lại.
- **Kiểm lại 24/12/2026:** (a) đúng thời điểm gửi (Slotted đầu slot 9, Pure gửi ngay), chữa ý “gửi ngay thì bị xung đột”: chỉ xung đột nếu có frame khác chồng thời gian; (b) đúng, `p = 1` thì chắc chắn đụng lại. Đã hiểu ý chính, còn ôn nhanh lại câu CK04 C6.

## Bước 22 — 24/12/2026

- Đã giảng (LMS5_3 tr. 11–15, 19; T5 tr. 29–33, 39): CSMA nghe trước khi gửi, vẫn xung đột do trễ lan truyền; CSMA/CD phát hiện, hủy, jam, backoff `K` từ `{0..2^m-1}`, đợi `K × 512` bit time; hiệu suất `1/(1+5tprop/ttrans)`. **Bổ sung ngoài PDF môn học:** cơ chế CSMA/CA (DIFS, backoff, SIFS, ACK, RTS/CTS) theo slide Kurose–Ross chương 6, tr. 6-19 đến 6-22, bản lưu tại trang Đại học Utah.
- Đã giao 6 câu tự kiểm, **đang chờ trả lời**:
  1. (`CK02 C4`, tr. 2) Sắp thứ tự 6 bước CSMA/CD.
  2. (`CK01 C24`, tr. 4–5) Sau khi phát hiện đụng độ, NIC làm gì để tránh truyền lại đồng thời.
  3. (Tự soạn) Hai nút đều nghe kênh rỗi rồi mới gửi, vì sao vẫn xung đột.
  4. (Tự soạn) Sau xung đột thứ 3: tập giá trị `K`; nếu `K = 4`, mạng 10 Mbps thì đợi bao lâu.
  5. (Tự soạn) Ethernet và Wi-Fi dùng loại nào; vì sao Wi-Fi không dùng CSMA/CD.
  6. (Tự soạn) Trong CSMA/CA, bên gửi biết frame đã đến nơi nhờ gì; không nhận được thì làm gì.
- **26/12/2026:** người học báo chưa học bài giảng 24/12, đã giảng lại từ đầu, kỹ hơn, cùng nguồn. Giữ 6 câu trên, thêm câu 7 (tự soạn): `tprop = 0,1 ms`, `ttrans = 2 ms`, tính hiệu suất CSMA/CD; nếu cáp dài hơn thì hiệu suất tăng hay giảm. 
- **Kết quả 26/12/2026:** trả lời đủ 7 câu, đã chữa. Đúng câu 1 (D), 2 (C), 4 (K từ 0 đến 7; 204,8 µs), 5, 7 (80%, cáp dài hơn thì giảm). Câu 3 đúng hướng, bổ sung ý B nghe thấy rỗi vì tín hiệu của A **chưa tới** B. Câu 6 đúng ý ACK nhưng tự báo không nhớ rõ, bổ sung ý tăng khoảng chờ ngẫu nhiên rồi mới thử lại. Cần ôn nhanh: vai trò ACK trong CSMA/CA.
- Bước 22 hoàn thành, Ch5 đạt **6/12 (50%)**; không còn câu đang chờ. Bài tiếp: **bước 23 (taking turns, polling/token)**.

## Bước 23 — 26/12/2026

- Đã giảng ở mức phân biệt (LMS5_3 tr. 16–19; T5 tr. 34–36, 39): vì sao cần luân phiên, polling (nút điều khiển mời), token passing (chuyền token), chi phí/độ trễ/điểm lỗi duy nhất, bảng so sánh ba họ MAC. DOCSIS\* không giảng.
- Đã giao 6 câu tự kiểm, **đang chờ trả lời**:
  1. (`CK02 C7`, tr. 2) Công nghệ mạng LAN dùng giao thức nào để xử lý đa truy cập.
  2. (`CK03 C2`, câu gán bước 22, dùng để phân biệt) Công nghệ LAN nào sử dụng CSMA/CD.
  3. (Tự soạn) Xếp TDMA, Slotted ALOHA, polling, FDMA, CSMA/CA, token passing vào ba họ.
  4. (Tự soạn) Polling và token passing: ai quyết định lượt gửi, điểm lỗi duy nhất của mỗi loại.
  5. (Tự soạn) Token đến một nút không có dữ liệu gửi thì nút làm gì; vì sao luân phiên không có xung đột.
  6. (Tự soạn) 10 nút, kênh 10 Mbps, chỉ 1 nút có dữ liệu: so sánh TDMA, CSMA/CD, token passing; khi cả 10 nút cùng gửi nhiều thì họ nào gặp nhiều xung đột.
- **Kết quả 26/12/2026:** trả lời đủ 6 câu, đã chữa. Đúng câu 1 (C), 2 (A), 3, 6b; câu 6a đúng TDMA 1 Mbps và CSMA/CD tốt hơn. Câu 4 đúng điểm lỗi duy nhất, chưa nêu khi nào được gửi. Câu 5 đúng ý chuyền token tiếp, chưa rõ vì sao không xung đột (mỗi lúc chỉ một máy có lượt). Câu 6a chưa rõ token passing (tốt hơn TDMA, gần 10 Mbps trừ chi phí token). Cần ôn nhanh hai ý chưa rõ này.
- Bước 23 hoàn thành, Ch5 đạt **7/12 (58,33%)**; không còn câu đang chờ. Bài tiếp: **bước 24**.

## Bước 24 — 26/12/2026

- Đã giảng (LMS5_4 tr. 2–7; T5 tr. 41–47; sơ đồ Ch5): so sánh IP/MAC, MAC 48 bit hệ 16, 24 bit nhà sản xuất + 24 bit ID, MAC broadcast, bảng ARP `<IP; MAC; TTL>`, ARP request (broadcast) và reply (gửi riêng cho bên hỏi), ví dụ A→B cùng subnet. Lưu ý LMS5_4 tr. 6 ghi IP/MAC của B là “đích” trong khi đó là địa chỉ của máy trả lời, frame reply gửi tới MAC của A. Chưa giảng trường hợp qua router (bước 25).
- Đã giao 8 câu tự kiểm, **đang chờ trả lời**:
  1. (`CK01 C3`, tr. 1) Giao thức ARP dùng để làm gì.
  2. (`CK03 C13`, tr. 3) Tên gọi khác của địa chỉ tầng Data Link (chọn 2).
  3. (`CK03 C20`, tr. 3) Độ dài địa chỉ MAC.
  4. (`CK02 C10`, tr. 2) Đọc ipconfig, xác định IPv4 và MAC của host.
  5. (`CK02 C35`, tr. 7) MAC đích của gói broadcast khi A tìm MAC của B lần đầu.
  6. (`CK04 C22`, tr. 4) A 192.168.5.34/24 có sẵn bảng ARP, muốn gửi đến B 192.168.5.100.
  7. (Tự soạn) X `10.0.0.5`/`AA-AA-AA-11-11-11`, Y `10.0.0.9`/`BB-BB-BB-22-22-22`, X chưa biết MAC của Y: điền MAC nguồn/đích của frame ARP request, ARP reply, frame dữ liệu.
  8. (Tự soạn) Máy Z cùng LAN nhận ARP request hỏi Y thì làm gì; một phút sau X gửi tiếp cho Y có cần hỏi ARP lại không, vì sao.
- **Kết quả 26/12/2026:** trả lời đủ 8 câu, đã chữa. Đúng câu 1 (C), 3 (d), 4 (D), 5 (A), 6 (D), 7 (đủ 3 frame), 8. Câu 2 thiếu một ý: chỉ chọn a, đề yêu cầu chọn 2, đúng là a và c (địa chỉ vật lý). Câu 6 chọn đúng nhưng chưa ghi lý do (cùng subnet /24, bảng ARP chưa có B). Cần ôn nhanh: các tên gọi khác của MAC, đọc kỹ “chọn 2”.
- Bước 24 hoàn thành, Ch5 đạt **8/12 (66,67%)**; không còn câu đang chờ. Bài tiếp: **bước 25**.

## Bước 25 — 26/12/2026

- Đã giảng (LMS5_4 tr. 8–13; T5 tr. 48–53): khác subnet thì gửi frame tới MAC của default gateway, ARP hỏi MAC gateway; router tháo frame, giữ datagram, đóng frame mới; IP nguồn/đích giữ nguyên (không NAT), MAC đổi theo từng chặng; switch không đổi MAC. Ví dụ giảng dùng địa chỉ tự soạn (X–R–Y) vì hình slide trùng hình của `CK02 C37–38`, `CK04 C39–40`.
- Đã giao 8 câu tự kiểm, **đang chờ trả lời**. Không dùng `CK01 C39` vì vị trí (3) không nằm trên đường A→D và không có lựa chọn khớp.
  1. (`CK04 C39`, tr. 6) A gửi B qua R: MAC đích A dùng.
  2. (`CK04 C40`, tr. 6) MAC nguồn R dùng khi gửi đến B.
  3. (`CK02 C37`, tr. 7) IP và MAC nguồn/đích của frame từ router đến B.
  4. (`CK02 C38`, tr. 7) B phản hồi A: MAC nguồn A thấy.
  5. (`CK01 C38`, tr. 7) C gửi D: MAC nguồn/đích tại (5).
  6. (`CK04 C33`, tr. 5) B gửi D: MAC/IP tại (4).
  7. (`CK04 C34`, tr. 6) Như câu 6, thay router bằng switch (giả thiết các máy vẫn liên lạc trực tiếp được ở tầng 2).
  8. (Tự soạn) P `10.1.0.10` → R1 → R2 → Q `10.3.0.30`: lập bảng IP/MAC trên 3 chặng; P gửi ARP hỏi MAC của IP nào.
- **Kết quả 26/12/2026:** trả lời đủ 8 câu, đã chữa. Đúng câu 1 (B), 2 (D), 3 (B), 5 (C), 6 (B), 7 (A), 8a (đủ 3 chặng). **Câu 4 sai:** chọn D (MAC của A, là MAC đích), đúng là B (E6-E9-00-17-BB-4B, cổng router phía A). Câu 8b đúng IP 10.1.0.1 nhưng diễn đạt chưa chuẩn: P hỏi MAC của chính gateway, không hỏi gateway về MAC của 10.3.0.30. Cần ôn nhanh: chiều phản hồi B→A, ARP hỏi gateway.
- Bước 25 hoàn thành, Ch5 đạt **9/12 (75%)**; không còn câu đang chờ. Bài tiếp: **bước 26**.

## Bước 26 — 26/12/2026

- Đã giảng (LMS5_4 tr. 15–17; T5 tr. 55–60): bus và switch, cấu trúc frame (preamble, MAC đích, MAC nguồn, kiểu, dữ liệu, CRC), cách adapter nhận/loại frame, không kết nối và không tin cậy, chuẩn 802.3. **Bổ sung ngoài PDF môn học** (kiến thức chung về IEEE 802.3, không có trong slide): kích thước trường kiểu/dữ liệu/CRC, cách đọc tên 10BASE-T, RJ-45/BNC/AUI, cáp thẳng/cáp chéo, Auto-MDIX.
- Đã giao 9 câu tự kiểm, **đang chờ trả lời**:
  1. (`CK04 C38`, tr. 6) Node nhận phát hiện frame lỗi thì xử lý thế nào.
  2. (`CK03 C34`, tr. 5) Đơn vị dữ liệu cơ sở của chuẩn Ethernet.
  3. (`CK03 C11`, tr. 2) Loại cáp nối trực tiếp hai máy tính.
  4. (`CK03 C25`, tr. 4) Đầu nối dùng cho cáp Ethernet.
  5. (`CK03 C37`, tr. 5) Ý nghĩa chữ T trong 10Base-T.
  6. (`CK03 C39`, tr. 6) Đầu nối RJ-45 dùng trong kiến trúc nào.
  7. (Tự soạn) M có MAC `AA-AA-AA-AA-AA-01` nhận 4 frame: đích 01/CRC đúng; đích FF/CRC đúng; đích 02/CRC đúng; đích 01/CRC sai. Đưa lên tầng mạng hay hủy.
  8. (Tự soạn) Vì sao nói Ethernet không tin cậy; frame bị hủy thì dữ liệu dùng TCP và UDP khác nhau ra sao.
  9. (Tự soạn, ôn bước 25) Mạng X–R–Y trong bài giảng bước 25, Y phản hồi X: IP và MAC nguồn/đích ở chặng R→X.
- **Kết quả 27/12/2026:** trả lời đủ 9 câu, đã chữa. Đúng câu 1 (D), 2 (b), 4 (d), 5 (a), 6 (D), 8, 9 (chiều phản hồi R→X, chỗ sai ở bước 25, nay đúng). **Câu 3 sai:** chọn b (cáp thẳng), đúng là d (cáp chéo, hai máy cùng loại). **Câu 7 đúng 3/4 frame:** frame 3 có MAC đích của máy khác nên phải hủy dù CRC đúng. Câu 8b đúng ý; làm rõ thêm: Ethernet hủy frame lỗi trong cả hai trường hợp, bên gửi TCP truyền lại, UDP không khôi phục. Cần ôn nhanh: cáp thẳng/chéo, adapter lọc theo MAC đích.
- Bước 26 hoàn thành, Ch5 đạt **10/12 (83,33%)**; không còn câu đang chờ. Bài tiếp: **bước 27**.

## Bước 27 — 27/12/2026

- Đã giảng (LMS5_4 tr. 19–25; T5 tr. 62–77): vai trò switch, bảng MAC (MAC, cổng, TTL), tự học từ MAC nguồn + cổng vào, tra MAC đích để forward/flood/bỏ, ví dụ một và hai switch (tự soạn), so sánh switch/router. **Bổ sung ngoài phần switch của slide:** hub/bridge, cách đếm miền xung đột và miền quảng bá.
- Đã giao 15 câu tự kiểm, **đã trả lời câu 1–8, câu 9–15 để buổi tổng ôn** (câu 1–14 gồm đủ 15 lượt của bước 27; `CK03 C7` và `C17` trùng nội dung nên gộp):
  1. (`CK02 C3`, tr. 1) Thông tin để xây bảng switching.
  2. (`CK03 C18`) Switch quyết định chuyển dữ liệu dựa trên gì.
  3. (`CK04 C7`, tr. 2) A gửi A', bảng chỉ có A.
  4. (`CK01 C16`, tr. 3) PC1 gửi PC3, bảng có PC4 và PC2.
  5. (`CK01 C37`, tr. 7) Switch nhận ARP request từ A.
  6. (`CK04 C20`, tr. 4) Bảng S1 sau khi B gửi E.
  7. (`CK04 C21`, tr. 4) Frame B→E đến các node nào.
  8. (`CK02 C20`, tr. 4) Sau t=1, thông tin thêm vào Switch 1.
  9. (`CK02 C21`, tr. 4) Bảng Switch 2 sau t=2 (cột TTL trong đề ghi thời điểm học).
  10. (`CK02 C22`, tr. 4) t=4, A gửi B, Switch 2 làm gì.
  11. (`CK03 C1`) Thiết bị ngăn cách collision domain (chọn 3).
  12. (`CK03 C7`, `C17`) Thiết bị nối các mạng và kiểm soát broadcast.
  13. (`CK03 C22`) Số lượng/kích thước collision domain để mạng hiệu quả.
  14. (`CK01 C14`, tr. 3) Đếm miền quảng bá, miền xung đột (đề in lỗi phương án C, D).
  15. (Tự soạn) Switch 4 cổng, cổng 1 nối hub có M, N; cổng 2 X; cổng 3 Y; cổng 4 Z; bảng trống. Lần lượt M→X, X→M, N→M, Y→X: ghi mục học được và cổng ra; card mạng của Y làm gì với frame thứ nhất.
- **Kết quả 28/12/2026 (câu 1–8, đã chữa):** đúng câu 1 (D), 2 (c), 3 (C, còn phân vân với D vì chưa chắc "còn lại" có gồm cổng vào), 4 (D), 7 (B, giải thích đúng). **Câu 5 sai:** chọn B, đúng là C (ARP request là broadcast nên ra mọi cổng trừ cổng vào). **Câu 6:** ý đúng (bảng không thêm dòng nào) nhưng chọn C, đúng là D. **Câu 8 sai:** chọn B, đúng là A (F–8; H–7 thuộc bảng Switch 2).
- **Câu 9–15 chưa trả lời, người học yêu cầu dời sang buổi tổng ôn** rồi học tiếp bước 28; chưa đưa đáp án. Ch5 giữ **10/12 (83,33%)**, bước 27 tính hoàn thành khi làm và chữa xong phần này.

## Bước 28\*\* — 28/12/2026

- Đã giảng (LMS5_4 tr. 27–32; T5 tr. 79–84): lý do cần VLAN, port-based VLAN, mỗi VLAN một miền quảng bá, định tuyến giữa VLAN, trunk, thẻ 802.1Q (81-00, VLAN ID 12 bit, ưu tiên 3 bit, tính lại CRC). Lưu ý slide ghi frame thường là "802.1", đúng là 802.3.
- Đã giao 8 câu tự kiểm, đều tự soạn (không có lượt nào trong CK01–CK04), **tạm hoãn theo yêu cầu người học 29/12/2026, chưa trả lời, chưa đưa đáp án**. Dữ kiện câu 2–5: SW1 có VLAN 10 cổng 1–3, VLAN 20 cổng 4–6; SW2 có VLAN 10 cổng 1–2, VLAN 20 cổng 3–5; trunk nối cổng 8 hai switch.
  1. Lợi ích chính của VLAN (trắc nghiệm).
  2. Máy ở SW1 cổng 1 gửi ARP request: những cổng nào nhận.
  3. SW1 cổng 2 gửi SW1 cổng 5: có đi thẳng qua switch không, cần gì.
  4. Số miền quảng bá; nếu tách thêm VLAN 30 ở SW2 cổng 5 thì còn/thành bao nhiêu.
  5. Bỏ trunk, nối bằng cổng thường thuộc VLAN 10: VLAN nào còn liên lạc giữa hai switch.
  6. Thẻ 802.1Q nằm ở đâu, trường nào cho biết VLAN, mấy bit, vì sao tính lại CRC.
  7. Nhân viên CS chuyển sang ngồi ở switch phòng EE: cấu hình gì để vẫn thuộc CS.
  8. (Ôn bước 27) U–S1 cổng 1, S1 cổng 3 nối S2 cổng 6, V–S2 cổng 2, bảng trống: V gửi U thì S1, S2 học gì, S2 gửi ra đâu; ARP request từ U thì S1 gửi ra đâu.

## Ôn lại Chương 5 — từ 29/12/2026

- Người học thấy quên nhiều Ch5, đồng ý ôn theo 3 buổi: (1) bước 24–25; (2) bước 26–28, gồm câu 9–15 bước 27 và 8 câu bước 28 đang hoãn; (3) bước 17–23. Cách học người học chọn: giảng nhanh kiến thức quan trọng trước, mỗi kiến thức kèm vài bài tiêu biểu.
- **Buổi 1 (29/12):** đã giảng lại MAC/IP, ARP cùng subnet, khác subnet qua gateway, IP/MAC qua router hai chiều. Bài mẫu có lời giải (đều là câu đã chữa trước đó): `CK03 C13`, `CK02 C10`, `CK02 C35`, `CK04 C22`, `CK02 C37–38`. Đã giao 6 bài tự soạn, **đang chờ trả lời**:
  1. Chọn địa chỉ MAC hợp lệ.
  2. A 172.16.4.10/24 gửi 172.16.4.77, bảng ARP đã có dòng của .77: có cần ARP không, MAC đích là gì.
  3. E `10.0.0.5`/`EE`, F `10.0.0.9`/`FF-02`: MAC nguồn/đích của ARP reply F gửi E; máy G cùng LAN có nhận reply này không (switch đã học E).
  4. K 192.168.5.34/26, gateway .1, gửi 192.168.5.100: cùng subnet không, ARP hỏi IP nào, MAC đích của ARP request và của frame dữ liệu.
  5. P–R1–R2–Q, Q phản hồi P: lập bảng IP/MAC cho 3 chặng.
  6. H–SW1–R–SW2–T, H gửi T: MAC nguồn/đích trên dây SW2–T và H–SW1.
- **Từ 30/12, buổi 1 làm theo cách ra từng câu một trong chat**, chữa ngay rồi ra câu tiếp (người học yêu cầu; trộn tự luận/trắc nghiệm, tự soạn/đề). Bộ 13 câu, 6 bài tự soạn ở trên được gộp vào: 1 `CK03 C20`; 2 bài 1; 3 `CK01 C3`; 4 bài 2; 5 bài 3; 6 bài 4; 7 `CK04 C39`; 8 `CK04 C40`; 9 bài 5; 10 `CK01 C38`; 11 `CK04 C33`; 12 `CK04 C34`; 13 bài 6. Kết quả từng câu:
  - **Đã trả lời và chữa đủ 13 câu ngày 30/12.** 7/7 câu nguồn đề chọn đúng (câu 1, 3, 7, 8, 10, 11, 12); 6 câu tự soạn đúng hết trừ câu 6 ý d.
  - Câu 6d: ghi MAC đích của frame dữ liệu là của máy đích khác subnet; đúng là MAC gateway (ARP đã hỏi đúng gateway). Câu 7, 13 sau đó làm đúng dạng này.
  - Ý hỏi thêm: câu 3 nhầm FTP thành "TCP", quên DHCP; câu 8 ghi IP nguồn là IP của B (đúng là của A), dù lý do "IP không đổi" đúng; câu 10 trả lời "không nhất thiết", đúng là không đi qua (4) khi switch đã học MAC của D; câu 11 không trả lời phần A/C sai ở ô nào, đã chữa.
  - Câu 9 (phản hồi Q→P qua hai router) đúng đủ 12 ô; câu 13 đúng cả ba ý. Buổi 1 xong, tiếp theo là buổi 2.
- **Buổi 2 (30/12):** đã giảng nhanh Ethernet, switch, VLAN. Bộ 18 câu, ra từng câu một trong chat: câu 1–3 ôn Ethernet (1 adapter nhận/hủy frame, tự soạn; 2 cáp thẳng/chéo, `CK03 C11` và biến thể; 3 thứ tự trường và tính không tin cậy, tự soạn); câu 4–10 là câu 9–15 bước 27; câu 11–18 là 8 câu bước 28. Không dẫn link ảnh trang CK03 khi ra câu vì trang có tô đỏ phương án. Kết quả từng câu:
  - **Câu 1–10 đã trả lời và chữa ngày 30/12.** Câu 1 (adapter): sai frame 1, 2; làm lại 1b vẫn hiểu ngược "trùng MAC thì hủy"; 1c đúng đủ và nêu đúng lý do. Câu 2: `CK03 C11` đúng (d), phần biến thể đúng 2/4, ngược PC–switch và switch–switch. Câu 3: a, b đúng, c (TCP gửi lại) chưa trả lời, đã chữa.
  - Câu 4–10 (câu 9–15 bước 27): đúng câu 4 `CK02 C21` (B), 5 `CK02 C22` (B), 9 `CK01 C14` (A). Câu 6 `CK03 C1` nêu được b, d, thiếu c (bridge). **Câu 7 sai:** chọn switch, đúng là d (router chặn broadcast). **Câu 8 sai:** chọn b, đúng là a (tăng số lượng, giảm kích thước). Câu 10 đúng 7/8 ô, thiếu việc học N–1 ở frame 3; ý b chưa trả lời, đã chữa.
  - **Bước 27 hoàn thành ngày 30/12** (đủ 15 câu đã làm và chữa), Ch5 đạt **11/12 (91,67%)**. Câu 11–18 (VLAN) đang làm:
  - **Câu 11–18 (8 câu bước 28, có chỉnh ý hỏi) đã trả lời và chữa ngày 30/12.** Đúng câu 11, 12, 13, 14, 17. Câu 15 (bỏ trunk, dùng cổng thường VLAN 10): trả lời "không biết", đã giảng lại; kiểm lại 15b đúng 2/3, còn cho rằng cùng VLAN là đủ dù không có dây nào chở VLAN đó. Câu 16 (thẻ 802.1Q): sai vị trí thẻ và trường VLAN ID; ý tính lại CRC gần đúng. Kiểm lại trong câu 18 vẫn sai: ghi thẻ sau MAC đích (đúng là sau MAC nguồn), VLAN ID 3 bit (đúng là 12 bit, 3 bit là ưu tiên).
  - Câu 18 phần switch: b, c đúng; a chỉ ghi cổng 6, thiếu dòng S2 học V–2 và việc flood ra mọi cổng trừ cổng 2.
  - **Bước 28\*\* hoàn thành ngày 30/12**, Ch5 đạt **12/12 (100%)** phần chặng chính; chưa phải thành thạo. Buổi 2 xong, tiếp theo là buổi 3 (bước 17–23).
- **Buổi 3 (31/12):** đã giảng bước 17–23, tự kiểm từng câu trong chat.
  - **Câu 1 (tự soạn, bước 17) đã trả lời và chữa.** Với A–R dùng Wi-Fi, R–B dùng Ethernet, người học nhầm rằng R có thể chuyển nguyên frame và frame được đưa lên tầng mạng. Nhớ đúng việc đóng gói và IP đích là B. Đã chữa: R tách IP datagram, xử lý ở tầng mạng rồi đóng vào frame Ethernet mới, MAC nguồn là của cổng Ethernet R, MAC đích là của B nối trực tiếp.
  - **Câu 2 (tự soạn, bước 18) đã trả lời và chữa.** Parity chẵn hai chiều, đúng ô hàng 3 cột 2 và đổi bit thành 0. Người học chưa nêu cách đếm. Khi chữa, chỉ ra hàng 3 và cột 2 đều có 3 bit 1 kể cả bit parity, sửa xong mỗi bên có 2.
  - **Câu 3 (tự soạn, bước 18) đã trả lời và chữa.** Với `FFFC`, `0006`, `0010`, trả lời `FFEB` và chưa ghi tổng. Đã chữa: tổng `10012`, cộng vòng bit nhớ được `0013`, đảo bit được `FFEC`. Chưa rõ nguyên nhân tính lệch.
  - **Câu 4 (tự soạn, bước 19) đã trả lời và chữa.** Với `D = 110111`, `G = 1011`, người học xác định đúng 3 bit 0 và phần dư `001` sau khi hỏi lại, chưa biết chuỗi gửi. Đã chữa cách thay ba số 0 tạm bằng `001`, được `110111001`.
  - **Câu 5 (tự soạn, bước 20) đã trả lời và chữa.** TDMA cố định, ba khe bằng nhau, kênh 12 Mb/s, chỉ A có dữ liệu. Trả lời đúng A dùng 1 khe mỗi vòng, trung bình tối đa 4 Mb/s. Đã giải thích hai khe còn lại bỏ trống.
  - **Câu 6 (tự soạn, bước 21) đã trả lời và chữa.** Đúng cả hai: Pure ALOHA bắt đầu lúc 2,8 ms và 3,1 ms nên chồng nhau, Slotted ALOHA bắt đầu lúc 3 ms và 4 ms nên dùng hai khe liên tiếp, hết khe A mới tới khe B.
  - **Câu 7 (tự soạn, bước 22) đã trả lời một phần.** A gửi frame unicast cho B qua Wi-Fi nhưng hết hạn chưa thấy ACK. Sau khi giảng lại CSMA/CD và CSMA/CA theo yêu cầu, người học trả lời đúng rằng A không thể kết luận chắc frame dữ liệu đã va chạm. Đang chờ giải thích hai khả năng ở lượt A → B và B → A, cùng hành động tiếp theo của A.
