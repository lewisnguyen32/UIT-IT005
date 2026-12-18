# Thứ tự học cuối kỳ môn Nhập môn Mạng máy tính

Lộ trình hiện tại bám toàn bộ hai PDF Chương 4–5 người học cung cấp, dành cho người mới học với quỹ 2–3 giờ/ngày. Thứ tự dựa trên sự phụ thuộc giữa các kiến thức trong slide. Bốn đề cuối kỳ do người học bổ sung chưa xác minh năm/độ chính thức; xem [kế hoạch ôn theo đề tham chiếu](KE_HOACH_ON_CUOI_KY.md) để chọn câu luyện và phân bổ giờ tăng cường. Phạm vi thi chi tiết chưa chốt. Mọi trang dưới đây là **trang PDF tính từ 1**.

Học Chương 4 trước Chương 5. Trong mỗi bước, chia nội dung thành các phần nhỏ, giải thích bằng ví dụ và sơ đồ, làm câu tự kiểm rồi chữa. Số phút là ước lượng học và chữa trong bước, có thể kéo dài tùy mức độ hiểu.

## 1. Danh sách học theo thứ tự

### Chương 4 – Tầng mạng (Network Layer)

| Bước | Phần | Trang T4 | Phút | Tóm tắt cần hiểu và việc phải làm |
|---:|---|---|---:|---|
| 1 | Tổng quan tầng mạng, data plane và control plane | 1–12 | 30 | Biết vai trò tầng mạng ở host/router, forwarding và routing khác nhau thế nào, mạng cung cấp dịch vụ gì. Vẽ hành trình datagram từ nguồn tới đích, chỉ ra quyết định local và quyết định toàn mạng. |
| 2 | Mạng mạch ảo và mạng datagram | 13–21 | 35 | Hiểu thiết lập/kết thúc mạch ảo, bảng VC, đổi số VC qua từng link, chuyển tiếp theo địa chỉ đích của mạng datagram. So sánh thông tin router giữ và đường đi của các gói. |
| 3 | Cấu trúc router, cổng vào và longest-prefix match | 22–30 | 45 | Vẽ cổng vào, switching fabric, cổng ra và bộ xử lý định tuyến. Đọc bảng chuyển tiếp, chọn tiền tố khớp dài nhất và trường hợp mặc định; luyện trên địa chỉ nhị phân. |
| 4 | Switching fabric, hàng đợi và lập lịch | 31–46 | 35 | So sánh chuyển mạch qua bộ nhớ, bus và mạng liên kết. Hiểu HOL blocking, nghẽn cổng ra, kích thước và quản lý bộ đệm (drop, đánh dấu tắc nghẽn). Mô phỏng FIFO, priority, round robin; tính tỉ phần dịch vụ theo trọng số WFQ. Liên hệ phân bổ tài nguyên với tính trung lập mạng. |
| 5 | IPv4 datagram, MTU và phân mảnh | 47–51 | 40 | Đọc các trường header, tính phần dữ liệu từ total length. Chia datagram theo MTU, xác định length, ID, MF, offset và nơi ghép mảnh. |
| 6 | Địa chỉ IPv4, subnet và CIDR | 52–57 | 55 | Tách phần mạng/host theo độ dài prefix, đọc dạng a.b.c.d/x, nhận diện interface cùng subnet. Tính netmask, địa chỉ mạng và dải địa chỉ host ở mạng IPv4 thông thường. |
| 7 | DHCP, cấp phát địa chỉ và định tuyến phân cấp | 58–69 | 45 | Theo dõi Discover/Offer/Request/ACK trong ví dụ DHCP, thông tin cấu hình host nhận được. Hiểu cấp phát khối địa chỉ, gộp tuyến (route aggregation) và tuyến cụ thể hơn. |
| 8 | NAT | 70–74 | 35 | Vẽ bảng ánh xạ IP/port phía trong–ngoài, theo mũi tên gói đi/gói về để xác định cặp địa chỉ và cổng thay đổi. Liên hệ mô hình nhiều host dùng chung một địa chỉ công cộng. |
| 9 | ICMP, traceroute, IPv6 và tunneling | 75–82 | 30 | Hiểu chức năng thông báo của ICMP và cơ chế TTL trong ví dụ UDP traceroute của slide. So sánh header và địa chỉ IPv4/IPv6, biết mục đích đóng gói IPv6 qua vùng IPv4. |
| 10 | Đồ thị mạng, link-state và Dijkstra | 83–97 | 50 | Phân biệt thuật toán tập trung/phân tán, biểu diễn chi phí liên kết. Tự lập bảng N', D(v), p(v), dựng đường chi phí thấp nhất và suy ra next hop của router nguồn. |
| 11 | Distance vector và Bellman–Ford | 98–118 | 55 | Tính một vòng cập nhật vector khoảng cách từ các láng giềng; theo dõi các vòng khi chi phí link thay đổi. Hiểu hội tụ, count-to-infinity và so sánh LS với DV. |
| 12 | Hệ tự trị (AS), định tuyến nội miền/liên miền và RIP | 119–128 | 35 | Hiểu vì sao mạng tổ chức thành AS, phạm vi intra-AS/inter-AS. Nhận diện RIP, metric hop, cập nhật bảng, giới hạn số hop và poison reverse theo slide. |
| 13 | OSPF và BGP | 129–133 | 35 | Gắn OSPF với link-state, định tuyến nội AS và phân cấp area/backbone. Hiểu BGP quảng bá khả năng đi tới các prefix, lựa chọn theo chính sách định tuyến; phân biệt vai trò eBGP/iBGP theo mô hình nguồn. |
| 14 | SDN và OpenFlow | 134–155 | 45 | Hiểu điều khiển tập trung về logic, controller, thiết bị chuyển tiếp và giao diện. Đọc vai trò bảng luồng, hành động chuyển tiếp, ví dụ tương tác và các thông điệp OpenFlow trong slide. |
| 15 | Quản lý mạng, SNMP, NETCONF và YANG | 156–165 | 30 | Xác định managing entity, managed devices, thông tin quản lý; so sánh chức năng quản lý và cấu hình, mô hình hóa dữ liệu theo slide. |
| 16 | Broadcast, multicast và tổng kết Ch4 | 166–172 | 35 | Phân biệt gửi đến tất cả nút với gửi đến một nhóm; hiểu flooding có kiểm soát, RPF, spanning tree và các cách xây dựng cây multicast (shortest path, reverse path, Steiner, center-based). Tự tóm tắt các cơ chế tầng mạng và chữa lỗi còn vướng. |

### Chương 5 – Tầng liên kết và mạng cục bộ (Link Layer & LAN)

| Bước | Phần | Trang T5 | Phút | Tóm tắt cần hiểu và việc phải làm |
|---:|---|---|---:|---|
| 17 | Tổng quan tầng liên kết, dịch vụ, NIC | 1–10 | 25 | Phân biệt truyền frame qua một liên kết với truyền datagram từ nguồn tới đích. Hiểu dịch vụ tầng liên kết và NIC, half/full duplex; vẽ thao tác đóng/mở frame tại hai đầu. |
| 18 | Phát hiện lỗi, parity và checksum | 11–14 | 35 | Phân biệt phát hiện/sửa lỗi, parity một chiều/hai chiều và Internet checksum. Tính trên chuỗi bit nhỏ, giải thích điều kiện phát hiện hay sửa lỗi. |
| 19 | CRC | 15–16 | 45 | Xác định D, G, r, R; thực hiện phép chia modulo-2 bằng XOR, tìm phần dư, tạo chuỗi gửi và kiểm tra phía nhận. |
| 20 | Đa truy cập và phân hoạch kênh TDMA/FDMA | 17–23 | 30 | Phân biệt liên kết point-to-point/broadcast, vì sao cần MAC và tiêu chí chia sẻ kênh lý tưởng R/M. So sánh chia theo thời gian, tần số và cách dùng tài nguyên khi số nút hoạt động thay đổi. |
| 21 | Truy cập ngẫu nhiên, Slotted ALOHA và Pure ALOHA | 24–28 | 35 | Hiểu va chạm, truyền lại ngẫu nhiên, điều kiện các khe đồng bộ. Tính xác suất đúng một nút truyền thành công trong mô hình và hiệu suất ALOHA theo giả thiết của slide. |
| 22 | CSMA, CSMA/CD và backoff | 29–33 | 45 | Giải thích lắng nghe kênh, va chạm do trễ lan truyền, phát hiện va chạm và jam signal. Theo dõi một lần backoff, tính miền K, thời gian đợi theo số lần va chạm và tốc độ bit, tính hiệu suất CSMA/CD theo giả thiết tr. 32–33. |
| 23 | Taking turns, polling/token và DOCSIS | 34–39 | 30 | So sánh ưu/nhược điểm polling, token, phân hoạch kênh và truy cập ngẫu nhiên. Nhận diện FDM/TDM trong DOCSIS, khe upstream được cấp hoặc tranh chấp và MAP frame downstream. |
| 24 | Địa chỉ MAC và ARP trong cùng subnet | 40–47 | 40 | Phân biệt IP và MAC, địa chỉ MAC unicast/broadcast, bảng ARP và thời gian tồn tại. Vẽ ARP request/reply để tìm MAC cho một IP trên liên kết cục bộ. |
| 25 | Truyền datagram qua router, địa chỉ MAC/IP | 48–53 | 40 | Lập bảng IP nguồn/đích và MAC nguồn/đích trên từng link qua router trong mô hình không NAT. Xác định next hop, ARP tìm MAC của ai và nơi đổi frame. |
| 26 | Ethernet | 54–60 | 30 | Đọc cấu trúc Ethernet frame, preamble, địa chỉ, type, data và CRC. Hiểu dịch vụ không kết nối, không tin cậy, phát hiện lỗi và cách Ethernet chuyển từ môi trường chia sẻ sang mạng chuyển mạch. |
| 27 | Switch, tự học địa chỉ MAC, lọc/chuyển tiếp | 61–77 | 45 | Theo dõi switch học MAC nguồn, tra MAC đích, forward/filter/flood, timeout bảng và đường đi qua nhiều switch. Phân biệt switch với router và các miền va chạm. |
| 28 | VLAN và trunk | 78–84 | 30 | Vẽ nhóm cổng thuộc VLAN, giải thích tách miền quảng bá, VLAN mở rộng qua nhiều switch và thẻ 802.1Q. Xác định khi nào cần định tuyến giữa VLAN. |
| 29 | Tổng hợp một lần truy cập web và tổng kết Ch5 | 85–119 | 35 | Tái dựng luồng DHCP, ARP, DNS, TCP, HTTP và quan hệ phụ thuộc giữa các khâu. T5 tr. 89–96 minh họa DHCP request/ACK rút gọn, liên hệ luồng DORA ở T4. Theo dõi IP/MAC qua các link và làm sơ đồ liên tầng. |

## 2. Mốc tự kiểm và tính tiến độ

- Sau bước 3–4, tự chọn đúng cổng chuyển tiếp theo longest-prefix match, giải thích nơi gói có thể bị hàng đợi, tính tỉ phần dịch vụ WFQ và truy vết FIFO/priority/RR.
- Sau bước 8–9, đọc được IPv4 header, phân mảnh/offset, subnet/CIDR, DHCP và cách NAT đổi địa chỉ/cổng.
- Sau bước 11, lập được bảng Dijkstra và cập nhật distance vector theo chi phí của láng giềng.
- Sau bước 16, phân biệt được các chức năng routing trong AS/giữa AS, SDN, quản lý mạng và gửi broadcast/multicast.
- Sau bước 19, làm được bài parity/checksum/CRC từ dữ kiện bit.
- Sau bước 23, so sánh được các họ giao thức MAC, tính được xác suất ALOHA và giải bài CSMA/CD về backoff, hiệu suất theo giả thiết.
- Sau bước 25, điền được IP và MAC đúng theo từng link khi có router.
- Sau bước 28–29, suy ra được bảng switch, luồng frame/VLAN và mô tả được chuỗi giao thức khi truy cập web.

Chương 4 có **16 chặng cơ sở** (bước 1–16). Chương 5 có **13 chặng cơ sở** (bước 17–29). Mỗi chặng có trọng số bằng nhau trong từng chương. Một chặng được tính hoàn thành khi đã học, làm tự kiểm và chữa. Ghi mức thành thạo, phần còn sai và câu chưa trả lời theo quy tắc trong AGENTS.md. Khi phần khó cần nhiều lượt, lưu chặng đang dừng để buổi sau học tiếp.

Các bài tự kiểm là câu tự soạn bám slide hoặc câu luyện từ bốn đề tham chiếu. Ghi rõ loại câu, mã đề, vị trí và trang PDF khi dùng câu thuộc đề. Khi đang chờ người học trả lời, tiếp tục theo bộ câu đã đưa.

## 3. Nhịp học tham khảo

Ước tính tổng 1.100 phút học (18 giờ 20 phút), gồm tự kiểm và chữa, chia thành khoảng 10 buổi. Đây là lịch tham khảo để phân bổ thời gian; điều chỉnh theo giờ thực tế, mức nắm bài và yêu cầu của người học.

| Buổi | Bước | Trọng tâm | Phút học | Kèm 10 phút nghỉ |
|---:|---|---|---:|---:|
| 1 | 1–3 | Mô hình tầng mạng, VC và bảng chuyển tiếp | 110 | 120 phút |
| 2 | 4–6 | Router, phân mảnh, địa chỉ và subnet | 130 | 140 phút |
| 3 | 7–9 | DHCP, NAT, ICMP và IPv6 | 110 | 120 phút |
| 4 | 10–11 | Dijkstra và Bellman–Ford | 105 | 115 phút |
| 5 | 12–14 | Routing trong Internet và SDN | 115 | 125 phút |
| 6 | 15–17 | Quản lý mạng, multicast và mở đầu tầng liên kết | 90 | 100 phút |
| 7 | 18–20 | Kiểm tra lỗi, CRC và phân hoạch kênh | 110 | 120 phút |
| 8 | 21–23 | ALOHA, CSMA/CD và luân phiên | 110 | 120 phút |
| 9 | 24–26 | MAC, ARP, IP qua router và Ethernet | 110 | 120 phút |
| 10 | 27–29 | Switch, VLAN và tổng hợp truy cập web | 110 | 120 phút |

Nếu chỉ có đúng 2 giờ, có thể chuyển phần chưa học của buổi 2 hoặc 5 sang buổi tiếp theo. Nếu có thêm giờ, ưu tiên tự làm và chữa bài tính subnet/CIDR, bảng MAC/switch, Dijkstra, phân mảnh IP, ARP/IP/MAC, CRC và các chủ đề trong [kế hoạch theo đề tham chiếu](KE_HOACH_ON_CUOI_KY.md). Ôn thêm Ch1–3 khi người học yêu cầu; bước 29 có liên hệ lại kiến thức cũ cần cho sơ đồ tổng hợp.

## 4. Lưu ý khi đọc nguồn

- T4 tr. 27–30 trình bày khớp tiền tố dài nhất; kiểm tất cả prefix khớp trước khi chọn. T4 tr. 50–51 có ví dụ phân mảnh với MTU, offset đo theo đơn vị khối 8 byte và length gồm cả header. Đọc hình gốc khi tính.
- T4 tr. 93 có bảng Dijkstra và đồ thị, tr. 98 có công thức Bellman–Ford. Tách chi phí đường đi với next hop và ghi rõ giả thiết khi bằng chi phí.
- T5 tr. 15–16 có phép chia CRC theo XOR, cần đọc đúng từng bit trong hình. T5 tr. 76 và 88 chủ yếu là sơ đồ LAN và laptop kết nối qua DHCP; bản text thiếu các chi tiết liên kết.
- T5 tr. 48–53 mô tả IP/MAC đi qua router, tr. 83 mô tả trunk VLAN. Khi giảng, lần theo từng mũi tên và từng cổng trong hình.
- Những chỗ slide có chữ mơ hồ hoặc hình nhiều số liệu được ghi thêm tại các bản đối chiếu [Ch4](../../tmp/study_audit_cuoi_ky/ch4_analysis.md) và [Ch5](../../tmp/study_audit_cuoi_ky/ch5_analysis.md). Khi cần, kiểm lại đúng trang trong PDF gốc.

## 5. Tài liệu liên quan

- [T4 – Chương 4 – Tầng Network](<../../Lý thuyết/Chương 4 - Tầng Network.pdf>)
- [T5 – Chương 5 – Tầng liên kết và mạng cục bộ](<../../Lý thuyết/Chương 5 - Tầng liên kết và mạng cục bộ.pdf>)
- [Nguồn và phạm vi cuối kỳ](../../memory/nguon-va-pham-vi-cuoi-ky.md)
- [Dữ liệu đọc và đối chiếu cuối kỳ](../../tmp/study_audit_cuoi_ky/README.md)
- [Kế hoạch cuối kỳ theo bốn đề tham chiếu](KE_HOACH_ON_CUOI_KY.md)
- [Thứ tự học giữa kỳ](<../Giữa Kỳ/THU_TU_HOC_NMMMT.md>)
- [Mốc học hiện tại](../../memory.md)

Khi có thêm đề hoặc phạm vi thi do người học cung cấp, cập nhật kế hoạch theo thông tin đó. Phạm vi đã chốt của giữa kỳ lưu trong hồ sơ giữa kỳ.
