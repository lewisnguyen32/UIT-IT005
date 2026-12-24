# Thứ tự học cuối kỳ môn Nhập môn Mạng máy tính

Lộ trình cập nhật ngày 21/12/2026 theo tài liệu và sơ đồ LMS người học bổ sung, T4–T5 và bốn đề cuối kỳ tham chiếu. Quỹ học 2–3 giờ/ngày. T4 vẫn là nguồn chính cho Ch4, hai PDF chia mạng con LMS bổ sung bước 6. Với Ch5, ưu tiên các PDF LMS 5.1–5.5 và tra T5 bản đầy đủ khi cần hình hoặc chi tiết luyện đề. Nguồn, mã tệp và căn cứ phạm vi xem [hồ sơ cuối kỳ](../../memory/nguon-va-pham-vi-cuoi-ky.md). Cấu trúc đề chuẩn người học chốt ngày 24/12/2026: 40 câu, 75 phút; Ch1–3 10–15 câu, Ch4–5 25–30 câu. CK01–CK04 chưa xác minh năm/độ chính thức. Mọi trang dưới đây là **trang PDF tính từ 1**.

> **Cập nhật 24/12/2026:** phạm vi theo [giới hạn ôn tập và đề tham khảo CK05](../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận), người học cho biết đã được thầy cô xác nhận. Khi có chỗ khác nhau thì theo giới hạn này. Thi 1.4–1.5, 2.1–2.4, hết Ch3 (3.1–3.6), Ch4 và 5.2–5.4 theo ghi chú. Phần Ch1–3 ở [mục 6](#6-ôn-chương-13-theo-giới-hạn-được-xác-nhận).

- **`*` = kiến thức tham khảo / đọc thêm / không thi theo phạm vi ôn hiện tại.** Dấu sau số bước đánh dấu cả bước, dấu sau tên chủ đề đánh dấu riêng phần đó. Bước 2\* và 4\* đã được học, giữ kết quả và số bước cũ; không ôn lại. Bước 14\*–16\* tạm rút khỏi phần học chính theo LMS, sơ đồ và đề tham chiếu; giới hạn 24/12/2026 cũng không nêu các phần này. Bước 29\* bỏ khỏi phần học chính vì mục 5.5 không có trong giới hạn.
- **`**` = có trên LMS nhưng chưa có câu được gán chính trong bốn đề tham chiếu.** Vẫn học và tính vào tiến độ nội dung chính. Bước 11\*\*, 28\*\* thuộc nhóm này; giới hạn có nêu mục 4.4 và VLAN ở 5.4.
- Giữ số thứ tự 1–29 để tra lại lịch sử học và câu đề. [Kế hoạch theo đề tham chiếu](KE_HOACH_ON_CUOI_KY.md) cho biết số lượt và các dạng cần luyện thêm.

Học Chương 4 trước Chương 5. Trong mỗi bước, chia nội dung thành các phần nhỏ, giải thích bằng ví dụ và sơ đồ, làm câu tự kiểm rồi chữa. Số phút là ước lượng học và chữa trong bước, có thể kéo dài tùy mức độ hiểu.

## 1. Danh sách học theo thứ tự

### Chương 4 – Tầng mạng (Network Layer)

| Bước | Phần | Nguồn (trang PDF) | Phút | Tóm tắt cần hiểu và việc phải làm |
|---:|---|---|---:|---|
| 1 | Tổng quan tầng mạng, data plane và control plane | T4 1–12 | 30 | Biết vai trò tầng mạng ở host/router, forwarding và routing, dịch vụ best effort. |
| 2\* | Mạng mạch ảo và mạng datagram | T4 13–21 | 35 (đã học) | Giữ bài đã học về thiết lập mạch ảo, bảng VC và datagram. Người học xác nhận VC không có trong bài LMS. |
| 3 | Router và longest-prefix match | T4 22–30 | 45 | Tập trung chức năng router, forwarding, tra bảng chuyển tiếp bằng tiền tố khớp dài nhất và tuyến mặc định; luyện cả nhị phân lẫn CIDR thập phân. Chi tiết switching fabric nằm ở bước 4\*. |
| 4\* | Switching fabric, hàng đợi và lập lịch | T4 31–46 | 35 (đã học) | Giữ bài đã học về memory/bus/interconnection, HOL, bộ đệm, FIFO, priority, RR, WFQ. Người học xác nhận switching fabric không có trong bài LMS; không ôn lại phần này. |
| 5 | IPv4 datagram, MTU và phân mảnh | T4 47–51 | 40 | Đọc header, tính payload từ total length; chia mảnh theo MTU, ID, MF, offset, nơi ghép mảnh; luyện suy ngược từ offset. |
| 6 | Địa chỉ IPv4, subnet, CIDR và chia mạng theo lớp | T4 52–57; LMS4_SUBNET 4–14; LMS4_SUBNET_BT 4–12; sơ đồ Ch4 | 95 (đã giảng cả phần bổ sung) | Giữ phần đã học về IP/interface, prefix, mask, network/broadcast, dải host. **Phần bổ sung (đã giảng 21/12/2026, bỏ qua tự kiểm):** phân lớp A/B/C và prefix mặc định, loopback, dải multicast lớp D; network_id/subnet_id/host_id, mượn bit và số subnet 2^s, host 2^h−2. Chọn mask thỏa đồng thời số subnet và số host, liệt kê dải, chia cấp tiếp. Còn 5 câu tự kiểm theo hai PDF LMS, làm khi ôn lại. |
| 7 | DHCP, cấp phát địa chỉ và định tuyến phân cấp | T4 58–69 | 45 | Theo dõi DORA, IP/port, mask, gateway, DNS; giữ phần cấp phát khối, gộp tuyến và tuyến cụ thể hơn đã học làm nền LPM. |
| 8 | NAT | T4 70–74 | 35 | Ba dải private, địa chỉ công cộng, bảng ánh xạ IP/port LAN–WAN, xác định nguồn/đích gói đi/gói về. |
| 9 | ICMP, traceroute, IPv6 | T4 75–82 | 30 | Ping, UDP traceroute/TTL, ICMP 8/0, 0/0, 11/0, 3/3; so sánh địa chỉ/header IPv4 và IPv6. Giữ phần tunneling đã học như kiến thức nền. **Theo giới hạn, IPv6 cần: tại sao, số bit, cấu trúc địa chỉ**; phần cách viết/cấu trúc địa chỉ chưa thấy trong T4 tr. 77–82, bổ sung ngắn khi ôn và ghi rõ nguồn. |
| 10 | Đồ thị mạng, link-state và Dijkstra | T4 83–97 | 50 | Biểu diễn chi phí liên kết, lập bảng N', D(v), p(v), dựng đường chi phí thấp nhất và next hop; luyện kỹ bài Dijkstra trong đề tham chiếu. |
| 11\*\* | Distance vector và Bellman–Ford | T4 98–118 | 55 | Tính vòng cập nhật vector khoảng cách từ láng giềng, hội tụ, count-to-infinity, so sánh LS/DV. LMS, sơ đồ nêu rõ; nền tảng để hiểu RIP. |
| 12 | AS (khái quát), định tuyến nội miền và RIP | T4 119–128 | 35 | Giới thiệu ngắn AS, intra-AS/inter-AS làm bối cảnh. Tập trung RIP, distance vector, metric hop, cập nhật bảng, giới hạn số hop và poison reverse. |
| 13 | OSPF; BGP (chi tiết)\* | T4 129–133; LMS5_5 tr. 6 (nhận diện tên BGP) | 25 | Tập trung OSPF, link-state/Dijkstra, định tuyến nội AS và chi phí đường đi; CK04 C17 hỏi OSPF. BGP chỉ nhận diện tên/vai trò liên miền ở mức tổng quan; chi tiết lựa chọn chính sách, eBGP/iBGP\* đọc thêm. |
| 14\* | SDN và OpenFlow | T4 134–155 | 45 (đọc thêm) | Controller, thiết bị chuyển tiếp, bảng luồng, OpenFlow. Chưa thấy phần học tương ứng trong LMS/sơ đồ hoặc câu gán chính trong đề. |
| 15\* | Quản lý mạng, SNMP, NETCONF và YANG | T4 156–165 | 30 (đọc thêm) | Giám sát, cấu hình và mô hình dữ liệu quản lý mạng. Chưa thấy phần học tương ứng trong LMS/sơ đồ hoặc câu gán chính trong đề. |
| 16\* | Thuật toán broadcast và multicast routing | T4 166–172 | 35 (đọc thêm) | Flooding, RPF, spanning tree và cây multicast; chưa có căn cứ học sâu theo LMS/đề. Nhận diện địa chỉ broadcast và multicast ở bước 6 vẫn học. Tổng ôn Ch4 chuyển về sau bước 13. |

### Chương 5 – Tầng liên kết và mạng cục bộ (Link Layer & LAN)

| Bước | Phần | Nguồn (trang PDF) | Phút | Tóm tắt cần hiểu và việc phải làm |
|---:|---|---|---:|---|
| 17 | Tổng quan tầng liên kết, dịch vụ, NIC | LMS5_1 4–9; T5 1–10 | 25 | Hiểu truyền frame qua một liên kết, các dịch vụ tầng liên kết, NIC, half/full duplex; thao tác đóng/mở frame. |
| 18 | Phát hiện lỗi, parity và checksum | LMS5_2 2–4; T5 11–14 | 35 | Phát hiện/sửa lỗi, parity một chiều/hai chiều và Internet checksum. Tính trên chuỗi bit nhỏ; checksum có trên LMS dù chưa có câu riêng gán chính Ch5. |
| 19 | CRC | LMS5_2 5–6; T5 15–16 | 45 | Xác định D, G, r, R; chia modulo-2 bằng XOR, tìm phần dư, tạo chuỗi gửi và kiểm tra phía nhận. |
| 20 | Đa truy cập và phân hoạch kênh | LMS5_3 2–6, 19; T5 17–23, 39 | 30 | Point-to-point/broadcast, MAC; phân hoạch theo thời gian TDMA, tần số FDMA và mã. Nhận diện CDMA (Code Division Multiple Access, có CK03 C24; sơ đồ ghi CMD); không học thuật toán mã khi slide chưa triển khai. R/M ở mức ý nghĩa. |
| 21 | Truy cập ngẫu nhiên, Slotted ALOHA và Pure ALOHA | LMS5_3 7–10, 19; T5 24–28; sơ đồ Ch5 | 35 | Va chạm, truyền lại; tính xác suất thành công và hiệu suất Slotted ALOHA. Hiểu Pure ALOHA truyền bất kỳ lúc nào và vì sao hiệu suất thấp hơn (CK04 C6); suy diễn chi tiết công thức hiệu suất Pure ALOHA\* ở T5 tr. 28. Giới hạn: phân biệt được loại, không cần chi tiết; phần tính toán là tùy chọn. |
| 22 | CSMA, CSMA/CD và backoff | LMS5_3 7, 11–15, 19; T5 29–33 | 45 | Lắng nghe kênh, va chạm do trễ lan truyền, phát hiện va chạm và jam signal; binary exponential backoff, miền K, thời gian đợi theo bit time, hiệu suất CSMA/CD. **Trọng tâm của 5.3 theo giới hạn: CSMA/CD và CSMA/CA.** Slide chỉ nêu CSMA/CA dùng trong Wi-Fi 802.11, cơ chế cần bổ sung từ nguồn chính thống, ghi rõ là bổ sung. |
| 23 | Taking turns, polling/token; DOCSIS\* | LMS5_3 16–19; T5 34–39 | 25 | So sánh polling, token với phân hoạch và truy cập ngẫu nhiên, chỉ cần mức phân biệt. DOCSIS\* (T5 37–38) không có trang nội dung tương ứng trong LMS, không nêu ở sơ đồ hay câu đề; đọc thêm khi cần. |
| 24 | Địa chỉ MAC và ARP trong cùng subnet | LMS5_4 2–7; T5 40–47; sơ đồ Ch5 | 40 | IP/MAC, MAC 48 bit, 24 bit nhà sản xuất và 24 bit ID theo sơ đồ, MAC broadcast, bảng ARP và thời gian tồn tại. Vẽ ARP request/reply để tìm MAC từ IP. |
| 25 | Truyền datagram qua router, địa chỉ MAC/IP | LMS5_4 8–13; T5 48–53 | 40 | Lập bảng IP và MAC nguồn/đích trên từng link qua router trong mô hình không NAT. Xác định next hop, ARP tìm MAC của ai và nơi đổi frame. |
| 26 | Ethernet | LMS5_4 15–17; T5 54–60 | 30 | Bus/switched Ethernet, cấu trúc frame, preamble, MAC, type, data, CRC và loại frame lỗi. Luyện thêm câu về cáp, đầu nối, 10BASE-T/RJ45 theo đề tham chiếu khi có thời gian vì có 4 lượt CK03 ngoài chi tiết LMS. |
| 27 | Switch, tự học địa chỉ MAC, lọc/chuyển tiếp | LMS5_4 19–25; T5 61–77 | 45 | Học MAC nguồn, tra MAC đích, forward/filter/flood, timeout bảng, nhiều switch; phân biệt switch/router và miền va chạm. Dùng hình T5 đầy đủ cho bài tập. |
| 28\*\* | VLAN và trunk | LMS5_4 27–32; T5 78–84; sơ đồ Ch5 | 30 | Nhóm cổng VLAN, tách miền quảng bá, nối VLAN giữa nhiều switch bằng trunk và thẻ 802.1Q; khi nào cần định tuyến giữa VLAN. |
| 29\* | Tổng hợp một lần truy cập web và tổng kết Ch5 | LMS5_5 2–9; T5 85–119 | 35 (đọc thêm) | Tái dựng DHCP, ARP, DNS, TCP, HTTP và quan hệ phụ thuộc; liên hệ DHCP request/ACK rút gọn với DORA; theo dõi IP/MAC qua các link và vẽ sơ đồ liên tầng. |

## 2. Mốc tự kiểm và tính tiến độ

- Mốc tổng ôn 1–4 đã hoàn thành, giữ kết quả đã làm. Lần ôn sau tập trung forwarding/LPM; bước 2\* và 4\* được bỏ khỏi ôn chính.
- Mốc tổng ôn 5–9 đã hoàn thành theo nguồn cũ. Nội dung mới ở bước 6 (phân lớp, mượn bit, chia subnet đồng thời theo số subnet/host) đã giảng, người học yêu cầu bỏ qua tự kiểm; giữ 5 câu để ôn khi cần, không cần làm lại toàn bộ lượt tổng ôn.
- Sau bước 11\*\*, lập được bảng Dijkstra và cập nhật distance vector theo chi phí láng giềng.
- Sau bước 13, tổng ôn Ch4 theo phạm vi chính: IP/subnet, phân mảnh, DHCP/NAT/ICMP/IPv6, forwarding, Dijkstra/DV, RIP/OSPF. Có thể chuyển thẳng bước 17, bỏ bước 14\*–16\*.
- Sau bước 19, làm được bài parity/checksum/CRC từ dữ kiện bit.
- Sau bước 23, so sánh được các họ giao thức MAC, tính được xác suất ALOHA và giải bài CSMA/CD về backoff, hiệu suất theo giả thiết.
- Sau bước 25, điền được IP và MAC đúng theo từng link khi có router.
- Sau bước 28\*\*, suy ra bảng switch và luồng frame/VLAN.

Giữ **16 ID bước Ch4**, **13 ID bước Ch5** và tiến độ lịch sử. Phạm vi học chính hiện tại có **11 chặng Ch4** (1, 3, 5–13) và **12 chặng Ch5** (17–28), mỗi chặng có trọng số bằng nhau trong từng chương. Chỉ tính chặng hoàn thành khi đã học, tự kiểm và chữa toàn bộ nội dung chính theo nguồn mới. Tính đến 24/12/2026, Ch4 đạt 10/11 chặng (90,91%), lịch sử 12/16 (75%); Ch5 đạt 4/12 (33,33%); tổng 14/23 (60,87%). Mẫu số Ch5 giảm từ 13 xuống 12 do bước 29 chuyển sang `*`; phần ôn Ch1–3 theo dõi riêng. Bước 6 và 10 tính hoàn thành theo yêu cầu người học, dù phần bổ sung bước 6 và C2–4 bước 10 chưa tự kiểm. Ch4 còn bước 11\*\* (tạm hoãn, chưa giảng). Ch5 đã xong bước 17–20, đang ở bước 21. Các bước `*` không nằm trong mẫu số phạm vi chính, các bước `**` vẫn được tính. Mốc hiện tại xem [memory.md](../../memory.md).

Các bài tự kiểm là câu tự soạn bám slide hoặc câu luyện từ bốn đề tham chiếu. Ghi rõ loại câu, mã đề, vị trí và trang PDF khi dùng câu thuộc đề. Khi đang chờ người học trả lời, tiếp tục theo bộ câu đã đưa.

## 3. Nhịp học tham khảo

Ước tính phần học chính theo phạm vi mới là **910 phút (15 giờ 10 phút)** gồm Ch4 485 phút và Ch5 425 phút, chưa gồm ôn Ch1–3 ở mục 6. Không tính thời gian bước `*`; 70 phút của bước 2/4 đã học được ghi ở lịch sử. Phần còn lại tính đến 24/12/2026 khoảng **345 phút (5 giờ 45 phút)**, gồm bước 21–28 (290 phút) và bước 11\*\* tạm hoãn (55 phút), đã tính tự kiểm và chữa trong từng bước. Các câu tự kiểm đã bỏ qua ở bước 6 và 10, tổng ôn riêng, luyện đề tăng cường và nghỉ tính thêm.

Buổi 1–3 đã đi qua, trừ bước 11\*\* chuyển xuống cuối. Giữ số buổi cũ để dễ tra.

| Buổi còn lại (tham khảo) | Bước | Trọng tâm | Phút học | Kèm 10 phút nghỉ |
|---:|---|---|---:|---:|
| 4 | 21–23 | ALOHA, CSMA/CD, CSMA/CA và luân phiên | 105 | 115 phút |
| 5 | 24–26 | MAC, ARP, IP qua router và Ethernet | 110 | 120 phút |
| 6 | 27, 28\*\* | Switch và VLAN | 75 | 85 phút |
| Sau các bước quan trọng | 11\*\* | Distance vector và Bellman–Ford | 55 | 65 phút |
| **Tổng còn lại** | | | **345** | **385 phút** |

Tổng ôn Ch4 theo phạm vi chính làm khi người học yêu cầu. Ưu tiên thực hành subnet/CIDR, bảng MAC/switch, Dijkstra, phân mảnh IP, ARP/IP/MAC, CRC theo [kế hoạch đề tham chiếu](KE_HOACH_ON_CUOI_KY.md). Ch1–3 chiếm 10–15/40 câu theo cấu trúc chuẩn, nên cần dành buổi riêng theo mục 6 nhưng ưu tiên Ch4–5 (25–30 câu), thời điểm do người học chọn.

## 4. Lưu ý khi đọc nguồn

- T4 tr. 27–30 trình bày khớp tiền tố dài nhất; kiểm tất cả prefix khớp trước khi chọn. T4 tr. 50–51 có ví dụ phân mảnh với MTU, offset đo theo đơn vị khối 8 byte và length gồm cả header. Đọc hình gốc khi tính.
- T4 tr. 93 có bảng Dijkstra và đồ thị, tr. 98 có công thức Bellman–Ford. Tách chi phí đường đi với next hop và ghi rõ giả thiết khi bằng chi phí.
- LMS4_SUBNET tr. 5–14 và LMS4_SUBNET_BT tr. 4–12 là nguồn bổ sung bắt buộc cho classful và chia mạng. Tr. 10 của LMS4_SUBNET xác định số subnet là 2^s; số host dùng được 2^h−2. Ví dụ lớp B của LMS4_SUBNET_BT tr. 8–10 có nhiều số bit mượn thỏa điều kiện, slide chọn 5 bit để minh họa; phản ánh tiêu chí đề khi chọn phương án. Hai PDF tr. 2 chỉ là mục lục chung của T4.
- LMS5_2 tr. 5–6 có phép chia CRC; LMS5_3 tr. 10, 14–15 có công thức Slotted ALOHA, backoff và hiệu suất CSMA/CD. Kiểm hình gốc khi luyện tính. LMS5_4 tr. 8–13 mô tả IP/MAC qua router, tr. 31–32 có trunk/VLAN; lần theo từng mũi tên và cổng trên hình.
- Hai tệp 5.4 LAN và LAN2 giống hệt nhau theo SHA-256; chỉ cần đọc LMS5_4 một lần.
- Những chỗ slide có chữ mơ hồ hoặc hình nhiều số liệu được ghi thêm tại các bản đối chiếu [Ch4](../../tmp/study_audit_cuoi_ky/ch4_analysis.md) và [Ch5](../../tmp/study_audit_cuoi_ky/ch5_analysis.md). Khi cần, kiểm lại đúng trang trong PDF gốc.

## 5. Tài liệu liên quan

- [T4 – Chương 4 – Tầng Network](<../../Lý thuyết/Chương 4 - Tầng Network.pdf>)
- [T5 – Chương 5 – Tầng liên kết và mạng cục bộ](<../../Lý thuyết/Chương 5 - Tầng liên kết và mạng cục bộ.pdf>)
- [PDF và sơ đồ LMS mới](<../../Lý thuyết/LMS/>) — các mã LMS4_SUBNET, LMS4_SUBNET_BT, LMS5_1–LMS5_5 và liên kết từng file được liệt kê trong hồ sơ nguồn cuối kỳ.
- [Nguồn và phạm vi cuối kỳ](../../memory/nguon-va-pham-vi-cuoi-ky.md)
- [Dữ liệu đọc và đối chiếu cuối kỳ](../../tmp/study_audit_cuoi_ky/README.md)
- [Giới hạn ôn tập](<../../Cuối kỳ/IT005 - Giới hạn ôn tập cuối kỳ.jpg>) và [đề tham khảo CK05](<../../Cuối kỳ/CK-ThamKhao.pdf>)
- [Kế hoạch cuối kỳ theo đề tham chiếu](KE_HOACH_ON_CUOI_KY.md)
- [Thứ tự học giữa kỳ](<../Giữa Kỳ/THU_TU_HOC_NMMMT.md>)
- [Mốc học hiện tại](../../memory.md)

## 6. Ôn Chương 1–3 theo giới hạn được xác nhận

Không tính vào tiến độ 23 chặng Ch4–5. Các bước dưới đây dùng số bước của [lộ trình giữa kỳ](<../Giữa Kỳ/THU_TU_HOC_NMMMT.md>); lưu ý riêng cho cuối kỳ, bước 23 giữa kỳ **không còn bị loại**. Thứ tự là đề xuất, người học chọn thời điểm.

| Ưu tiên | Phần | Nguồn | Việc cần làm |
|---:|---|---|---|
| 1 | 3.6 TCP điều khiển tắc nghẽn (bước 23 giữa kỳ) | T3 96–102 | **Học mới:** AIMD, cwnd, ssthresh, Slow Start, Congestion Avoidance, Fast Recovery, phân biệt timeout với 3 ACK trùng, đọc đồ thị Reno. CK05 C4, C38–40; CK01–CK04 có 9 lượt. |
| 2 | 3.1–3.3 Dịch vụ, mux/demux, UDP, checksum (bước 14–16) | T3 5–34 | Ôn lại; CK05 có 10 câu thuộc nhóm này. |
| 3 | 3.4 rdt, Go-Back-N, Selective Repeat (bước 17–19) | T3 36–73 | Mỗi phiên bản rdt sửa vấn đề gì; so sánh GBN/SR. Không cần thuộc FSM. |
| 4 | 3.5 TCP (bước 20–22, 24) | T3 75–94; T3-TCP-2023 9–11 | Seq/ACK, rwnd, bắt tay/đóng kết nối; EstimatedRTT, DevRTT, TimeoutInterval. |
| 5 | 2.1–2.4 Ứng dụng, HTTP, mail, DNS (bước 6–12) | T2 3–77 | Cổng dịch vụ, TCP hay UDP, đọc thông điệp HTTP, DNS. Bỏ 2.5 socket programming (bước 13). |
| 6 | 1.4–1.5 Trễ, thông lượng, phân tầng (bước 3–5) | T1 46–67 | Công thức trễ, nút thắt, tầng và PDU. Không ôn riêng 1.1–1.3. |

Khi có thêm đề hoặc phạm vi thi do người học cung cấp, cập nhật kế hoạch theo thông tin đó. Phạm vi đã chốt của giữa kỳ lưu trong hồ sơ giữa kỳ.
