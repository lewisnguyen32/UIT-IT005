# Kế hoạch ôn cuối kỳ theo nguồn đề tham chiếu

Người học cung cấp bốn PDF đề cuối kỳ và cho biết chưa rõ năm/tính chính thức. Dùng chúng để nhận diện dạng bài và chọn câu luyện. Nguồn kiến thức chính vẫn là T4–T5, cùng T1–T3 khi ôn lại. Phạm vi thi cuối kỳ chưa được xác nhận.

## 1. Căn cứ

| Mã đề | Tên PDF | Trang câu hỏi | Lượt câu |
|---|---|---:|---:|
| CK01 | [[BHTCNPM] NMMMT LostTime CK1 DE1.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE1.pdf>) | 1–8 | 40 |
| CK02 | [[BHTCNPM] NMMMT LostTime CK1 DE2.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE2.pdf>) | 1–8 | 40 |
| CK03 | [[BHTCNPM] NMMMT LostTime CK DeC1.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK DeC1.pdf>) | 1–6 | 41 |
| CK04 | [[BHTCNPM] NMMMT 2022-2023 CK1.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT 2022-2023 CK1.pdf>) | 1–6 | 40 |
| **Tổng** | | **28** | **161** |

CK04 ghi năm 2022–2023 trong tên bản PDF. CK01, CK02, CK03 chưa rõ năm. CK02 và CK04 cùng in mã đề 111 nhưng phần câu hỏi khác nhau. CK03 có 40 câu trắc nghiệm và 1 câu tự luận, tất cả tính theo lượt câu. CK01 đánh số nhầm ở vị trí thứ 20 (in “Câu 40”), do đó bảng dưới dùng **vị trí xuất hiện 1–40** để tra cứu, giữ nhãn in ở bản phân loại. Đánh dấu đáp án có sẵn trên CK03 và dấu bút trên bản scan được bỏ qua khi phân tích.

## 2. Phân bố theo chương chính

Mỗi lượt câu có một chương chính; các chương giao thoa được ghi trong [hồ sơ phân loại](../../tmp/study_audit_cuoi_ky/question_classification.json). Câu trùng, biến thể và câu có chung sơ đồ vẫn được giữ theo số lượt xuất hiện.

| Mã đề | Ch1 | Ch2 | Ch3 | Ch4 | Ch5 | Tổng |
|---|---:|---:|---:|---:|---:|---:|
| CK01 | 2 | 1 | 6 | 21 | 10 | 40 |
| CK02 | 1 | 4 | 5 | 17 | 13 | 40 |
| CK03 | 3 | 2 | 2 | 19 | 15 | 41 |
| CK04 | 1 | 4 | 5 | 18 | 12 | 40 |
| **Tổng** | **7** | **11** | **18** | **75** | **50** | **161** |
| **Tỷ lệ lượt câu** | 4,3% | 6,8% | 11,2% | 46,6% | 31,1% | 100% |

Trong tập tham chiếu, Ch4–5 chiếm 125/161 lượt (77,6%), Ch1–3 chiếm 36/161 lượt (22,4%). Tỷ lệ này phản ánh bốn tài liệu đã đọc, có câu lặp và chưa xác minh độ đại diện cho kỳ thi sắp tới.

## 3. Trọng tâm luyện Chương 4–5

Giữ [thứ tự học 29 chặng](THU_TU_HOC_CUOI_KY.md), tăng thời lượng thực hành ở các chủ đề xuất hiện nhiều hoặc đòi hỏi nhiều thao tác:

- **IPv4, subnet, CIDR, địa chỉ hợp lệ** (bước 6, 39 lượt): tính mask/prefix, network/broadcast, nhận diện cùng mạng, chia mạng theo số host. Một số câu dùng phân lớp A/B/C cũ hoặc lệnh thực hành, cần ghi rõ quy ước.
- **Switch, bảng MAC và broadcast/collision domain** (bước 27, 15 lượt): theo dõi bảng qua từng frame, chọn cổng, flood/forward/filter; phân biệt switch/router và miền quảng bá/va chạm.
- **Dijkstra** (bước 10, 9 lượt): khởi tạo, cập nhật bảng, dựng cây, xác định chi phí/next hop, có câu tự luận CK03 C41.
- **IPv4 header, MTU/phân mảnh** (bước 5, 8 lượt): tính payload, total length, MF, offset; đọc giả thiết hai mảnh đầu đầy MTU khi suy ngược MTU.
- **MAC/IP qua router** (bước 25, 8 lượt): xác định 4 địa chỉ trên từng link, ARP tìm next hop nào. Bổ sung bài ARP (bước 24, 6 lượt).
- **CRC, parity và kiểm lỗi** (bước 18–19, 8 lượt), **longest-prefix** (bước 3, 5 lượt), **DHCP/NAT** (bước 7–8, 8 lượt), **RIP/OSPF** (bước 12–13, 4 lượt) và **CSMA/CD** (bước 22, 3 lượt): luyện thao tác theo đúng giả thiết trong slide và đề.
- **Ethernet** (bước 26, 6 lượt): luyện frame, xử lý lỗi và môi trường truyền. Nhiều câu CK03 là cáp/đầu nối và thuật ngữ kiểu cũ, khác phạm vi chi tiết trong slide.

Các bước 2, 4, 11, 14–16, 28–29 chưa thấy câu được gán chính trong bốn đề. Vẫn học theo lộ trình slide, trong đó DV là nền để hiểu RIP và Ch5 cuối chương dùng lại các giao thức đã học. 

### Câu tham chiếu theo từng bước

Mã dạng `CK01 C5` nghĩa là câu thứ 5 (vị trí xuất hiện) trong CK01. Tra trang và ghi chú cụ thể trong JSON từng đề ở [thư mục đối chiếu](../../tmp/study_audit_cuoi_ky/README.md). Một câu giao thoa chỉ xuất hiện tại một bước chính để thống kê.

| Bước | Chủ đề chính | Lượt | Câu tham chiếu (số vị trí) |
|---:|---|---:|---|
| 1 | Tổng quan tầng mạng | 1 | CK03 8 |
| 2 | VC/datagram | 0 | — |
| 3 | Router và forwarding | 5 | CK01 5, 25 · CK03 12, 26 · CK04 12 |
| 4 | Switching fabric, hàng đợi | 0 | — |
| 5 | IPv4 header, MTU, phân mảnh | 8 | CK01 27 · CK02 32–33 · CK03 9 · CK04 29–31, 36 |
| 6 | IPv4, subnet, CIDR | 39 | CK01 1–2, 4, 7, 11, 13, 17, 22, 26, 35 · CK02 1, 5, 13–14, 16, 29–31, 39 · CK03 3–4, 6, 10, 14–16, 19, 21, 23, 31, 33 · CK04 2, 4, 8, 10–11, 16, 32, 35 |
| 7 | DHCP và cấp phát địa chỉ | 4 | CK01 9, 12 · CK02 15 · CK03 27 |
| 8 | NAT | 4 | CK01 18, 40 · CK02 12 · CK04 9 |
| 9 | ICMP/traceroute/IPv6 | 1 | CK01 19 |
| 10 | Dijkstra | 9 | CK01 32–34 · CK02 23–25 · CK03 41 · CK04 13–14 |
| 11 | Distance vector | 0 | Liên quan RIP ở bước 12 |
| 12 | AS, RIP | 3 | CK02 6 · CK03 30 · CK04 18 |
| 13 | OSPF, BGP | 1 | CK04 17 |
| 14 | SDN/OpenFlow | 0 | — |
| 15 | Quản lý mạng | 0 | — |
| 16 | Broadcast/multicast routing | 0 | — |
| 17 | Dịch vụ tầng liên kết | 1 | CK03 38 |
| 18 | Parity/checksum | 4 | CK01 6, 21 · CK02 2, 40 |
| 19 | CRC | 4 | CK01 36 · CK02 34 · CK04 25–26 |
| 20 | Đa truy cập/phân hoạch | 1 | CK03 24 |
| 21 | ALOHA | 1 | CK04 6 |
| 22 | CSMA/CD | 3 | CK01 24 · CK02 4 · CK03 2 |
| 23 | Taking turns, DOCSIS | 1 | CK02 7 |
| 24 | MAC, ARP | 6 | CK01 3 · CK02 10, 35 · CK03 13, 20 · CK04 22 |
| 25 | IP/MAC qua router | 8 | CK01 38–39 · CK02 37–38 · CK04 33–34, 39–40 |
| 26 | Ethernet | 6 | CK03 11, 25, 34, 37, 39 · CK04 38 |
| 27 | Switch và bảng MAC | 15 | CK01 14, 16, 37 · CK02 3, 20–22 · CK03 1, 7, 17–18, 22 · CK04 7, 20–21 |
| 28 | VLAN/trunk | 0 | — |
| 29 | Tổng hợp yêu cầu web | 0 | Kiến thức giao thoa Ch1–5 |
| **Tổng** | | **125** | |

## 4. Các lượt câu thuộc Chương 1–3

| Chương | Lượt | Dạng xuất hiện |
|---|---:|---|
| Ch1 | 7 | Trễ truyền/lan truyền, store-and-forward, Wi-Fi, thứ tự tầng OSI và tầng xử lý của router |
| Ch2 | 11 | HTTP, request/header và mã status, cookie, DNS RR, port dịch vụ, FTP/HTTPS, yêu cầu ứng dụng và nhận diện giao thức |
| Ch3 | 18 | TCP handshake, Seq/ACK, flow control, cửa sổ, ghép/phân kênh, UDP/TCP, checksum, điều khiển tắc nghẽn |

Trong 18 lượt Ch3 có **9 lượt TCP điều khiển tắc nghẽn** (CK01 C28–30, CK02 C18 và C26–28, CK04 C19 và C37). T3 tr. 96–102 từng nằm ngoài phạm vi giữa kỳ, chưa được xác nhận nằm trong phạm vi thi cuối kỳ. Các câu này là bằng chứng cần hỏi lại phạm vi khi có thông báo. Có thể mở bài riêng về cwnd, ssthresh, Slow Start, Congestion Avoidance và Fast Recovery theo T3 nếu người học yêu cầu. CK03 C36 hỏi đầy đủ 7 tầng OSI, khác mô hình Internet 5 tầng đã dùng trong phần học giữa kỳ.

Khi người học yêu cầu ôn Ch1–3, dùng [mốc kết thúc giữa kỳ](../../memory/moc-ket-thuc-giua-ky.md) và nhật ký chương để chọn câu phù hợp với phần từng học và điểm yếu còn lưu. [Hồ sơ câu trùng và biến thể](../../tmp/study_audit_cuoi_ky/exam_overlap.md) phân biệt nội dung trùng với đề giữa kỳ đã chọn và câu cùng dạng.

## 5. Phân bổ thời gian

Quỹ cơ sở 2–3 giờ/ngày, tiếp tục khoảng 10 buổi/1.100 phút học của lộ trình hiện tại. Giữ chặng và số bước đang dùng; chặng được tính hoàn thành sau tự kiểm và chữa.

- Trong các buổi có thêm giờ, dành thời gian làm câu tham chiếu phù hợp chặng đang học, đặc biệt subnet/CIDR, phân mảnh, Dijkstra, CRC, IP/MAC và switch. Luyện một bài đơn giản tự soạn trước, rồi một câu từ PDF hoặc một chuỗi câu cùng sơ đồ.
- Sau Ch4, có thể chọn một lượt 30–45 phút làm các câu về IP/subnet/forwarding/routing, sau đó chữa các lỗi. Sau Ch5, chọn một lượt 30–45 phút về MAC/ARP, switch và kiểm lỗi. Có thể ghép các lượt vào giờ tăng cường thay vì đặt thêm ngày cố định.
- Khi có yêu cầu luyện đề tổng hợp, dùng thời gian in trong đề làm mốc tham khảo, chọn đề chưa xem nhiều và không công bố đáp án trước khi người học làm. CK03 có cả câu tự luận và đáp án đánh dấu trên nguồn, phù hợp tra câu hỏi riêng hơn để tự luyện.

Hiện chưa có ngày thi, số câu dự kiến hay phạm vi chính thức. Khi nhận thông tin đó, cân lại thời gian và nội dung cần tập trung.

## 6. Câu đề cần đọc hoặc làm rõ trước khi chữa

- Đề in sai nhãn hoặc khó xác định dữ kiện: CK01 vị trí 20 in Câu 40; CK01 C14 lựa chọn có ký tự thiếu/thừa; CK01 C39 điểm được hỏi không nằm trên đường dữ kiện minh họa; CK02 C19 kích thước gói và các phương án có dấu hiệu không nhất quán; CK04 C9 bảng NAT có mâu thuẫn với danh sách host trong câu dẫn.
- Câu thiếu giả thiết hoặc dùng quy ước cũ: số subnet usable theo classful, MTU suy từ fragment thứ ba, cách hiểu end-to-end ở CK04 C28, thay router bằng switch ở CK04 C34, độ dài bộ sinh CRC và burst error.
- Các lệnh Windows (ipconfig/route/arp), mô hình classful, cáp/đầu nối Ethernet ở một số câu CK01–03 có chi tiết chưa được trình bày đầy đủ trong T4–T5. Khi học đến đây dựa trước hết vào slide, ghi nhãn phần bổ sung nếu cần đối chiếu nguồn chính thống để làm rõ.

Các câu và lưu ý trên được ghi chi tiết theo trang trong bản phân loại từng PDF. Khi dùng câu có hình, mở trang PDF gốc hoặc ảnh render đối chiếu.
