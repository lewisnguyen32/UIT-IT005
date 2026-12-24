# Nguồn và phạm vi cuối kỳ

Ngày 18/12/2026 đã nhận T4–T5. Ngày 21/12/2026 người học bổ sung các mục LMS, sơ đồ Ch4–5, hai PDF chia mạng con và sáu file PDF Ch5 từ LMS (một file trùng). Các mốc dưới đây tính từ đầu PDF. Phạm vi thi được xác định trước hết theo giới hạn ôn tập nhận ngày 24/12/2026 ngay dưới đây; các nguồn còn lại dùng để học nội dung.

**Cấu trúc đề thi chuẩn, người học chốt ngày 24/12/2026:** 40 câu, 75 phút; Ch1–3 có 10–15 câu, Ch4–5 có 25–30 câu. Thông tin này không đổi thống kê 161 lượt của bốn đề tham chiếu. Đề CK05 có phân bố khác (xem dưới) nhưng không thay cấu trúc này.

## Giới hạn ôn tập được thầy cô xác nhận

Ngày 24/12/2026 người học cung cấp hai tệp và cho biết đã được chính thầy cô xác nhận. **Đây là căn cứ phạm vi cao nhất cho cuối kỳ.** Bản gốc đã lưu:

- [Ảnh chụp “IT005 - ôn tập.docx”](<../Cuối kỳ/IT005 - Giới hạn ôn tập cuối kỳ.jpg>), SHA-256 `e13876b3…9466c`. Ảnh chỉ chụp một màn hình, kết thúc ở dòng CSMA; chưa biết tài liệu còn phần sau hay không.
- [CK05 – CK-ThamKhao.pdf](<../Cuối kỳ/CK-ThamKhao.pdf>), 5 trang, 40 câu, 75 phút, SHA-256 `86e4291c…d9553`.

Cột “Ghi trong giới hạn” chép theo ảnh, cột “Cách ôn” là phần suy ra để áp dụng vào lộ trình.

| Mục | Ghi trong giới hạn | Cách ôn |
|---|---|---|
| 1.1–1.3 | Có trong mục lục, không ghi là nội dung thi | Không ôn riêng. |
| 1.4 Delay, loss, throughput; 1.5 Protocol layers | **Nội dung thi** | Ôn công thức trễ, thông lượng, phân tầng (T1). |
| 2.1 Nguyên lý ứng dụng, 2.2 Web/HTTP, 2.3 E-mail/SMTP, 2.4 DNS | **Nội dung thi** | Ôn cả bốn mục (T2). |
| 2.5 Socket programming | Có trong mục lục, không ghi là nội dung thi | Không ôn mã socket. Khái niệm socket/port vẫn thuộc 2.1 và 3.2. |
| 3.1 Dịch vụ, 3.2 Mux/demux, 3.3 UDP, 3.5 TCP, 3.6 TCP congestion control | **Thi hết** | 3.6 (T3 tr. 96–102) **chưa học**, cần giảng mới. 3.5 gồm cả EstimatedRTT/DevRTT (T3-TCP-2023 tr. 9–11). QUIC/HTTP3 không có trong mục lục. |
| 3.4 Reliable data transfer | Giới thiệu sơ lược các phiên bản rdt (vấn đề và điểm chính của rdt), hoạt động Go-Back-N và Selective Repeat | Nhớ mỗi phiên bản rdt giải quyết gì; không cần thuộc FSM. |
| 4.1, 4.2 | Giới thiệu tầng mạng, hoạt động cơ bản của router (phân biệt routing, forwarding) | Bước 1, 3. |
| 4.3 IP | Tập trung địa chỉ IP, private IP, public IP, net address, host address, chia subnet, NAT, DHCP, IPv6 (vấn đề cơ bản: tại sao, số bit, cấu trúc địa chỉ) | Bước 6, 7, 8 là trọng tâm. IPv6 ở bước 9: đã học lý do và 128 bit, **cách viết/cấu trúc địa chỉ chưa thấy trong T4 tr. 77–82**, cần bổ sung ngắn và ghi rõ nguồn. Phân mảnh (bước 5) và tunnel không được nêu tên, xếp sau. |
| 4.4 Routing algorithms | Có trong mục lục, không có ghi chú | Giữ Dijkstra (CK05 C22) và bước 11\*\* DV. RIP/OSPF không nêu tên, đã học, chỉ ôn nhanh. |
| 4.5 ICMP | Có trong mục lục, không có ghi chú | Đã học ở bước 9, ôn nhanh. |
| 5.2 Error detection, correction | Có trong mục lục, không có ghi chú | Bước 18–19, đã học. |
| 5.3 Multiple access protocols | Phân biệt được các loại (partitioning, random access, taking turn), không cần chi tiết. **Tập trung CSMA (CSMA/CD và CSMA/CA)** | Bước 20, 21, 23 ở mức phân biệt; bước 22 là trọng tâm. LMS5_3 tr. 19 và T5 tr. 39 chỉ nêu CSMA/CA dùng trong 802.11, nên cơ chế phải bổ sung từ nguồn chính thống và ghi rõ. |
| 5.4 LANs: ARP, Ethernet, switches, VLANs | Có trong mục lục, không có ghi chú | Bước 24–28, gồm cả VLAN. |
| 5.1 và 5.5 | Không xuất hiện trong ảnh | Bước 17 đã học, giữ làm nền và vẫn tính tiến độ. Bước 29 chuyển sang `*`. |

### Phân loại đề CK05

Mỗi câu gán một chương chính, thống kê riêng, không cộng vào 161 lượt CK01–CK04. Đáp án không ghi ở đây để còn dùng luyện đề.

| Phần | Câu | Số câu |
|---|---|---:|
| Ch1 – phân tầng TCP/IP | 12 | 1 |
| Ch2 – DNS, cổng dịch vụ, HTTP/Wireshark | 1, 5, 30, 35 | 4 |
| Ch3 – dịch vụ vận chuyển, so sánh TCP/UDP, segment | 21, 24, 27, 33, 34 | 5 |
| Ch3 – mux/demux, port, socket | 20, 32, 36, 37 | 4 |
| Ch3 – UDP checksum | 8 | 1 |
| Ch3 – rdt 3.0, Selective Repeat | 9, 14 | 2 |
| Ch3 – điều khiển luồng, rwnd | 16, 17 | 2 |
| Ch3 – **tắc nghẽn, TCP Reno** | 4, 38, 39, 40 | 4 |
| Ch4 – router (bước 3) | 7 | 1 |
| Ch4 – IPv4 header (bước 5) | 18 | 1 |
| Ch4 – địa chỉ IP, lớp, mask, subnet, đổi nhị phân (bước 6) | 2, 10, 13, 19, 23, 25, 26, 28, 29, 31 | 10 |
| Ch4 – Dijkstra (bước 10) | 22 | 1 |
| Ch5 – MAC, ARP (bước 24) | 3, 6 | 2 |
| Ch5 – cáp nối trực tiếp (bước 26, ngoài LMS) | 11 | 1 |
| Ch5 – switch (bước 27) | 15 | 1 |
| **Tổng** | Ch1: 1, Ch2: 4, Ch3: 18, Ch4: 13, Ch5: 4 | **40** |

- **Không dùng phân bố chương của CK05 để chia thời gian:** CK05 có 23/40 câu (57,5%) thuộc Ch1–3, trong khi cấu trúc chuẩn người học đã chốt là 10–15 câu Ch1–3 và 25–30 câu Ch4–5. Theo cấu trúc chuẩn; CK05 dùng để nhận diện dạng bài và luyện đề.
- **Câu cần làm rõ khi chữa:** C5 có thể có hơn một phương án đúng; C12 số lớp phụ thuộc mô hình 4 hay 5 tầng; C13 không có phương án khớp quy ước 2^s của LMS4_SUBNET tr. 10, phải xét quy ước “usable” cũ; C22 dùng đúng danh sách chi phí in trong đề, không suy cạnh từ hình; C30 phương án B ghi “địa chỉ” của server, trong khi CK01 C20 ghi “tên miền”, cần đọc kỹ cách dùng từ.
- **Câu trùng hoặc gần trùng với đề đã có:** C28 với CK01 C1, C18 với CK03 C9, C15 với CK03 C18, C11 với CK03 C11 (cùng câu hỏi); C30 với CK01 C20 (khác chữ ở phương án B); C13 với CK01 C13 (cùng câu dẫn, khác phương án); C38–40 với CK01 C28–30 và CK02 C26–28 (cùng dạng đồ thị Reno). C9 và C17 đã gặp trong E02 giữa kỳ. Đây là đối chiếu nhanh, chưa phải danh sách đầy đủ.

## Nguồn lý thuyết

- T4 — [Chương 4 – Tầng Network](<../Lý thuyết/Chương 4 - Tầng Network.pdf>), 172 trang. Tổng quan tr. 4–12, mạch ảo và datagram tr. 13–21, router tr. 22–46, IP tr. 47–82, thuật toán định tuyến tr. 83–118, định tuyến trong Internet và quản lý mạng tr. 119–165, broadcast và multicast tr. 166–170, tổng kết và thuật ngữ tr. 171–172.
- T5 — [Chương 5 – Tầng liên kết và mạng cục bộ](<../Lý thuyết/Chương 5 - Tầng liên kết và mạng cục bộ.pdf>), 119 trang. Giới thiệu tr. 5–10, phát hiện và sửa lỗi tr. 12–16, đa truy cập tr. 18–39, MAC và ARP tr. 41–53, Ethernet tr. 55–60, switch tr. 62–77, VLAN tr. 79–84, tổng hợp yêu cầu dịch vụ web tr. 86–118, tóm tắt tr. 119.
- Khi ôn Chương 1–3 theo yêu cầu, tra T1–T3 và T3-TCP-2023 trong [danh sách nguồn giữa kỳ](nguon-va-lich-su.md). Giới hạn T3 đến trang 94 thuộc đợt giữa kỳ.

### Nguồn LMS từ 21/12/2026

Ch4 dùng T4 kết hợp hai PDF sau cho bước 6; Ch5 ưu tiên LMS5_1–LMS5_5, dùng T5 bản đầy đủ cho hình, ví dụ và phần luyện đề phù hợp. Hai sơ đồ được lưu để đối chiếu nội dung trọng tâm.

| Mã | PDF | Trang | Nơi dùng |
|---|---|---:|---|
| LMS4_SUBNET | [Chia mạng con](<../Lý thuyết/LMS/IT005 - Chương 4 - Chia mạng con (sx).pdf>) | 14 | Tr. 4–14: mask mặc định, network/subnet/host ID, mượn bit, số subnet/host, chia subnet và chia cấp tiếp. |
| LMS4_SUBNET_BT | [Ví dụ và bài tập chia mạng con](<../Lý thuyết/LMS/IT005 - Chương 4 - Ví dụ và bài tập Chia mạng con (sx).pdf>) | 12 | Tr. 4–10 ví dụ lớp C/B, tr. 11–12 bài tập nhận diện lớp, chọn mask, network/broadcast/dải host. |
| LMS5_1 | [5.1 – Giới thiệu tầng liên kết](<../Lý thuyết/LMS/5.1 - Tang Lien ket - Gioi thieu.pdf>) | 9 | Bước 17: tr. 4–9. |
| LMS5_2 | [5.2 – Phát hiện và sửa lỗi](<../Lý thuyết/LMS/5.2 - Tang Lien ket - Phat hien va sua loi.pdf>) | 6 | Bước 18: tr. 2–4 (parity, checksum), bước 19: tr. 5–6 (CRC). |
| LMS5_3 | [5.3 – Giao thức đa truy cập](<../Lý thuyết/LMS/5.3 - Tang Lien ket - Giao thuc da truy cap.pdf>) | 19 | Bước 20 tr. 2–6, bước 21 tr. 7–10, 19; bước 22 tr. 7, 11–15, 19; bước 23 tr. 16–19. T5 bổ trợ nhận diện Pure ALOHA. |
| LMS5_4 | [5.4 – Mạng LAN](<../Lý thuyết/LMS/5.4 - Tang Lien ket - Mang LAN.pdf>) | 33 | Bước 24 tr. 2–7, bước 25 tr. 8–13, Ethernet tr. 15–17, switch tr. 19–25, VLAN tr. 27–32. |
| LMS5_4B | [5.4 – Mạng LAN2](<../Lý thuyết/LMS/5.4 - Tang Lien ket - Mang LAN2.pdf>) | 33 | SHA-256 giống LMS5_4, dùng chung bản trích xuất, chỉ học một lần. |
| LMS5_5 | [5.5 – Dịch vụ web](<../Lý thuyết/LMS/5.5 - Tang Lien ket - Dich vu web.pdf>) | 9 | Bước 29: tr. 2–9. Tr. 6 có nhắc tên BGP trong ví dụ định tuyến. |

- Sơ đồ: [Chương 4](<../Lý thuyết/LMS/Chương 4 - Sơ đồ ôn tập.png>) · [Chương 5](<../Lý thuyết/LMS/Chương 5 - Sơ đồ ôn tập.png>). Hai ảnh LMS chụp tiêu đề từng bài người học cũng cung cấp trước đó được dùng khi đối chiếu. T4/T5 vẫn giữ nguyên bản.
- [Kiểm kê LMS](../tmp/study_audit_cuoi_ky/lms_manifest.json) ghi đường dẫn, SHA-256, số trang và bản trích xuất. Tổng 102 trang nội dung PDF khác nhau (135 trang nếu tính cả bản 5.4 trùng).
- Quy ước subnet của môn: LMS4_SUBNET tr. 10 cho **2^s subnet** khi mượn s bit, hình tr. 12 tính đủ subnet ID toàn 0/toàn 1. Với h bit host còn lại sử dụng 2^h−2. Tr. 9 yêu cầu để ít nhất 2 bit host trong các bài dạng này. Tr. 8 hình dùng x để chỉ bit host, tr. 10 dùng x cho bit subnet, khi giảng dùng s và h rõ ràng. Ví dụ lớp B ở LMS4_SUBNET_BT tr. 8–10 xác nhận mượn 4–7 bit đều thỏa yêu cầu 15 subnet và 450 host, tr. 9 chọn 5 bit để minh họa. Nếu đề yêu cầu phương án tối ưu cần xác định tiêu chí.

## Đối chiếu và thứ tự học

Phần này ghi căn cứ lập lộ trình ngày 21/12/2026; chỗ nào khác giới hạn 24/12/2026 thì theo giới hạn.

Đã trích xuất đủ T4, T5 và các PDF LMS khác nhau, kiểm hình dùng khi tính và rà độc lập phạm vi với ba lượt rà soát. Xem [dữ liệu đối chiếu](../tmp/study_audit_cuoi_ky/README.md). [Thứ tự học](<../output/Cuối kỳ/THU_TU_HOC_CUOI_KY.md>) và [kế hoạch](<../output/Cuối kỳ/KE_HOACH_ON_CUOI_KY.md>) giữ số thứ tự 1–29, đánh dấu như người học chốt:

- `*` — kiến thức tham khảo / đọc thêm / không thi theo phạm vi ôn đang dùng. Bước 2, 4 người học xác nhận VC và switching fabric không có trong bài LMS, giữ lịch sử đã học. Bước 14–16 tạm chỉ đọc thêm do không có bài cụ thể trên LMS/sơ đồ và 0 lượt câu chính; có thể cập nhật khi giảng viên thông báo. Bước 16 nói về **thuật toán định tuyến** broadcast/multicast; địa chỉ multicast, network/broadcast vẫn trong bước 6. Mục lục tr. 2 của hai PDF subnet lặp toàn T4, không căn cứ vào mục lục này để đưa các chuyên đề ngoài bài subnet trở lại.
- `**` — có trên LMS nhưng chưa được gán chính câu nào trong bốn đề tham chiếu. Bước 11 (DV/Bellman–Ford, liên quan RIP) và 28 (VLAN/trunk) vẫn học. Bước 29 (yêu cầu web) từ 24/12/2026 chuyển sang `*` vì mục 5.5 không có trong giới hạn.
- Bước 13 giữ OSPF, giới thiệu AS/BGP ở mức cần hiểu tên/vai trò, BGP chi tiết\*; CK04 C17 tr. 3 hỏi OSPF, không hỏi BGP. Bước 21 giữ cơ chế/so sánh Pure ALOHA vì sơ đồ và CK04 C6, chỉ công thức chi tiết\*; bước 23 giữ polling/token, DOCSIS\* chỉ ở T5 tr. 37–38, không có trong LMS5_3 hay đề. Giữ checksum, Slotted ALOHA, hiệu suất/backoff CSMA/CD, Ethernet và các bước Ch5 theo LMS (trừ bước 29\*); CDMA chỉ cần nhận diện; CSMA/CA là trọng tâm theo giới hạn 24/12/2026. Bốn câu thực hành Ethernet CK03 về cáp/đầu nối/10BASE-T/RJ45 đối chiếu bổ sung khi luyện đề.
- Đã học bước 6 theo T4 trước khi nhận hai PDF subnet; phần bổ sung classful (lớp A/B/C, loopback, multicast lớp D), mượn bit và chia đồng thời theo số subnet/host đã giảng ngày 21/12/2026, 5 câu tự kiểm được người học yêu cầu bỏ qua; từ 24/12/2026 chặng này tính hoàn thành theo yêu cầu người học, giữ 5 câu để ôn (xem [nhật ký Chương 4](chuong-4.md)). Ít nhất 13 lượt câu classful trong 39 lượt của bước 6 xác nhận cần bổ sung; không cộng lượt mới vào thống kê đề.

## Đề cuối kỳ

Đề được thầy cô xác nhận là CK05, xem [phân loại ở trên](#phân-loại-đề-ck05). Trước đó người học bổ sung bốn PDF vào đợt ôn hiện tại, chưa rõ năm hoặc độ chính thức và cho phép dùng làm nguồn tham chiếu. Tất cả đã sao chép vào [Cuối kỳ](<../Cuối kỳ/>) và kiểm SHA256 khớp bản người học gửi.

| Mã | Nguồn | Trang câu hỏi | Lượt câu |
|---|---|---:|---:|
| CK01 | [[BHTCNPM] NMMMT LostTime CK1 DE1.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE1.pdf>) | 1–8 | 40 |
| CK02 | [[BHTCNPM] NMMMT LostTime CK1 DE2.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE2.pdf>) | 1–8 | 40 |
| CK03 | [[BHTCNPM] NMMMT LostTime CK DeC1.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK DeC1.pdf>) | 1–6 | 41 |
| CK04 | [[BHTCNPM] NMMMT 2022-2023 CK1.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT 2022-2023 CK1.pdf>) | 1–6 | 40 |

Năm 2022–2023 ở CK04 lấy từ tên tệp, chưa xác thực. CK02 và CK04 là bản scan mã đề 111 nhưng câu hỏi khác nhau. Câu vị trí 20 CK01 in nhầm “Câu 40”, mã C20 trong kế hoạch chỉ vị trí thứ 20. CK03 có đáp án được tô màu ngay trên lựa chọn, chỉ lấy nội dung câu hỏi, bỏ dấu đáp án. Phiếu trả lời/dấu bút trong các bản khác được bỏ qua.

Đã phân loại và rà chéo 161 lượt câu (7 Ch1, 11 Ch2, 18 Ch3, 75 Ch4 và 50 Ch5). Có 3 nhóm câu trùng rõ bên trong bốn đề và 2 lượt trùng rõ với các đề giữa kỳ đã chọn theo [hồ sơ trùng/biến thể](../tmp/study_audit_cuoi_ky/exam_overlap.md). Có 9 lượt TCP điều khiển tắc nghẽn trong Ch3, phần từng nằm ngoài phạm vi giữa kỳ. Giới hạn ngày 24/12/2026 xác nhận phần này (mục 3.6) thuộc phạm vi cuối kỳ.

[Kế hoạch cuối kỳ](<../output/Cuối kỳ/KE_HOACH_ON_CUOI_KY.md>) dùng phân bố thực tế để ưu tiên dạng luyện theo các bước đã lập. Tỷ lệ này chỉ thuộc tập đề tham chiếu, không dự báo tỷ trọng kỳ thi sắp tới.

Khi có thêm đề được người học chọn, ghi mã, đường dẫn và trang câu hỏi; phân loại mỗi lượt theo một chương chính và ghi chủ đề giao thoa nếu có. Đếm riêng câu thuộc Ch1–3, phần chưa học của Ch3 và câu trùng với đề giữa kỳ. Chỉ dùng các đề cuối kỳ đã chọn để thống kê tập tham chiếu.
