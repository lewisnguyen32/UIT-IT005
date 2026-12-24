# Nguồn và phạm vi cuối kỳ

Ngày 18/12/2026 đã nhận T4–T5. Ngày 21/12/2026 người học bổ sung các mục LMS, sơ đồ Ch4–5, hai PDF chia mạng con và sáu file PDF Ch5 từ LMS (một file trùng). Các mốc dưới đây tính từ đầu PDF. Phạm vi ôn hiện tại được xác định theo các nguồn này; chưa có thông báo phạm vi thi chính thức của giảng viên.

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

Đã trích xuất đủ T4, T5 và các PDF LMS khác nhau, kiểm hình dùng khi tính và rà độc lập phạm vi với ba lượt rà soát. Xem [dữ liệu đối chiếu](../tmp/study_audit_cuoi_ky/README.md). [Thứ tự học](<../output/Cuối kỳ/THU_TU_HOC_CUOI_KY.md>) và [kế hoạch](<../output/Cuối kỳ/KE_HOACH_ON_CUOI_KY.md>) giữ số thứ tự 1–29, đánh dấu như người học chốt:

- `*` — kiến thức tham khảo / đọc thêm / không thi theo phạm vi ôn đang dùng. Bước 2, 4 người học xác nhận VC và switching fabric không có trong bài LMS, giữ lịch sử đã học. Bước 14–16 tạm chỉ đọc thêm do không có bài cụ thể trên LMS/sơ đồ và 0 lượt câu chính; có thể cập nhật khi giảng viên thông báo. Bước 16 nói về **thuật toán định tuyến** broadcast/multicast; địa chỉ multicast, network/broadcast vẫn trong bước 6. Mục lục tr. 2 của hai PDF subnet lặp toàn T4, không căn cứ vào mục lục này để đưa các chuyên đề ngoài bài subnet trở lại.
- `**` — có trên LMS nhưng chưa được gán chính câu nào trong bốn đề tham chiếu. Bước 11 (DV/Bellman–Ford, liên quan RIP), 28 (VLAN/trunk) và 29 (yêu cầu web) vẫn học.
- Bước 13 giữ OSPF, giới thiệu AS/BGP ở mức cần hiểu tên/vai trò, BGP chi tiết\*; CK04 C17 tr. 3 hỏi OSPF, không hỏi BGP. Bước 21 giữ cơ chế/so sánh Pure ALOHA vì sơ đồ và CK04 C6, chỉ công thức chi tiết\*; bước 23 giữ polling/token, DOCSIS\* chỉ ở T5 tr. 37–38, không có trong LMS5_3 hay đề. Giữ checksum, Slotted ALOHA, hiệu suất/backoff CSMA/CD, Ethernet và tất cả 13 bước Ch5 theo LMS; CDMA và CSMA/CA nhận diện theo sơ đồ/đề/LMS. Bốn câu thực hành Ethernet CK03 về cáp/đầu nối/10BASE-T/RJ45 đối chiếu bổ sung khi luyện đề.
- Đã học bước 6 theo T4 trước khi nhận hai PDF subnet; phần bổ sung classful (lớp A/B/C, loopback, multicast lớp D), mượn bit và chia đồng thời theo số subnet/host đã giảng ngày 21/12/2026, nhưng 5 câu tự kiểm được người học yêu cầu bỏ qua nên chặng này chưa tính hoàn thành (xem [nhật ký Chương 4](chuong-4.md)). Ít nhất 13 lượt câu classful trong 39 lượt của bước 6 xác nhận cần bổ sung; không cộng lượt mới vào thống kê đề.

## Đề cuối kỳ

Người học bổ sung bốn PDF vào đợt ôn hiện tại, chưa rõ năm hoặc độ chính thức và cho phép dùng làm nguồn tham chiếu. Tất cả đã sao chép vào [Cuối kỳ](<../Cuối kỳ/>) và kiểm SHA256 khớp bản người học gửi.

| Mã | Nguồn | Trang câu hỏi | Lượt câu |
|---|---|---:|---:|
| CK01 | [[BHTCNPM] NMMMT LostTime CK1 DE1.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE1.pdf>) | 1–8 | 40 |
| CK02 | [[BHTCNPM] NMMMT LostTime CK1 DE2.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE2.pdf>) | 1–8 | 40 |
| CK03 | [[BHTCNPM] NMMMT LostTime CK DeC1.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK DeC1.pdf>) | 1–6 | 41 |
| CK04 | [[BHTCNPM] NMMMT 2022-2023 CK1.pdf](<../Cuối kỳ/[BHTCNPM] NMMMT 2022-2023 CK1.pdf>) | 1–6 | 40 |

Năm 2022–2023 ở CK04 lấy từ tên tệp, chưa xác thực. CK02 và CK04 là bản scan mã đề 111 nhưng câu hỏi khác nhau. Câu vị trí 20 CK01 in nhầm “Câu 40”, mã C20 trong kế hoạch chỉ vị trí thứ 20. CK03 có đáp án được tô màu ngay trên lựa chọn, chỉ lấy nội dung câu hỏi, bỏ dấu đáp án. Phiếu trả lời/dấu bút trong các bản khác được bỏ qua.

Đã phân loại và rà chéo 161 lượt câu (7 Ch1, 11 Ch2, 18 Ch3, 75 Ch4 và 50 Ch5). Có 3 nhóm câu trùng rõ bên trong bốn đề và 2 lượt trùng rõ với các đề giữa kỳ đã chọn theo [hồ sơ trùng/biến thể](../tmp/study_audit_cuoi_ky/exam_overlap.md). Có 9 lượt TCP điều khiển tắc nghẽn trong Ch3, phần từng nằm ngoài phạm vi giữa kỳ. Chưa dùng điều này làm xác nhận phạm vi cuối kỳ.

[Kế hoạch cuối kỳ](<../output/Cuối kỳ/KE_HOACH_ON_CUOI_KY.md>) dùng phân bố thực tế để ưu tiên dạng luyện theo các bước đã lập. Tỷ lệ này chỉ thuộc tập đề tham chiếu, không dự báo tỷ trọng kỳ thi sắp tới.

Khi có thêm đề được người học chọn, ghi mã, đường dẫn và trang câu hỏi; phân loại mỗi lượt theo một chương chính và ghi chủ đề giao thoa nếu có. Đếm riêng câu thuộc Ch1–3, phần chưa học của Ch3 và câu trùng với đề giữa kỳ. Chỉ dùng các đề cuối kỳ đã chọn để thống kê tập tham chiếu.
