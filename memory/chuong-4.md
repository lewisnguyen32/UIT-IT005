# Chương 4 — nhật ký học và kết quả tự kiểm

[Mốc hiện tại](../memory.md) · [Nguồn T4](nguon-va-pham-vi-cuoi-ky.md)

## Bước 1 — 18/12/2026

- T4 tr. 1–12: đã giảng vai trò tầng mạng, forwarding/routing, data plane/control plane (định tuyến truyền thống và SDN), mô hình IP best-effort. Người học trước bài nhớ đúng ý thêm header khi chuyển message xuống segment; chưa kiểm lại toàn bộ Ch1.
- 4 câu tự kiểm tự soạn bám T4, đã trả lời và chữa:
  1. Host đích nhận datagram, bỏ header tầng mạng và chuyển phần dữ liệu lên tầng nào?
  2. R1 kiểm tra địa chỉ đích để chọn cổng ra 2; hệ thống tính đường đi A → R1 → R2 → B. Tên hai chức năng tương ứng?
  3. SDN controller tính/quy định bảng chuyển tiếp và router dùng bảng để chuyển gói. Mỗi việc thuộc plane nào?
  4. Gói P1 được gửi trước P2, nhưng P2 đến trước hoặc P1 bị mất. Điều đó có trái mô hình dịch vụ của IP không? Vì sao?
- Kết quả: C2 và C4 đúng đầy đủ. C1 nhớ datagram gỡ header thành segment, quên tên tầng Transport; đã nhắc lại. C3 trả lời control plane, đúng phần controller; còn thiếu data plane cho router dùng bảng chuyển tiếp, đã chữa.
- Tiến độ 1/16 chặng (6,25%), bước 1 hoàn thành học/tự kiểm/chữa; giữ hai điểm yếu trên, chưa xác nhận thành thạo. Không còn câu bước 1 đang chờ.

## Bước 2

- T4 tr. 13–21: đã giảng VC (thiết lập/kết thúc, số VC theo link, bảng chuyển tiếp, trạng thái kết nối, tài nguyên có thể được cấp phát), datagram (IP đích, không thiết lập kết nối tầng mạng) và lý do Internet/ATM chọn mô hình tương ứng.
- 4 câu tự kiểm tự soạn, đã trả lời và chữa:
  1. Mô hình nào phải thiết lập đường đi trước khi truyền dữ liệu? Internet dùng mô hình nào?
  2. Theo bảng VC tr. 17, gói đến cổng 2 mang VC 63 sẽ đi cổng nào, mang VC mới bao nhiêu? (Bảng hàng 1,12→3,22; 2,63→1,18; 3,7→2,17; 1,97→3,87.)
  3. Router mạng VC và mạng datagram dựa vào thông tin gì để chuyển tiếp? Mạng nào lưu trạng thái của từng kết nối?
  4. Hai datagram IP từ A đến B có thể đi qua hai đường khác nhau không? Giải thích.
- Kết quả: C1 và C2 đúng (VC cần thiết lập trước, Internet datagram; cổng ra 1, VC ra 18). C3 đúng phần IP đích và VC giữ trạng thái, còn thiếu cặp cổng vào/VC vào dùng để tra bảng. C4 trả lời có thể, nhớ có thay đổi nhưng chưa nêu được bảng chuyển tiếp có thể cập nhật khi đường đi/thông tin định tuyến thay đổi; đã chữa bằng ví dụ liên kết hỏng.
- Tiến độ 2/16 chặng (12,5%), bước 2 hoàn thành học/tự kiểm/chữa; chưa xác nhận thành thạo. Không có câu đang chờ.

## Bước 3

- T4 tr. 22–30: đã giảng bốn bộ phận router, chức năng cổng vào, routing processor/control plane và chuyển tiếp/data plane, hàng đợi cổng vào; quy tắc longest-prefix match với bảng T4 tr. 27–30 và ví dụ địa chỉ 11001000 00010111 00011000 10101010.
- Tự kiểm tự soạn, đã trả lời/chữa:
  1. Bộ phận nào chạy thuật toán routing, bộ phận nào đưa gói từ cổng vào đến cổng ra?
  2. Chuyển tiếp truyền thống ở cổng vào dùng trường nào của header, khi nào có hàng đợi cổng vào?
  3. Bảng slide (tiền tố 11001000 00010111 chung; 00010 → cổng 0, 00011000 → cổng 1, 00011 → cổng 2, mặc định 3). Chọn cổng cho các địa chỉ sau, giải thích B:
     - A: 11001000 00010111 00010111 00101010
     - B: 11001000 00010111 00011000 00000001
     - C: 11001000 00010111 00011100 10010110
     - D: 11001000 00010111 00100000 00000100
- Kết quả 3/3 đúng đầy đủ. C1 routing processor và switching fabric; C2 IP đích, gói đến nhanh hơn khả năng chuyển tiếp vào fabric; C3 A→0, B→1, C→2, D→3, giải thích B khớp 24 bit và 21 bit, chọn 24 bit. Đã nhắc thuật ngữ tiền tố khớp với IP đích. Đã làm đúng dạng cơ bản, chưa kiểm thêm bảng khác.
- Tiến độ 3/16 chặng (18,75%), bước 3 hoàn thành học/tự kiểm/chữa. Không có câu đang chờ.

## Bước 4

- T4 tr. 31–46: đã giảng switching qua memory/bus/interconnection network; tốc độ lý tưởng Nr; input/output queue và HOL; hai quy tắc ước lượng buffer RTT×C, RTT×C/√N theo kiểm hình tr. 40; tail drop, drop theo ưu tiên, đánh dấu tắc nghẽn; FIFO, priority, RR và WFQ, tỉ phần băng thông theo trọng số; liên hệ net neutrality.
- 5 câu tự kiểm tự soạn đã phản hồi và chữa:
  1. Kể ba loại switching fabric và loại nào hỗ trợ chuyển tiếp song song nhiều gói đến các cổng ra khác nhau.
  2. Gói đầu hàng đợi cổng vào chờ cổng ra bận, gói sau cần cổng ra đang rảnh nhưng bị chặn. Tên hiện tượng? Nếu cổng ra nhận từ fabric nhanh hơn tốc độ đường truyền và buffer đầy thì xảy ra gì?
  3. C=100 Mbps, RTT=200 ms, N=4 luồng. Tính buffer theo hai công thức slide, đơn vị Mbit.
  4. Có sẵn P1(B), P2(A), P3(B), P4(A), P5(A) theo thứ tự đến. A ưu tiên hơn B; RR bắt đầu từ A. Nêu thứ tự gửi theo FIFO, Priority và RR.
  5. WFQ cho R=120 Mbps, ba lớp có trọng số 1,2,3 và đều có gói chờ liên tục. Tính băng thông mỗi lớp.
- Kết quả: C1 đúng ba loại và kết nối song song; C2 đúng HOL và drop khi đầy; C3 đúng 20 Mbit, 10 Mbit. C4 FIFO P1 P2 P3 P4 P5 và RR P2 P1 P4 P3 P5 đúng; Priority trả lời P2 P4 P1 P3 P5, đã sửa P2 P4 P5 P1 P3 vì A có ưu tiên cao và còn gói chờ. C5 người học báo không biết làm, chưa tự tính; hướng dẫn tổng trọng số 6, chia 120/6 = 20 Mbps mỗi đơn vị trọng số, kết quả 20/40/60 Mbps. Không chấm C5 như một câu đã làm. Giữ điểm yếu Priority và WFQ.
- Tiến độ 4/16 chặng (25%), bước 4 đã học/tự kiểm/chữa, chưa xác nhận thành thạo WFQ. Không có câu đang chờ.
- Người học xác nhận hiểu cách làm C4 (Priority/RR/FIFO) và C5 (WFQ) sau chữa; chưa kiểm lại bằng bài mới. Hỏi mốc ôn đầu tiên: lộ trình đặt mốc sau bước 3–4, đã đến mốc này, chưa thực hiện lượt ôn tổng hợp.

## Tổng ôn 1 — bước 1–4

9 câu tự soạn bám T4 tr. 1–46, đã trả lời và chữa:

1. Host đích nhận datagram, gỡ Network Header tạo đơn vị dữ liệu nào và đưa lên tầng nào?
2. Xác định data/control plane cho a) thuật toán định tuyến xác định đường đi; b) router tra bảng chọn cổng ra; c) SDN controller xác định bảng chuyển tiếp.
3. Ứng dụng dùng TCP, tầng Network Internet có cần thiết lập kết nối trước khi gửi không? Vì sao hai gói IP cùng đích có thể đi hai đường khác nhau? Việc mất gói có trái best effort không?
4. Bảng VC (cổng vào, VC vào)→(cổng ra, VC ra): (1,11)→(3,29), (2,11)→(4,31), (1,25)→(2,16). Gói vào cổng 1 VC11, cổng 2 VC11 lần lượt ra đâu và mang VC nào? Vì sao cần tra cả cổng vào?
5. LPM với hai nhóm bit đầu chung 10101010 00010000: tiền tố tiếp 10→cổng0, 1001→1, 10010110→2, 11→3, mặc định→4. Chọn cổng cho các IP có hai nhóm cuối A 10010110 00000001; B 10011100 00000001; C 10110000 01010101; D 11010101 00000000; E 01111111 11111111. Giải thích A.
6. Loại switching fabric nào dùng đường bus chung, loại nào hỗ trợ chuyển song song? Gói đầu hàng chờ cổng ra bận làm gói sau đến cổng rảnh bị chặn gọi là gì? Khi nào có hàng đợi cổng ra?
7. C=200 Mbps, RTT=100 ms, N=16. Tính bộ đệm theo hai công thức T4 tr. 40 (Mbit); khi đầy, tail drop bỏ gói nào?
8. Tất cả gói có sẵn theo thứ tự tới: P1(B), P2(B), P3(A), P4(C), P5(A), P6(B), P7(C); A>B>C. Nêu FIFO, Priority, RR bắt đầu từ A theo chu kỳ A→B→C.
9. WFQ, R=200 Mbps, trọng số A/B/C=2/3/5, cả ba lớp luôn có gói chờ. Tính băng thông từng lớp.

Kết quả 7/9 đầy đủ, 2/9 thiếu ý. C1 trả lời Transport, thiếu Segment; đã nhắc datagram gỡ Network Header tạo Segment và đưa lên Transport. C2 đúng cả ba plane. C3 đúng kết nối tầng Network, thay đổi thông tin chuyển tiếp và Best Effort. C4 đúng (3,29), (4,31), thiếu lý do VC Number cục bộ trên từng link, có thể trùng trên hai link khác nhau; đã chữa. C5 đúng A→2 B→1 C→0 D→3 E→4 và chọn prefix dài nhất. C6 đúng cả ba ý. C7 đúng 20/5 Mbit và tail drop. C8 đúng cả ba thứ tự gồm Priority P3 P5 P1 P2 P6 P4 P7 và RR P3 P1 P4 P5 P2 P7 P6. C9 đúng 40/60/100 Mbps. Đã kiểm lại được những điểm yếu Priority, WFQ, control/data plane và LPM ở dạng cơ bản.

Mốc ôn hoàn thành, không tăng số chặng; Ch4 hiện 4/16 (25%). Không có câu đang chờ.

## Bước 5

- T4 tr. 47–51: đã giảng vai trò IP/ICMP/routing, IPv4 header, Total Length, payload, TTL, Protocol, ID/MF/offset; MTU, phân mảnh và ghép tại đích. Kiểm ảnh tr. 51 (4000 byte, MTU 1500, H=20; data 1480/1480/1020; length 1500/1500/1040; offset 0/185/370; MF 1/1/0). Giải thích chọn bội 8 lớn nhất ≤ MTU−H cho mảnh chưa cuối, mỗi mảnh có header riêng, offset dựa trên payload đã gửi.
- 4 câu tự kiểm tự soạn đã trả lời/chữa:
  1. IPv4 total length 1020 byte, header 20 byte, payload bao nhiêu? TTL=5 qua một router còn bao nhiêu? Trường nào nhận biết TCP/UDP?
  2. Datagram được phép phân mảnh và lớn hơn MTU; ghép tại đâu? Vì sao các mảnh có cùng ID? MF mảnh cuối bằng bao nhiêu?
  3. Datagram total length 2500 byte, header 20 byte, MTU 1000 byte, ID=42, được phép phân mảnh và mỗi mảnh có header 20 byte. Tính số mảnh và bảng payload/total length/ID/MF/offset.
  4. Mảnh thứ hai offset=175, mảnh đầu dài đúng MTU (header 20 byte). Suy payload mảnh đầu và MTU.
- C1 đúng (1000 byte, TTL 4, Protocol). C2 đúng máy đích và MF=0, thiếu lý do cùng ID để nhận diện các mảnh của một datagram gốc; đã chữa. C3 đúng toàn bộ (976/996/42/1/0; 976/996/42/1/122; 528/548/42/0/244). C4 đúng (payload 1400, MTU 1420 byte).
- Tiến độ 5/16 (31,25%), bước 5 hoàn thành học/tự kiểm/chữa.
- Theo yêu cầu, thêm 1 câu luyện tự soạn: IPv4 total length 3800 byte, header 20 byte, MTU 1200 byte, ID=71, được phép phân mảnh; header mỗi mảnh 20 byte. Tính số mảnh và bảng payload, total length, ID, MF, offset. Đã trả lời/chữa: đúng 4 mảnh, 3 payload đầu 1176, length 1196 và ID/MF; offset mảnh 2–4 trả lời 22/44/66, đúng là 147/294/441; payload cuối trả lời 256, đúng 252, total length 272. Đã nhắc kiểm 1176×3+252=3780 và offset chỉ dùng payload tích lũy. Chưa kiểm lại lỗi này, không đổi tiến độ cơ sở. Không có câu chờ.

## Bước 6

- T4 tr. 52–57: đã giảng IPv4 32 bit/interface, octet và đổi nhị phân, subnet và router phân tách các subnet, CIDR /x, mask gồm x bit 1, h=32−x. Từ prefix suy địa chỉ mạng (host bits 0), broadcast (host bits 1), số địa chỉ, số host dùng được trong subnet thông thường; phương pháp bước nhảy ở octet mask cắt dở. Ví dụ tự soạn 192.168.1.70/26; ví dụ prefix slide 200.23.16.0/23 với dải địa chỉ; chọn h nhỏ nhất để đủ host.
- 5 câu tự kiểm tự soạn đã trả lời/chữa:
  1. IPv4 dài bao nhiêu bit, gắn với thành phần nào? Đổi 200 thành 8 bit nhị phân. Với /20 có bao nhiêu bit mạng và host, mask bao nhiêu?
  2. IP 192.168.10.77/27. Tính subnet mask, network, broadcast, dải host dùng được và số host.
  3. IP 10.20.33.100/21. Tính subnet mask, network, broadcast; so sánh 10.20.39.254/21 và 10.20.40.1/21 có cùng subnet với IP trên không.
  4. Sơ đồ LAN A — R1 — R2 — LAN B, LAN mỗi bên và một liên kết trực tiếp giữa hai router. Có bao nhiêu subnet?
  5. Một subnet IPv4 thông thường cần tối thiểu 50 host. Hỏi prefix dài nhất đáp ứng, mask và số host dùng được.
- Kết quả: C1 đúng 32 bit/interface/200=11001000, mask /20=255.255.240.0 và 20 bit mạng; nhầm 8 bit host, đúng 12. C2 đúng mask 255.255.255.224, network .64, broadcast .95, host .65–.94, 30 host. C3 đúng mask 255.255.248.0, net 10.20.32.0, broadcast 10.20.39.255, chỉ 10.20.39.254 cùng subnet. C4 đoán 2, đúng 3 gồm hai LAN và liên kết R1–R2; đã chữa. C5 đúng /26, 255.255.255.192, 62 host. 3/5 đầy đủ, 1 thiếu ý, 1 sai.
- Tiến độ 6/16 (37,5%), bước 6 hoàn thành học/tự kiểm/chữa. Chưa kiểm lại số bit host và đếm subnet; không có câu đang chờ.
- Cập nhật 21/12/2026, phần bổ sung: đã giảng theo LMS4_SUBNET tr. 4–14, LMS4_SUBNET_BT tr. 4–12 và sơ đồ Ch4: classful A/B/C/D và loopback, default mask và ưu tiên prefix đã cho, network/subnet/host ID, mượn s bit (2^s subnet, 2^h−2 host, h≥2 theo slide), chọn đồng thời đủ subnet và host, có thể có nhiều mask hợp lệ, và chia cấp tiếp. Ví dụ trong LMS: 211.77.20.0 cho ≥7 subnet/≥25 host, 166.113.0.0 cho ≥15 subnet/≥450 host. Ví dụ tự soạn chia tiếp 211.77.20.64/27 thành hai /28.
- Đã đặt 5 câu tự kiểm tự soạn, **người học yêu cầu bỏ qua, chưa trả lời/chữa** (đã nhận ra cách chia tương tự CIDR ở bước 7, giữ câu để ôn nếu cần):
  1. Xác định lớp và prefix mặc định (nếu có) của 23.17.2.9, 165.30.10.7, 201.17.5.3, IP có octet đầu nhị phân 11100101; cho biết 127.0.0.1 dùng để làm gì.
  2. Mạng 192.168.40.0 lớp C cần ít nhất 5 subnet, mỗi subnet ít nhất 26 host dùng được. Tính số bit mượn nhỏ nhất, số bit host còn lại, prefix/mask mới, số subnet, số host dùng được mỗi subnet, network/broadcast của subnet thứ 3 (đếm từ 1).
  3. Mạng 172.20.0.0 lớp B cần ít nhất 20 subnet, mỗi subnet ít nhất 500 host dùng được. Tìm tất cả số bit có thể mượn. Nếu mượn ít nhất thì mask mới, số subnet và số host mỗi subnet là bao nhiêu?
  4. IP 10.35.20.7/12. Xác định lớp và prefix mặc định; bao nhiêu bit mượn và bit host; network và broadcast của subnet hiện tại.
  5. Chia 192.168.80.128/27 thành 4 subnet bằng nhau. Tìm số bit mượn thêm, prefix mới, 4 địa chỉ mạng và số host dùng được mỗi subnet.
- Tiến độ chính Ch4 vẫn 6/11 (54,55%); chuyển bước 10 theo yêu cầu, không còn câu đang chờ ở bước 6. Giữ nguyên lịch sử 9/16 chặng đã hoàn thành theo nguồn cũ.

## Bước 7

- T4 tr. 58–69: đã giảng cấp IP tĩnh/động, DHCP DORA, UDP 67 server/68 client, broadcast 0.0.0.0→255.255.255.255 trong ví dụ cấp lần đầu, lease và có thể lược Discover/Offer khi dùng lại IP; DHCP cung cấp IP/mask/gateway/DNS. Chia /20 của ISP thành 8 /23 theo ví dụ slide 200.23.16.0; route aggregation, tuyến cụ thể hơn dùng LPM, ICANN/RIR và giới hạn IPv4.
- 5 câu tự kiểm tự soạn, đã phản hồi/chữa:
  1. Bốn thông điệp DHCP theo thứ tự và vai trò mỗi thông điệp.
  2. Client mới chưa có IP gửi DHCP Discover: giao thức vận chuyển, IP nguồn/đích, port nguồn/đích. Server Offer sử dụng port nguồn/đích nào ở ví dụ slide?
  3. Ngoài IP được cấp, DHCP cung cấp ba thông tin cấu hình nào?
  4. ISP có khối 172.16.32.0/20 chia đều thành /22. Tính số khối con, số địa chỉ mỗi khối và liệt kê các địa chỉ mạng con.
  5. ISP A quảng bá 172.16.32.0/20, ISP B quảng bá 172.16.40.0/22. Datagram đích 172.16.41.10 và 172.16.37.10 sẽ tới ISP nào? Giải thích.
- Kết quả: C1 đúng DORA và mục đích, nhưng nói offer/request IP server; đã nhắc địa chỉ được đề xuất là IP riêng cấp cho client. C2 đúng UDP, 0.0.0.0→255.255.255.255, 68→67 rồi 67→68; giải đáp port theo vai trò cố định của DHCPv4 trong mô hình slide. C3 nhớ subnet mask, gateway, quên DNS, đã chữa. C4 đúng 4 khối và hai dải đầu, bước nhảy 4; nói 2^10 host khả thi và còn 6 khối; đã sửa 1024 địa chỉ, 1022 host dùng được thông thường, còn 2 khối .40.0/22 và .44.0/22. C5 chưa tự làm, yêu cầu hướng dẫn; đã giải /20 bao .32–.47, /22 bao .40–.43; đích .41.10 khớp cả hai chọn B, .37.10 chỉ khớp A. C2 đầy đủ, C1/C3/C4 thiếu ý, C5 chưa tự làm; không tự chấm C5.
- Tiến độ 7/16 (43,75%), bước 7 học/tự kiểm/chữa xong; giữ LPM trên dải CIDR để luyện. Không có câu đang chờ.
- Người học xác nhận hiểu C5 và yêu cầu bài khác. Bài tự soạn bổ sung: ISP A quảng bá 10.50.64.0/19, ISP B quảng bá 10.50.80.0/21; xác định dải IP mỗi prefix và ISP cho đích 10.50.83.150, 10.50.72.15. Đã làm đúng cả hai dải (10.50.64.0–10.50.95.255, 10.50.80.0–10.50.87.255) và chọn B (giải thích prefix dài hơn), A (đã nhắc chỉ khớp A). Kiểm lại thành công LPM dạng CIDR thập phân cơ bản. Không đổi 7/16 chặng; không còn câu chờ.

## Bước 8

- T4 tr. 70–74: đã giảng NAT chia sẻ IP WAN, ba dải private, bảng ánh xạ (IP/port LAN)↔(IP/port WAN), gói đi sửa nguồn, gói về sửa đích, ví dụ tr. 73; lợi ích tiết kiệm IP/chuyển địa chỉ hoặc ISP, tranh luận sửa trường tầng Transport và khó truy cập trực tiếp host sau NAT.
- 5 câu tự kiểm tự soạn đã trả lời/chữa:
  1. NAT giải quyết vấn đề chính gì và vì sao nhiều máy có thể dùng chung một IP công cộng?
  2. Trong 10.5.1.2, 172.20.3.4, 172.40.3.4, 192.168.1.5, địa chỉ nào thuộc dải private trong slide?
  3. Bảng NAT: LAN 192.168.1.10:4200↔WAN 198.51.100.25:51001; LAN 192.168.1.11:4200↔WAN 198.51.100.25:51002. A (192.168.1.10:4200) gửi tới server 203.0.113.8:443; nêu S và D trước/sau NAT.
  4. Server 203.0.113.8:443 trả lời tới 198.51.100.25:51002. Nêu S/D sau NAT và lý do NAT phân biệt hai máy dù cùng port LAN 4200.
  5. NAT sửa cả trường nào thuộc tầng Transport? Vì sao kết nối trực tiếp từ Internet vào máy bên trong thường khó nếu chưa có ánh xạ?
- Kết quả: C1 hiểu chuyển IP nội bộ ra ngoài, thiếu tiết kiệm IP công cộng và phân biệt bằng port/bảng NAT. C2 đúng chỉ 172.40.3.4 ngoài ba dải private, ba IP còn lại thuộc dải private. C3 đúng cả bốn vị trí đi/về của máy 192.168.1.10 với WAN port 51001. C4 trả lời khác IP private, chưa nêu S/D; đã chữa lookup đích WAN 198.51.100.25:51002 → LAN 192.168.1.11:4200, S vẫn 203.0.113.8:443, phân biệt bằng WAN port. C5 nhớ có thay port nguồn/đích nhưng chưa rõ lý do khó chủ động kết nối; đã giải IP ở Network, port ở Transport, nếu không có ánh xạ đích WAN phù hợp thì NAT chưa biết chuyển gói cho host nào. Kết quả 2/5 đầy đủ, 3 thiếu ý.
- Tiến độ 8/16 (50%), bước 8 hoàn thành học/tự kiểm/chữa. Giữ lỗi tra bảng NAT khi nhận gói, chưa kiểm lại. Không có câu đang chờ.

## Bước 9

- T4 tr. 75–82: đã giảng ICMP báo lỗi/echo trực tiếp trong IP, các Type/Code chính; UDP traceroute với TTL tăng dần, ICMP 11/0 từ router, 3/3 từ đích, đo RTT; IPv6 128 bit, header cơ sở cố định 40 byte, Next Header, Hop Limit, Flow Label, không có checksum và trường phân mảnh trong header cơ sở (slide diễn đạt rút gọn); tunnel IPv6 trong IPv4, địa chỉ trong và ngoài độc lập.
- 5 câu tự kiểm tự soạn, đã phản hồi/chữa:
  1. ICMP có chức năng gì, được mang trong đơn vị dữ liệu nào? Type/Code của Echo Request và Echo Reply?
  2. UDP traceroute theo A→R1→R2→R3→B. TTL=2 gói bị hủy ở đâu, ICMP Type/Code? TTL tối thiểu nào đến B, nếu port UDP đích không mở thì B trả Type/Code nào?
  3. IPv6 được phát triển vì lý do chính gì? Địa chỉ IPv4/IPv6 dài bao nhiêu bit, header cơ sở IPv6 dài bao nhiêu byte?
  4. Trong IPv6, trường nào tương ứng TTL của IPv4? Header cơ sở IPv6 có checksum và trường phân mảnh như IPv4 không?
  5. Tunnel A IPv6 → B đầu tunnel → vùng IPv4 → E cuối tunnel → F IPv6. Trong vùng IPv4, nêu src/dst của IPv6 datagram bên trong và IPv4 datagram bên ngoài; E làm gì?
- Kết quả: C1 đúng chức năng và Echo Request 8/0, Reply 0/0; thiếu ICMP được mang trong IP datagram. C2 đúng R2, 11/0, TTL=4 và đích UDP 3/3. C3 đúng thiếu IPv4 public, 32/128 bit, header cơ sở IPv6 40 byte. C4 đúng Hop Limit, không có checksum/fragment fields ở header cơ sở. C5 báo không rõ, chưa tự làm; đã giải kỹ B đóng gói IPv6 A→F trong IPv4 B→E, E bỏ header ngoài rồi tiếp tục chuyển IPv6 tới F. Không chấm C5 như đã làm.
- Hỏi về dạng thi và cần nhớ Type/Code: đối chiếu tập 4 đề tham chiếu có CK01 C19 (tr. 4, ghép ipconfig/ping/tracert/arp với công dụng) gán chính bước 9, CK01 C7 (tr. 2, IPv6 16 byte/IPv4 32 bit giao thoa bước 6). Chưa thấy câu hỏi trực tiếp mã ICMP trong tập này; ưu tiên 8/0, 0/0, 11/0, 3/3 theo ping/traceroute trong T4, chưa xác định phạm vi thi. Không đổi phân loại.
- Tiến độ 9/16 (56,25%), bước 9 học/tự kiểm/chữa xong; chưa tự làm tunnel. Đến mốc tổng ôn 5–9, chưa thực hiện; không còn câu đang chờ.

## Tổng ôn 2 — bước 5–9

10 câu tự soạn bám T4 tr. 47–82, đã trả lời/chữa:

1. IPv4 total length=1240, header=20 byte, TTL=3. Tính payload và TTL sau một router; trường chỉ giao thức tầng trên; các mảnh cùng datagram có cùng ID và dùng trường nào xác định vị trí?
2. IPv4 total length=3503, header=20, MTU=1102 byte, ID=95, được phép phân mảnh, mỗi header mảnh 20. Lập bảng payload/total length/ID/MF/offset, kiểm tổng payload.
3. Mảnh thứ ba offset=300, hai mảnh đầu có payload bằng nhau và total length mỗi mảnh bằng đúng MTU, header=20. Suy payload mỗi mảnh đầu và MTU.
4. IP 172.18.45.190/22: số bit host, subnet mask, network, broadcast, dải host dùng được, số host.
5. Sơ đồ LAN A—R1—R2—R3—LAN B, mỗi liên kết giữa router là một mạng IP. Đếm subnet. Với subnet cần 120 host, chọn prefix dài nhất, mask và số host sử dụng được.
6. DORA theo thứ tự và mục đích từng bước; DHCP Discover client mới: UDP, IP/port nguồn/đích và ba thông tin DHCP cấp ngoài IP.
7. ISP A có 10.20.64.0/18 chia đều /20: số khối, số địa chỉ mỗi khối, địa chỉ mạng các khối. Nếu A quảng bá /18 và B quảng bá 10.20.96.0/20, chọn ISP cho đích 10.20.100.5 và 10.20.90.5.
8. NAT LAN 192.168.0.12:3500↔198.51.100.8:6001; 192.168.0.13:3500↔198.51.100.8:6002. Máy .13 gửi tới server 203.0.113.9:80: nguồn/đích trước/sau NAT. Server trả về 198.51.100.8:6001: nguồn/đích sau NAT. Vì sao NAT phân biệt được hai máy, chuyện gì nếu không có ánh xạ?
9. ICMP được mang trong đơn vị dữ liệu nào? Type/Code ping request/reply. Traceroute UDP A→R1→R2→B: TTL=2 bị hủy ở đâu, ICMP Type/Code; TTL tối thiểu đến B, phản hồi khi cổng UDP không mở?
10. IPv6: kích thước địa chỉ bit/byte, header cơ sở, Hop Limit/Checksum. Tunnel H→X→vùng IPv4→Y→K: cặp nguồn/đích hai datagram, Y làm gì?

Chữa lượt 1: C1 đúng 1220, TTL2, Protocol, ID/offset. C2 đúng toàn bộ 4 mảnh (1080/1100×3, payload cuối 243/length263, offset 0/135/270/405, ID95, MF1/1/1/0). C3 trả lời payload1180, MTU1200; đúng tổng payload trước mảnh 3=300×8=2400 byte, mỗi mảnh đầu 1200 byte, MTU1220. Đã chữa offset chỉ tính payload. C4 đúng cả 6 ý (10 bit host, 255.255.252.0, network 172.18.44.0, broadcast 172.18.47.255, host .44.1–.47.254, 1022). C5 đúng 4 subnet và /25, mask 255.255.255.128, 126 host. C6 đúng DORA, UDP, IP/port, mask/gateway/DNS; nhắc rõ Offer đề xuất IP cho client, Request yêu cầu sử dụng IP được đề xuất. 5/6 câu đúng, C3 sai. Người học yêu cầu chữa trước rồi tự làm tiếp C7–10, chưa đưa đáp án các câu này.

Chữa lượt 2: C7 đúng 4 khối, 4096 địa chỉ/khối, hai dải đầu và LPM B/A; thiếu hai địa chỉ mạng còn lại, nhầm tên octet (bước nhảy 16 ở octet thứ 3), đã ghi đủ .64/.80/.96/.112 /20. C8 đúng IP nguồn trước/sau chiều đi, IP nguồn/đích chiều về và lý do port WAN khác nhau; thiếu port và đích chiều đi, không nêu tình huống thiếu ánh xạ. Đã bổ sung .13:3500→198.51.100.8:6002, đích 203.0.113.9:80; chiều về 203.0.113.9:80→192.168.0.12:3500; nếu chưa có ánh xạ phù hợp thì NAT chưa biết host đích. C9 quên ICMP được mang trong IP datagram, các mã Ping 8/0,0/0, R2/11/0, TTL=3, 3/3 đều đúng. C10 đúng 128 bit/16 byte, 40 byte, Hop Limit, không checksum; đúng outer X→Y, inner H→K và Y khôi phục IPv6, đã nhắc gỡ IPv4 Header.

Tổng kết 6/10 đúng đầy đủ, 3 thiếu ý (C7/C8/C9), 1 sai (C3), đã chữa. Không có câu đang chờ. Tổng ôn hoàn thành, không tăng số chặng; Ch4 hiện 9/16 (56,25%).

## Bước 10 — cập nhật 22/12/2026

- T4 tr. 83–97: đã giảng định tuyến và Link-State, mỗi router biết đồ thị/chi phí nhờ quảng bá trạng thái liên kết và tự tính đường ngắn nhất; LS toàn cục, DV trao đổi với láng giềng. Dijkstra: N', D(v), p(v), c(a,b); khởi tạo từ nguồn, mỗi vòng chọn D nhỏ nhất ngoài N', cập nhật láng giềng bằng min(D(v), D(w)+c(w,v)) và p(v) nếu giảm, xử lý cùng chi phí chọn theo giả thiết; truy ngược p(v) dựng cây, lấy cạnh đầu từ nguồn làm next hop. Ví dụ bảng/đồ thị T4 tr. 93–94 từ u, thứ tự u,x,y,v,w,z; bảng chuyển tiếp theo next hop. Tóm tắt O(n²) cách cơ bản và dao động khi cost phụ thuộc lưu lượng (tr. 96–97). Dijkstra có 9 lượt câu gán chính trong 4 đề, CK01 C32–34 và CK02 C23–25 gồm khởi tạo, cây và bảng chuyển tiếp.
- 4 câu tự kiểm tự soạn (đồ thị chung C2–4, nguồn A, các liên kết hai chiều: AB=5, AC=2, AD=4, BC=1, BE=3, CD=6, CF=9, DE=1, DF=4, EF=2):
  1. Với Link-State, mỗi router biết thông tin gì, nhận thông tin bằng cách nào, dùng Dijkstra để tính gì?
  2. Khởi tạo N' và các cặp (D(v),p(v)) của B,C,D,E,F từ A.
  3. Lập bảng Dijkstra từng vòng từ A, ghi N' và các cặp (D,p) của các nút chưa chốt.
  4. Đường đi và chi phí từ A đến E,F; liệt kê các cạnh cây đường chi phí thấp nhất và bảng chuyển tiếp của A (đích, next hop, cost) tới B,C,D,E,F.
- Kết quả: **C1 đã trả lời và chữa** — đúng ý cốt lõi (biết chi phí toàn mạng, dùng Dijkstra tìm đường đi chi phí thấp nhất); thiếu cơ chế nhận thông tin qua *link-state broadcast* (quảng bá trạng thái liên kết), bổ sung thêm biết cả cấu trúc đồ thị mạng và tính từ nguồn đến tất cả các nút khác để lập bảng chuyển tiếp. **C2–4: người học xác nhận đã học phần tìm đường đi ngắn nhất và yêu cầu bỏ qua, chưa trả lời/chữa** (giữ câu để luyện dạng bảng/cây/next hop theo đề tham chiếu nếu cần).
- Tiến độ chính Ch4 giữ nguyên **6/11 (54,55%)** (chưa tính hoàn thành tự kiểm đủ bước 10 do bỏ qua C2–4); không còn câu đang chờ ở bước 10.

## Bước 11** — tạm bỏ qua 22/12/2026

- Người học yêu cầu **tạm bỏ qua Distance Vector và Bellman–Ford**, nhắc học lại sau khi hoàn thành hết các bước quan trọng. Chưa giảng/tự kiểm.

## Bước 12 — 22/12/2026

- T4 tr. 119–128: đã giảng nhu cầu mở rộng và hệ thống tự quản AS (intra-AS nội miền, inter-AS liên miền, gateway router); liệt kê giao thức nội miền (RIP, EIGRP, OSPF); giao thức RIP (DV, metric số hop tối đa 15, vô hạn = 16 hop, quảng cáo định kỳ 30 giây gồm tối đa 25 subnet, cập nhật bảng theo `hop qua hàng xóm + 1`, ví dụ bảng D nhận quảng cáo từ A cập nhật đích z từ B/7 thành A/5; timeout 180 giây phát hiện liên kết/hàng xóm chết và poison reverse).
- 3 câu tự kiểm tự soạn đã trả lời và chữa (23/12/2026):
  1. Phân biệt định tuyến intra-AS và inter-AS; vai trò và vị trí của router cổng (gateway router).
  2. Nêu 4 thông số/đặc điểm của RIP: thuật toán nền, metric & giới hạn hop/vô hạn, chu kỳ quảng cáo, và thời gian xác định hàng xóm chết.
  3. Cập nhật bảng định tuyến RIP của `R1` (hiện có `Net1: R3/3`, `Net2: --/1`, `Net3: R3/6`) khi nhận quảng cáo từ hàng xóm `R2` (`Net1: 2`, `Net2: 1`, `Net3: 3`, `Net4: 2`) và giải thích ngắn từng dòng.
- Kết quả: C1 đúng đầy đủ ý chính (bổ sung cùng AS chạy chung giao thức nội miền). C2 đúng 3/4 ý (hop/15/16, 30s, 180s), ý 1 mô tả đúng nguyên lý nhưng thiếu tên **Distance Vector**. C3 đúng 3/4 dòng (`Net1` giữ `R3/3`, `Net2` giữ `--/1`, `Net3` đổi `R2/4`), sót dòng đích mới `Net4` (thêm `R2/3`); đã chữa. (1/3 đầy đủ, 2/3 thiếu ý nhỏ.)
- Tiến độ chính Ch4 đạt **7/11 (63,64%)** (lịch sử 10/16 = 62,5%); không còn câu đang chờ.

## Bước 13 — 23/12/2026

- T4 tr. 129–133 (và nhận diện tên BGP ở LMS5_5 tr. 6): đã giảng OSPF (nội miền, chuẩn mở, Link-State/Dijkstra, gói tin chạy trực tiếp trên IP thay vì TCP/UDP, chi phí linh hoạt như băng thông/độ trễ, có xác thực bảo mật) và OSPF phân cấp 2 cấp (local area, backbone; giới hạn phạm vi flood, router ranh giới khu vực tóm tắt khoảng cách, router ranh giới nối AS khác). Giới thiệu BGP ở mức nhận diện (liên miền, nối các AS, quảng bá khả năng tiếp cận và ưu tiên chính sách); chi tiết eBGP/iBGP và chính sách chuyên sâu ghi nhận đọc thêm (`*`). So sánh RIP, OSPF, BGP và lý do intra-AS (ưu tiên hiệu suất) khác inter-AS (ưu tiên chính sách).
- 3 câu tự kiểm tự soạn đã trả lời và chữa (23/12/2026):
  1. Nêu 4 đặc điểm của OSPF: phạm vi (nội/liên miền), thuật toán nền, chạy trên giao thức nào (IP/TCP/UDP), và chi phí (metric).
  2. OSPF phân cấp gồm mấy cấp (kể tên) và lợi ích của việc phân cấp so với flood toàn AS?
  3. Phân biệt nhanh RIP, OSPF và BGP theo phạm vi (nội/liên miền) và tiêu chí ưu tiên (hiệu suất hay chính sách).
- Kết quả lượt 1 (1/3 đầy đủ, 2/3 còn sai/thiếu): C1 đúng nội miền và chạy trực tiếp trên IP; nhầm thuật toán sang Distance Vector (đúng: **Link-State / Dijkstra**) và chưa nhớ metric (đúng: linh hoạt theo băng thông, độ trễ...). C2 đúng đầy đủ 2 cấp (local area, backbone) và lợi ích tránh quá tải băng thông/tài nguyên khi flood toàn AS. C3 đúng RIP/OSPF nội miền và BGP liên miền; nhầm lý do ưu tiên chính sách theo số lượng router/AS (đúng theo T4 tr. 133: nội miền cùng 1 nhà quản trị nên tối ưu hiệu suất; liên miền nhiều tổ chức nên kiểm soát ai đi qua mạng mình → chính sách quan trọng hơn hiệu suất).
- Bộ luyện thêm **7 câu trắc nghiệm** (4 câu nguồn đề tham chiếu + 3 câu tự soạn) củng cố Bước 12–13 đã trả lời và chữa (23/12/2026):
  - Câu 1 (Nguồn đề `CK02 C6`, tr. 2): ghép cặp đúng RIP/OSPF với thuật toán.
  - Câu 2 (Nguồn đề `CK03 C30`, tr. 5): thuật toán tìm đường của RIP.
  - Câu 3 (Nguồn đề `CK04 C17`, tr. 3): đồ thị A–E (`AB=2, AC=3, BC=2, BD=4, CD=1, CE=5, DE=2`), đường ngắn nhất A→E theo OSPF.
  - Câu 4 (Nguồn đề `CK04 C18`, tr. 3): cùng đồ thị A–E, đường ngắn nhất A→E theo RIP (chi phí các liên kết bằng nhau).
  - Câu 5 (Tự soạn): tầng/giao thức mang gói tin OSPF và tính năng bảo mật (T4 tr. 129).
  - Câu 6 (Tự soạn): vai trò router ranh giới khu vực trong OSPF phân cấp (T4 tr. 130).
  - Câu 7 (Tự soạn): lý do định tuyến inter-AS (BGP) khác intra-AS (RIP/OSPF) về chính sách và hiệu suất (T4 tr. 133).
- Kết quả lượt 2: **7/7 đúng hoàn toàn** (`1A, 2A, 3A, 4A, 5B, 6C, 7B`), đã khắc phục tốt phần phân biệt RIP (DV, số hop) vs OSPF (Link-State/Dijkstra, chi phí cạnh, chạy trên IP) và lý do chính sách ở inter-AS.
- Tiến độ chính Ch4 đạt **8/11 (72,73%)** (lịch sử 11/16 = 68,75%); đã đi hết lượt học chính Chương 4 (bỏ qua 14\*–16\*, tạm hoãn 11\*\*), không còn câu đang chờ. Sẵn sàng tổng ôn Chương 4 hoặc chuyển sang **Chương 5 (bước 17)**.

## Cập nhật cách tính tiến độ — 24/12/2026

- Người học yêu cầu **tính bước 6 và 10 đã xong**. 5 câu bổ sung bước 6 và C2–4 bước 10 vẫn chưa trả lời/chữa, giữ để ôn khi cần; chưa xác nhận thành thạo.
- Tiến độ chính Ch4 đạt **10/11 (90,91%)** (lịch sử 12/16 = 75%); còn bước 11\*\* tạm hoãn.
