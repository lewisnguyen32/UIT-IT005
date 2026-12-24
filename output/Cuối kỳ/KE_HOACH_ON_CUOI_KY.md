# Kế hoạch ôn cuối kỳ theo nguồn đề tham chiếu

> **Cập nhật 24/12/2026 – căn cứ ưu tiên số một:** [đề tham khảo CK05](<../../Cuối kỳ/CK-ThamKhao.pdf>) và [giới hạn ôn tập](<../../Cuối kỳ/IT005 - Giới hạn ôn tập cuối kỳ.jpg>), người học cho biết đã được thầy cô xác nhận. [Bảng phạm vi và phân loại câu](../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận). CK05 thống kê riêng ở mục 1a; các bảng 161 lượt bên dưới vẫn chỉ gồm CK01–CK04.

Người học cung cấp bốn PDF đề cuối kỳ và cho biết chưa rõ năm/tính chính thức (CK01–CK04). Dùng chúng để nhận diện dạng bài và chọn câu luyện. Cập nhật ngày 21/12/2026 theo các bài và sơ đồ LMS, hai PDF chia mạng con Ch4 và các PDF LMS Ch5. Ưu tiên T4 cùng phần subnet LMS ở Ch4 và bộ PDF LMS Ch5; tra T5 bản đầy đủ khi cần. Xem [hồ sơ nguồn và phạm vi](../../memory/nguon-va-pham-vi-cuoi-ky.md). Cấu trúc đề chuẩn người học chốt ngày 24/12/2026: **40 câu, 75 phút; Ch1–3 10–15 câu, Ch4–5 25–30 câu**.

- **`*` = kiến thức tham khảo / đọc thêm / không thi theo phạm vi ôn hiện tại.** Dấu sau số bước áp dụng cả bước, dấu sau tên chủ đề áp dụng riêng phần đó. Bước 2\* và 4\* đã được học, giữ số bước và kết quả; bước 14\*–16\* và 29\* bỏ qua trong lượt học chính.
- **`**` = có trên LMS nhưng chưa có câu được gán chính trong bốn đề tham chiếu.** Vẫn học và tính tiến độ: bước 11\*\*, 28\*\*. Các dấu chỉ định phạm vi/ưu tiên học; không làm thay đổi mã bước, số lượt câu hay hồ sơ đề.

## 1. Căn cứ

| Mã đề | Tên PDF | Trang câu hỏi | Lượt câu |
|---|---|---:|---:|
| CK01 | [[BHTCNPM] NMMMT LostTime CK1 DE1.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE1.pdf>) | 1–8 | 40 |
| CK02 | [[BHTCNPM] NMMMT LostTime CK1 DE2.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK1 DE2.pdf>) | 1–8 | 40 |
| CK03 | [[BHTCNPM] NMMMT LostTime CK DeC1.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT LostTime CK DeC1.pdf>) | 1–6 | 41 |
| CK04 | [[BHTCNPM] NMMMT 2022-2023 CK1.pdf](<../../Cuối kỳ/[BHTCNPM] NMMMT 2022-2023 CK1.pdf>) | 1–6 | 40 |
| **Tổng** | | **28** | **161** |

CK04 ghi năm 2022–2023 trong tên bản PDF. CK01, CK02, CK03 chưa rõ năm. CK02 và CK04 cùng in mã đề 111 nhưng phần câu hỏi khác nhau. CK03 có 40 câu trắc nghiệm và 1 câu tự luận, tất cả tính theo lượt câu. CK01 đánh số nhầm ở vị trí thứ 20 (in “Câu 40”), do đó bảng dưới dùng **vị trí xuất hiện 1–40** để tra cứu, giữ nhãn in ở bản phân loại. Đánh dấu đáp án có sẵn trên CK03 và dấu bút trên bản scan được bỏ qua khi phân tích.

## 1a. Đề CK05 được thầy cô xác nhận

5 trang, 40 câu, 75 phút. Dùng làm đề luyện chính, làm trọn bộ có bấm giờ sau khi học xong TCP điều khiển tắc nghẽn; không đưa đáp án trước.

| Chương | Số câu | Tỷ lệ | Dạng chính |
|---|---:|---:|---|
| Ch1 | 1 | 2,5% | Số lớp mô hình TCP/IP |
| Ch2 | 4 | 10% | DNS, cổng dịch vụ, đọc HTTP bằng Wireshark |
| Ch3 | 18 | 45% | Dịch vụ TCP/UDP, mux/demux, rwnd, rdt/SR, **4 câu tắc nghẽn** |
| Ch4 | 13 | 32,5% | **10 câu địa chỉ IP/subnet**, router, IP header, Dijkstra |
| Ch5 | 4 | 10% | MAC, ARP, switch, cáp chéo |

Phân bố chương ở bảng này không thay cấu trúc chuẩn (Ch1–3 10–15 câu, Ch4–5 25–30 câu). Thứ tự luyện: (1) Ch4–5 theo giới hạn, trước hết là IP/lớp/mask/subnet kể cả đổi nhị phân, (2) TCP điều khiển tắc nghẽn, (3) dịch vụ vận chuyển và mux/demux, (4) phần Ch1–3 còn lại. CK05 không có câu CSMA, VLAN, NAT, DHCP, IPv6, ICMP hay CRC, nhưng giới hạn vẫn có các mục này nên không bỏ.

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

Giữ [thứ tự 29 ID bước](THU_TU_HOC_CUOI_KY.md), học chính 23 bước (11 Ch4, 12 Ch5), ưu tiên thực hành các chủ đề xuất hiện nhiều hoặc đòi hỏi nhiều thao tác:

- **IPv4, subnet, CIDR, địa chỉ hợp lệ** (bước 6, 39 lượt): tính mask/prefix, network/broadcast, nhận diện cùng mạng; bổ sung phân lớp A/B/C, loopback, multicast, mượn bit, chia theo đồng thời số subnet và số host theo hai PDF LMS. Trong 39 lượt đã phân loại có ít nhất 13 lượt hỏi trực tiếp hoặc cần biết quy ước classful. Phần bổ sung đã giảng ngày 21/12/2026, bỏ qua 5 câu tự kiểm; cần luyện thêm khi ôn.
- **Switch, bảng MAC và broadcast/collision domain** (bước 27, 15 lượt): theo dõi bảng qua từng frame, chọn cổng, flood/forward/filter; phân biệt switch/router và miền quảng bá/va chạm.
- **Dijkstra** (bước 10, 9 lượt): khởi tạo, cập nhật bảng, dựng cây, xác định chi phí/next hop, có câu tự luận CK03 C41.
- **IPv4 header, MTU/phân mảnh** (bước 5, 8 lượt): tính payload, total length, MF, offset; đọc giả thiết hai mảnh đầu đầy MTU khi suy ngược MTU.
- **MAC/IP qua router** (bước 25, 8 lượt): xác định 4 địa chỉ trên từng link, ARP tìm next hop nào. Bổ sung bài ARP (bước 24, 6 lượt).
- **CRC, parity và kiểm lỗi** (bước 18–19, 8 lượt), **longest-prefix** (bước 3, 5 lượt), **DHCP/NAT** (bước 7–8, 8 lượt), **RIP/OSPF** (bước 12–13, 4 lượt) và **CSMA/CD** (bước 22, 3 lượt): luyện thao tác theo đúng giả thiết trong slide và đề. LMS có Internet checksum và công thức hiệu suất/backoff CSMA/CD nên giữ đầy đủ dù chưa thấy câu hỏi riêng về các công thức này trong tập đề.
- **Ethernet** (bước 26, 6 lượt): LMS5_4 tr. 15–17 dạy cấu trúc, frame và CRC. Bốn câu CK03 về cáp/đầu nối/10BASE-T/RJ45 là nội dung thực hành ngoài các trang LMS; ghi là bổ sung luyện đề, ưu tiên sau phần chính.

### Đối chiếu phạm vi LMS với đề

| Bước/phần | Bằng chứng LMS, sơ đồ và đề | Quyết định ôn |
|---|---|---|
| 2\*, 4\* | Người học xác nhận VC và switching fabric không có trong bài LMS; sơ đồ không nêu; 0 lượt gán chính mỗi bước | Đã học trước khi đổi phạm vi, giữ trong lịch sử, bỏ khỏi ôn tập chính. |
| 6 | LMS4_SUBNET tr. 4–14; LMS4_SUBNET_BT tr. 4–12; sơ đồ Ch4; 39 lượt | Đã giảng bổ sung classful và chia subnet, chưa tự kiểm. Có ít nhất 13 lượt liên quan classful trong số 39, gồm CK01 C13/C22/C35, CK02 C16, CK03 C6/C10/C15/C19/C23/C31/C33, CK04 C2/C8. |
| 11\*\* | LMS và sơ đồ nêu Distance Vector/Bellman–Ford; 0 lượt gán chính, liên quan RIP | Vẫn học, cần làm bài cập nhật vector. |
| 12–13 | Sơ đồ nêu RIP và OSPF; CK02 C6, CK03 C30, CK04 C17–18. CK04 C17 hỏi **OSPF**, không phải BGP. | Học kỹ RIP/OSPF; mức giới thiệu AS, tên/vai trò BGP. Chi tiết BGP\* đọc thêm. |
| 14\*–16\* | SDN/OpenFlow, quản lý mạng và thuật toán broadcast/multicast chưa có nội dung học cụ thể trong LMS/sơ đồ; 0 lượt gán chính từng bước. Mục lục trong PDF subnet chỉ là mục lục chung của T4. | Đọc thêm; tổng ôn Ch4 sau bước 13. Dải địa chỉ multicast/broadcast, DHCP/ARP broadcast vẫn thuộc các bước chính. |
| 20–23 | LMS5_3 tr. 2–19 có phân hoạch, Slotted ALOHA, CSMA/CD, polling/token. CK03 C24 hỏi CDMA; CK04 C6 hỏi Pure ALOHA; CK02 C7 hỏi đa truy cập. | Giữ nhận diện CDMA và Pure ALOHA, CSMA/CD và CSMA/CA là trọng tâm theo giới hạn 24/12/2026, các loại khác chỉ cần phân biệt. Suy diễn công thức hiệu suất Pure ALOHA\* và DOCSIS\* đọc thêm, giữ bước 21/23. |
| 26 | LMS5_4 tr. 15–17 xác nhận Ethernet; 6 lượt, gồm 4 câu thực hành cáp/đầu nối ở CK03. | Giữ bước; bổ sung luyện đề cáp/đầu nối khi có thời gian. |
| 28\*\* | VLAN/trunk tại LMS5_4 tr. 27–32 và sơ đồ Ch5; 0 lượt chính | Vẫn học. |
| 29\* | Có bài riêng LMS5_5 tr. 2–9; 0 lượt chính; mục 5.5 không có trong giới hạn 24/12/2026 | Đọc thêm, không tính tiến độ. |

Tất cả bước Ch5 17–29 có nội dung cốt lõi trong các PDF LMS. BGP chuyên sâu, DOCSIS, công thức Pure ALOHA chi tiết và 14\*–16\* được giảm ưu tiên theo chứng cứ hiện có; không xem sự vắng mặt trong bốn đề tham chiếu là xác nhận đề thi tương lai sẽ loại mọi nội dung đó. 

### Câu tham chiếu theo từng bước

Mã dạng `CK01 C5` nghĩa là câu thứ 5 (vị trí xuất hiện) trong CK01. Tra trang và ghi chú cụ thể trong JSON từng đề ở [thư mục đối chiếu](../../tmp/study_audit_cuoi_ky/README.md). Một câu giao thoa chỉ xuất hiện tại một bước chính để thống kê.

| Bước | Chủ đề chính | Lượt | Câu tham chiếu (số vị trí) |
|---:|---|---:|---|
| 1 | Tổng quan tầng mạng | 1 | CK03 8 |
| 2\* | VC/datagram (đã học) | 0 | — |
| 3 | Router và forwarding | 5 | CK01 5, 25 · CK03 12, 26 · CK04 12 |
| 4\* | Switching fabric, hàng đợi (đã học) | 0 | — |
| 5 | IPv4 header, MTU, phân mảnh | 8 | CK01 27 · CK02 32–33 · CK03 9 · CK04 29–31, 36 |
| 6 | IPv4, subnet, CIDR, classful | 39 | CK01 1–2, 4, 7, 11, 13, 17, 22, 26, 35 · CK02 1, 5, 13–14, 16, 29–31, 39 · CK03 3–4, 6, 10, 14–16, 19, 21, 23, 31, 33 · CK04 2, 4, 8, 10–11, 16, 32, 35 |
| 7 | DHCP và cấp phát địa chỉ | 4 | CK01 9, 12 · CK02 15 · CK03 27 |
| 8 | NAT | 4 | CK01 18, 40 · CK02 12 · CK04 9 |
| 9 | ICMP/traceroute/IPv6 | 1 | CK01 19 |
| 10 | Dijkstra | 9 | CK01 32–34 · CK02 23–25 · CK03 41 · CK04 13–14 |
| 11\*\* | Distance vector | 0 | Có LMS; liên quan RIP ở bước 12 |
| 12 | AS, RIP | 3 | CK02 6 · CK03 30 · CK04 18 |
| 13 | OSPF; BGP (chi tiết)\* | 1 | CK04 17 (OSPF) |
| 14\* | SDN/OpenFlow | 0 | — |
| 15\* | Quản lý mạng | 0 | — |
| 16\* | Broadcast/multicast routing | 0 | — |
| 17 | Dịch vụ tầng liên kết | 1 | CK03 38 |
| 18 | Parity/checksum | 4 | CK01 6, 21 · CK02 2, 40 |
| 19 | CRC | 4 | CK01 36 · CK02 34 · CK04 25–26 |
| 20 | Đa truy cập/phân hoạch | 1 | CK03 24 (CDMA) |
| 21 | Slotted/Pure ALOHA (công thức Pure chi tiết\*) | 1 | CK04 6 (vì sao Pure kém hơn Slotted) |
| 22 | CSMA/CD | 3 | CK01 24 · CK02 4 · CK03 2 |
| 23 | Taking turns; DOCSIS\* | 1 | CK02 7 (đa truy cập LAN) |
| 24 | MAC, ARP | 6 | CK01 3 · CK02 10, 35 · CK03 13, 20 · CK04 22 |
| 25 | IP/MAC qua router | 8 | CK01 38–39 · CK02 37–38 · CK04 33–34, 39–40 |
| 26 | Ethernet | 6 | CK03 11, 25, 34, 37, 39 · CK04 38 |
| 27 | Switch và bảng MAC | 15 | CK01 14, 16, 37 · CK02 3, 20–22 · CK03 1, 7, 17–18, 22 · CK04 7, 20–21 |
| 28\*\* | VLAN/trunk | 0 | Có LMS |
| 29\* | Tổng hợp yêu cầu web | 0 | Có LMS; kiến thức giao thoa Ch1–5 |
| **Tổng** | | **125** | |

## 4. Các lượt câu thuộc Chương 1–3

| Chương | Lượt | Dạng xuất hiện |
|---|---:|---|
| Ch1 | 7 | Trễ truyền/lan truyền, store-and-forward, Wi-Fi, thứ tự tầng OSI và tầng xử lý của router |
| Ch2 | 11 | HTTP, request/header và mã status, cookie, DNS RR, port dịch vụ, FTP/HTTPS, yêu cầu ứng dụng và nhận diện giao thức |
| Ch3 | 18 | TCP handshake, Seq/ACK, flow control, cửa sổ, ghép/phân kênh, UDP/TCP, checksum, điều khiển tắc nghẽn |

Trong 18 lượt Ch3 có **9 lượt TCP điều khiển tắc nghẽn** (CK01 C28–30, CK02 C18 và C26–28, CK04 C19 và C37). T3 tr. 96–102 từng nằm ngoài phạm vi giữa kỳ, nay **thuộc phạm vi cuối kỳ** (giới hạn ghi Ch3 “Thi hết”, có mục 3.6; CK05 có thêm 4 câu). Cần mở bài mới về cwnd, ssthresh, Slow Start, Congestion Avoidance và Fast Recovery theo T3. CK03 C36 hỏi đầy đủ 7 tầng OSI, khác mô hình Internet 5 tầng đã dùng trong phần học giữa kỳ.

Thứ tự ôn Ch1–3 ở [mục 6 thứ tự học](THU_TU_HOC_CUOI_KY.md#6-ôn-chương-13-theo-giới-hạn-được-xác-nhận). Khi ôn, dùng [mốc kết thúc giữa kỳ](../../memory/moc-ket-thuc-giua-ky.md) và nhật ký chương để chọn câu phù hợp với phần từng học và điểm yếu còn lưu. [Hồ sơ câu trùng và biến thể](../../tmp/study_audit_cuoi_ky/exam_overlap.md) phân biệt nội dung trùng với đề giữa kỳ đã chọn và câu cùng dạng.

## 5. Phân bổ thời gian

Quỹ cơ sở 2–3 giờ/ngày. Kế hoạch mới ước tính 910 phút cho 23 chặng học chính Ch4–5, tính đến 24/12/2026 còn khoảng 345 phút (5 giờ 45 phút) gồm bước 21–28 và bước 11\*\* tạm hoãn, chưa gồm ôn Ch1–3, chưa tính các câu tự kiểm đã bỏ qua ở bước 6 và 10. Không tính `*`, nghỉ và tổng ôn/luyện đề tăng cường riêng. Xem [nhịp học còn lại](THU_TU_HOC_CUOI_KY.md), chặng chỉ được tính hoàn thành sau học, tự kiểm và chữa nội dung chính. Số liệu phân bố đề vẫn là 161 lượt, trong đó 125 lượt Ch4–5.

- Khi ôn lại bước 6 (đã giảng, chưa tự kiểm phần bổ sung): phân lớp, mượn bit, 2^s subnet và 2^h−2 host, chia subnet theo đồng thời hai ràng buộc; làm ví dụ/bài tập từ LMS4_SUBNET_BT. Trong các buổi còn lại, dành thêm giờ làm câu về phân mảnh, Dijkstra, CRC, IP/MAC, switch và các dạng phù hợp. Luyện một bài tự soạn trước, rồi một câu thuộc đề tham chiếu hoặc chuỗi câu cùng sơ đồ.
- Ch4 đã đi hết lượt học chính (bước 11\*\* tạm hoãn), có thể chọn một lượt 30–45 phút làm các câu về IP/subnet/forwarding/routing, sau đó chữa các lỗi. Sau Ch5, chọn một lượt 30–45 phút về MAC/ARP, switch và kiểm lỗi. Có thể ghép các lượt vào giờ tăng cường thay vì đặt thêm ngày cố định.
- Khi có yêu cầu luyện đề tổng hợp, dùng thời gian in trong đề làm mốc tham khảo, chọn đề chưa xem nhiều và không công bố đáp án trước khi người học làm. CK03 có cả câu tự luận và đáp án đánh dấu trên nguồn, phù hợp tra câu hỏi riêng hơn để tự luyện.

Đề thi có 40 câu trong 75 phút, trung bình khoảng 1 phút 52 giây/câu; Ch1–3 chiếm 10–15 câu (25–37,5%), Ch4–5 chiếm 25–30 câu (62,5–75%). Khi luyện đề, bấm giờ 75 phút cho 40 câu và dành một lượt ôn Ch1–3 trước khi thi. Chia thời gian ôn theo cấu trúc này, không theo phân bố chương của CK05. Hiện chưa có ngày thi; khi biết thì cân lại thời gian.

## 6. Câu đề cần đọc hoặc làm rõ trước khi chữa

- Đề in sai nhãn hoặc khó xác định dữ kiện: CK01 vị trí 20 in Câu 40; CK01 C14 lựa chọn có ký tự thiếu/thừa; CK01 C39 điểm được hỏi không nằm trên đường dữ kiện minh họa; CK02 C19 kích thước gói và các phương án có dấu hiệu không nhất quán; CK04 C9 bảng NAT có mâu thuẫn với danh sách host trong câu dẫn.
- Câu thiếu giả thiết hoặc dùng quy ước cũ: số subnet usable theo classful, MTU suy từ fragment thứ ba, cách hiểu end-to-end ở CK04 C28, thay router bằng switch ở CK04 C34, độ dài bộ sinh CRC và burst error. Theo LMS4_SUBNET tr. 10 và hình tr. 12, số mạng con là 2^s; số host dùng được 2^h−2. Với câu classful dùng quy ước cũ/thiếu giả thiết, nói rõ khi chữa. LMS4_SUBNET_BT tr. 8–10 chọn 5 bit mượn để minh họa một trong nhiều phương án thỏa, xét tiêu chí đề nếu yêu cầu phương án tối ưu.
- Phân lớp IPv4 đã được bổ sung qua nguồn LMS. Các lệnh Windows (ipconfig/route/arp), cáp/đầu nối Ethernet trong một số câu CK01–03 vẫn có chi tiết thực hành ngoài LMS. Khi học đến đây dựa trước hết vào nguồn người học gửi, ghi nhãn phần bổ sung nếu cần đối chiếu nguồn chính thống để làm rõ.

Các câu và lưu ý trên được ghi chi tiết theo trang trong bản phân loại từng PDF. Khi dùng câu có hình, mở trang PDF gốc hoặc ảnh render đối chiếu.
