# Rà soát lý thuyết Chương 5 — Tầng liên kết và mạng cục bộ

Bản đối chiếu T5 đầy đủ được lập trước khi nhận bốn đề tham chiếu và các PDF LMS. Từ 21/12/2026 ưu tiên LMS5_1–LMS5_5; các trang và phạm vi ôn hiện tại xem [thứ tự học](<../../output/Cuối kỳ/THU_TU_HOC_CUOI_KY.md>), [kế hoạch cuối kỳ](<../../output/Cuối kỳ/KE_HOACH_ON_CUOI_KY.md>) và [hồ sơ nguồn](../../memory/nguon-va-pham-vi-cuoi-ky.md). Nội dung dưới đây là bản tra slide T5 đầy đủ.

- Nguồn chính: `Lý thuyết/Chương 5 - Tầng liên kết và mạng cục bộ.pdf` (T5), 119 trang PDF. SHA-256 `464ABBBE30E765A8FE02A6FBAAA4062505BAFA17C70AE315CA9054DE2DDFA815`, trùng bản người học gửi ban đầu.
- Mục lục tr4; mục tiêu tr3; tóm tắt tr119. Số trang bên dưới là vị trí trang PDF (bắt đầu từ 1), vì một số slide hoạt ảnh có số in khác.
- Đối chiếu bằng trích xuất văn bản T5 và hình render các tr15, 16, 33, 50, 68, 84. Khi giảng bài theo sơ đồ, mở đúng trang nguồn để đọc các cổng, nhãn và mũi tên.
- Chưa có đề cuối kỳ hoặc phạm vi thi chi tiết. Giữ toàn bộ nội dung các mục trong slide. Thời gian là ước tính sư phạm theo độ khó, số thao tác và phần luyện; không phải tần suất câu thi hay trọng số đề.

## Đề xuất 13 chặng cơ sở

Mỗi chặng có trọng số tiến độ như nhau, hoàn thành khi đã học, tự kiểm và chữa. Mức thành thạo ghi riêng. Thời lượng gồm giảng, thực hành/tự kiểm và chữa; 465 phút (7 giờ 45 phút), tương đương khoảng 3–4 ngày nếu dùng 2–3 giờ/ngày cho Ch5. Đây là số giờ học dự kiến, lịch cụ thể còn phụ thuộc thời gian học Ch4 và tình trạng tự kiểm.

| Chặng | Nội dung | Trang PDF | Phút |
|---|---|---|---:|
| 5.1 | Giới thiệu, dịch vụ và NIC | 5–10 | 25 |
| 5.2 | Phát hiện lỗi, parity, checksum | 12–14 | 35 |
| 5.3 | CRC | 15–16 | 45 |
| 5.4 | Đa truy cập và phân hoạch kênh | 18–23 | 30 |
| 5.5 | Truy cập ngẫu nhiên: ALOHA | 24–28 | 35 |
| 5.6 | CSMA/CD và binary exponential backoff | 29–33 | 45 |
| 5.7 | Luân phiên, DOCSIS, so sánh đa truy cập | 34–39 | 30 |
| 5.8 | MAC và ARP | 41–47 | 40 |
| 5.9 | MAC/IP khi qua router | 48–53 | 40 |
| 5.10 | Ethernet | 55–60 | 30 |
| 5.11 | Switch và bảng chuyển tiếp | 62–77 | 45 |
| 5.12 | VLAN | 79–84 | 30 |
| 5.13 | Tổng hợp yêu cầu web | 86–119 | 35 |
| | Tổng | | 465 |

Các trang 11, 17, 40, 54, 61, 78, 85 là slide chuyển mục. Đọc lướt tr1–4 khi bắt đầu. Mỗi chặng có một mục tiêu tự kiểm; chọn câu cụ thể lúc học và chờ người học trả lời trước khi chữa.

## Chi tiết từng chặng

### 5.1 — Giới thiệu, dịch vụ và NIC (tr5–10)

- Tr5–6: node, link, frame; một datagram đi qua nhiều liên kết có thể dùng các giao thức và dịch vụ liên kết khác nhau. Phân biệt truyền giữa hai nút lân cận với truyền đầu cuối.
- Tr7–8: framing, truy cập kênh, MAC, truyền tin cậy theo liên kết, kiểm soát lưu lượng, phát hiện/sửa lỗi và half/full duplex. Liên hệ chức năng tương tự ở tầng vận chuyển nhưng phạm vi khác.
- Tr9–10: NIC, phần cứng/phần mềm, đường gửi và nhận; theo datagram xuống frame rồi lên tầng mạng bên nhận.
- Tự kiểm: nhận diện đơn vị dữ liệu, phạm vi của hai tầng; phân biệt half/full duplex; mô tả vai trò NIC và các dịch vụ liên kết.

### 5.2 — Phát hiện lỗi, parity, checksum (tr12–14)

- Tr12: EDC, dữ liệu D; cách bên gửi tạo phần kiểm tra và bên nhận xác định lỗi; khả năng bỏ sót lỗi.
- Tr13: parity chẵn một chiều và hai chiều; đếm bit 1, xác định bit kiểm tra; đọc ma trận hàng/cột để phát hiện và định vị một bit sai. Liên hệ khả năng phát hiện nhiều bit với giới hạn của phương pháp.
- Tr14: Internet checksum theo đơn vị 16 bit; thực hiện phép cộng bù 1, xử lý bit nhớ vòng và kiểm tra ở bên nhận. Đối chiếu cách tính đã học ở tầng vận chuyển nếu cần ôn thao tác.
- Tự kiểm: tính và kiểm tra parity một chiều, đọc vị trí lỗi đơn trong ma trận, thực hiện checksum trên dãy từ 16 bit và giải thích khả năng bỏ sót.

### 5.3 — CRC (tr15–16)

- Tr15: D, G dài r+1 bit, CRC R dài r bit; kiểm tra chia modulo 2, ghép dữ liệu và phần dư; vai trò của CRC trong Ethernet/WiFi.
- Tr16: học XOR, dịch trái r bit (thêm r số 0), chia nhị phân modulo 2 lấy phần dư, ghép R vào sau D. Sau đó kiểm tra lại chuỗi truyền bằng cùng G. Giữ đủ r bit, gồm cả số 0 đứng đầu.
- Tự kiểm: từ D/G cho trước, lập phép chia từng bước, xác định chuỗi truyền và kiểm tra phép chia ở bên nhận; phân biệt phát hiện lỗi với sửa lỗi.

### 5.4 — Đa truy cập và phân hoạch kênh (tr18–23)

- Tr18–20: point-to-point và broadcast, va chạm trên kênh dùng chung, mục tiêu của một giao thức đa truy cập lý tưởng (R, R/M, phi tập trung, đơn giản).
- Tr21: ba họ giao thức MAC (phân hoạch, ngẫu nhiên, luân phiên), phân biệt MAC ở nghĩa giao thức truy cập kênh với địa chỉ MAC.
- Tr22–23: TDMA dành khe thời gian, FDMA dành dải tần số cố định; đọc sơ đồ 6 trạm và hệ quả tài nguyên nhàn rỗi.
- Tự kiểm: phân loại tình huống kênh dùng chung/điểm-điểm và cơ chế truy cập; đọc lịch TDMA/FDMA, giải thích việc sử dụng kênh khi tải thấp.

### 5.5 — Truy cập ngẫu nhiên: ALOHA (tr24–28)

- Tr24–26: nguyên lý truyền và xử lý va chạm; điều kiện Slotted ALOHA (khung cùng độ dài, đồng bộ khe, bắt đầu ở đầu khe), truyền lại ngẫu nhiên; đọc ký hiệu S, C, E trên sơ đồ.
- Tr27: xác suất một nút thành công `p(1-p)^(N-1)`; xác suất một nút bất kỳ thành công `Np(1-p)^(N-1)`. Hiểu p, N, giới hạn hiệu suất 1/e xấp xỉ 37% trong mô hình slide.
- Tr28: Pure/Unslotted ALOHA truyền khi có frame; khoảng dễ va chạm kéo dài hai thời gian truyền frame; hiệu suất tối đa xấp xỉ 18% trong mô hình slide.
- Tự kiểm: nhận diện khe thành công/rỗng/va chạm; tính xác suất thành công từ N, p; so sánh các giả định, hoạt động và hiệu suất của hai biến thể.

### 5.6 — CSMA/CD và binary exponential backoff (tr29–33)

- Tr29–31: carrier sense, lắng nghe trước truyền; dùng sơ đồ độ trễ lan truyền giải thích va chạm vẫn có thể xảy ra; CSMA/CD phát hiện và ngừng truyền khi va chạm.
- Tr32: thuật toán NIC (tạo frame, nghe kênh, truyền, phát hiện va chạm, gửi jam, chọn K ngẫu nhiên và đợi để truyền lại). Sau lần va chạm m, slide cho `K` thuộc `{0, ..., 2^m − 1}`, thời gian đợi `K × 512 × thời gian truyền 1 bit`.
- Tr33: hiệu suất `1/(1 + 5 × tprop/ttrans)`; tprop là độ trễ lan truyền tối đa, ttrans là thời gian truyền frame cực đại theo slide. Đổi đơn vị cùng loại rồi xét hiệu suất khi tprop hoặc ttrans thay đổi.
- Tự kiểm: mô phỏng trình tự truy cập kênh; tính khoảng K/thời gian đợi khi biết m và tốc độ bit; tính và giải thích hiệu suất.

### 5.7 — Luân phiên, DOCSIS, so sánh đa truy cập (tr34–39)

- Tr34–36: so sánh phân hoạch/ngẫu nhiên theo tải; polling do nút điều khiển cấp lượt, token passing chuyền token giữa các nút, độ trễ/chi phí và điểm lỗi duy nhất.
- Tr37–38: cấu trúc modem cáp, CMTS và mạng truy cập cáp. FDM ở upstream/downstream; TDM upstream gồm khe được gán và khe tranh chấp; MAP downstream thông báo cách cấp khe, truy cập ngẫu nhiên cho yêu cầu upstream. Đọc ảnh minh họa thời gian/khe.
- Tr39: tổng hợp các họ và ví dụ triển khai (CSMA/CD Ethernet, CSMA/CA 802.11, Bluetooth/FDDI/token ring theo slide). Đây là mốc tổng hợp, không mở rộng thành thuật toán CSMA/CA chi tiết ngoài phần được trình bày.
- Tự kiểm: chọn/so sánh cơ chế theo trạng thái tải; giải thích polling/token; đọc sơ đồ MAP của DOCSIS, phân biệt khe được gán và khe tranh chấp.

### 5.8 — MAC và ARP (tr41–47)

- Tr41–43: IPv4 32 bit và MAC 48 bit; hệ 16, phạm vi dùng của địa chỉ, phân bổ MAC và đặc tính gắn với giao diện. Phân biệt địa chỉ MAC nguồn, đích, quảng bá.
- Tr44: bảng ARP chứa IP, MAC và thời hạn mục; tra bảng hoặc tìm MAC khi đã biết IP.
- Tr45–47: máy gửi thiếu ánh xạ, ARP request được quảng bá trên LAN, nút cần tìm gửi reply, cập nhật bảng ARP. Đọc địa chỉ ở thông điệp ARP và header Ethernet riêng biệt.
- Tự kiểm: giải thích khi nào cần ARP; mô tả request/reply và thay đổi bảng; xác định đích frame quảng bá và đích reply.

### 5.9 — MAC/IP khi qua router (tr48–53)

- Tr48: xác định A, B, cổng router R trên hai subnet; liên hệ route/default gateway và ARP từ chặng trước.
- Tr49–50: frame từ A mang MAC nguồn A và MAC đích cổng R gần A; khi tới R, tháo đóng gói liên kết, chuyển datagram lên tầng IP.
- Tr51–53: R chọn cổng ra, đóng frame mới có MAC nguồn cổng R phía B và MAC đích B; B nhận frame rồi lấy datagram. Theo đúng ví dụ, IP nguồn A và IP đích B giữ nguyên qua hai chặng.
- Tự kiểm: lập bảng IP nguồn/đích, MAC nguồn/đích cho từng đường link, chỉ ra thiết bị nào phải tra ARP; giải thích vì sao MAC thay đổi khi qua router.

### 5.10 — Ethernet (tr55–60)

- Tr55–56: Ethernet, bus dùng chung và LAN chuyển mạch, miền xung đột.
- Tr57–58: preamble, MAC đích/nguồn (mỗi địa chỉ 6 byte), Type, payload, CRC; phân kênh giao thức dựa vào Type; adapter chấp nhận/loại frame theo MAC đích và CRC.
- Tr59–60: Ethernet không kết nối, không tin cậy, vai trò của phục hồi ở tầng trên; CSMA/CD trong môi trường dùng chung; 802.3 có định dạng frame chung và các môi trường/tốc độ vật lý khác nhau.
- Tự kiểm: chỉ mục đích của các trường trong frame; xác định adapter nhận/loại frame; phân biệt bus và switch, giải thích tính không tin cậy/không kết nối.

### 5.11 — Switch và bảng chuyển tiếp (tr62–77)

- Tr62–64: switch lưu trữ/chuyển tiếp, trong suốt, plug-and-play; đường full-duplex riêng, nhiều phiên đồng thời nếu khác cổng ra, giới hạn khi cùng cổng ra.
- Tr65–68: bảng MAC gồm MAC, cổng, nhãn thời gian/TTL. Tự học từ MAC nguồn và cổng vào, tra MAC đích; đích chưa biết thì flood, đích đã biết cùng cổng vào thì lọc, khác cổng thì chuyển tiếp có chọn lọc. Đọc lưu đồ tr68.
- Tr69–73: theo chuỗi gửi và phản hồi trong ví dụ một switch; đọc và cập nhật bảng theo từng frame. Tr74–75: nhiều switch liên kết nhau, cùng quy tắc tự học/flood/forward.
- Tr76–77: LAN tổ chức nhỏ; so sánh switch với router theo tầng giao thức, địa chỉ tra cứu và cách lập bảng.
- Tự kiểm: truy vết một hoặc nhiều switch bằng bảng MAC từng bước; xác định cổng flood/forward/lọc; giải thích miền xung đột và phân biệt với router.

### 5.12 — VLAN (tr79–84)

- Tr79–80: miền quảng bá lớn ảnh hưởng hiệu quả và quản trị; người dùng có thể thay đổi vị trí vật lý nhưng cần giữ kết nối logic.
- Tr81–82: port-based VLAN, cách ly lưu lượng theo nhóm cổng, thành viên động; chuyển tiếp giữa VLAN cần định tuyến.
- Tr83–84: VLAN qua nhiều switch bằng trunk; thẻ 802.1Q mang VLAN ID, có TPID (giá trị 0x8100 trong slide), thông tin kiểm soát gồm VLAN ID 12 bit và ưu tiên 3 bit, CRC tính lại.
- Tự kiểm: từ sơ đồ nhóm cổng, xác định phạm vi quảng bá và luồng frame; giải thích trunk, VLAN ID và khi nào cần định tuyến giữa VLAN; nhận diện vị trí thẻ trong frame.

### 5.13 — Tổng hợp yêu cầu web (tr86–119)

- Tr86–87: kịch bản laptop kết nối mạng UIT, ISP, DNS và web server. Đọc các lớp giao thức và vai trò từng thiết bị.
- Tr88–96: DHCP cung cấp IP, default gateway, DNS server; quá trình đóng gói, chuyển tiếp qua mạng LAN.
- Tr97–103: ARP để tìm MAC của default gateway trước khi gửi DNS qua router trong kịch bản.
- Tr104–108: DNS query/response qua mạng; tr109–112: TCP thiết lập kết nối trước khi gửi HTTP theo sơ đồ; tr113–118: HTTP request/response và truyền datagram qua tuyến, trang web hiển thị.
- Tr119: nối lại dịch vụ tầng liên kết, đa truy cập, Ethernet/switch/VLAN và ví dụ liên tầng.
- Tự kiểm: kể lại trình tự logic DHCP–ARP–DNS–TCP–HTTP theo tình huống của slide; nhận diện protocol/data unit tại mỗi lớp, địa chỉ cần biết và vai trò switch/router. Khi viết lại trình tự phải giải thích quan hệ phụ thuộc, tránh học thuộc theo số slide.

## Lưu ý khi giảng các slide dễ nhầm

Các nhận xét kỹ thuật là để đọc đúng ý nguồn T5; không bổ sung phạm vi hoặc gán trọng tâm thi.

| Trang PDF | Lưu ý |
|---|---|
| 13 | Cụm “chỉ phát hiện lỗi bit đơn” là cách đơn giản hóa. Parity một chiều phát hiện số bit đảo lẻ, bỏ sót số bit đảo chẵn; parity hai chiều trong ví dụ định vị/sửa một bit sai. |
| 14 | Slide mô tả checksum UDP với “header UDP và IP” và cách so sánh checksum khá rút gọn. Đối chiếu phép cộng bù 1 đã học Ch3. Nguồn bổ sung [RFC 768](https://www.rfc-editor.org/rfc/rfc768.txt) làm rõ phần thông tin lấy từ IPv4 header được đưa vào pseudo-header của UDP. |
| 15–16 | Hai trang đã kiểm hình. Tr15 diễn đạt “độ dài r là số bit lỗi có thể được phát hiện” và “số lượng các lỗi bit nhỏ hơn r+1” thiếu điều kiện. Với đa thức sinh bậc r có hệ số tự do bằng 1, CRC phát hiện được mọi burst error có chiều dài tối đa r bit, theo tài liệu lý thuyết bổ sung [ETH Zürich, slide 5/14](https://disco.ethz.ch/courses/ss06/vs/material/chapter5/chapter5_1.pdf#page=14). Cần phân biệt chiều dài burst với số bit lỗi nằm rải rác. Tr16 số liệu trong hình rõ khi xem nguyên trang; text trích xuất đảo vị trí của các bit chia. |
| 27–28 | Chú ý số mũ trong công thức; hiệu suất 37% và 18% là giới hạn theo giả định của mô hình. Sơ đồ Pure ALOHA dùng t0−1 đến t0+1 theo đơn vị thời gian một frame. |
| 32–33 | Tr32 công thức K có số mũ `2^m`, không đọc thành `2m`. Tr33 hình đã kiểm là `1/(1 + 5tprop/ttrans)`; bản text đảo thứ tự toán hạng. “Tín hiệu tắc nghẽn” ở tr32 là jam signal của CSMA/CD. |
| 37–38 | Số tốc độ mạng cáp trong tr37 là ví dụ trên slide; cơ chế DOCSIS cần đọc theo chiều upstream/downstream và MAP, không đem các tốc độ đó làm giới hạn tổng quát mọi DOCSIS. |
| 42, 44–47 | 32 bit chỉ IPv4; TTL của bảng ARP là thời hạn lưu mục, khác TTL trong header IP. Ví dụ tr47 TTL=500, tr44 nói thường 20 phút: coi là các giá trị minh họa. Tr46 ghi IP/MAC của B cạnh chữ “đích” ở thông báo, nhưng dòng đích của Ethernet frame phản hồi xác định địa chỉ MAC của A. Khi giảng phải phân biệt trường chứa ánh xạ IP/MAC của B với địa chỉ Ethernet đích A. |
| 50–53 | Tr50 hình đã kiểm cho thấy R tháo frame và chuyển datagram lên IP. Cụm “datagram bị loại bỏ, được chuyển tới tầng IP” mâu thuẫn trong câu. Tr49 và 51–53 minh họa datagram được giữ để chuyển tiếp, phần đóng gói frame cũ được bỏ. |
| 56, 59, 62–64 | Tr59/62 nói CSMA/CD khi giải thích cơ chế Ethernet phân đoạn dùng chung; tr56/63–64 về liên kết Ethernet chuyển mạch full-duplex lại mô tả không va chạm. Giữ bối cảnh mỗi hình để tránh kết luận mọi Ethernet hiện đại luôn dùng CSMA/CD để giải quyết va chạm. |
| 65–73 | Bảng MAC học theo MAC nguồn, tra theo MAC đích. Tr68 đã kiểm hình lưu đồ. Tr69–73 in số 69.3–69.7; đây là chuỗi hoạt ảnh một ví dụ, dùng vị trí PDF 69–73 để dẫn. |
| 79, 83–84 | Tr79 gộp “MAC chưa biết” cùng lưu lượng quảng bá; trong thuật toán tr67 đó là unknown unicast được flood. Tr83–84 ghi Ethernet frame “802.1”; Ethernet cơ sở đã được nêu ở tr60 là 802.3, còn 802.1Q là chuẩn thẻ VLAN. Hình tr84 đã kiểm vị trí trường thêm và CRC; không suy ra kích thước tất cả trường từ hình không có tỷ lệ. |
| 88–118 | Chuỗi hình lặp cùng nội dung và thay đổi mũi tên theo từng bước; các trang cuối của từng nhóm (96, 103, 108, 112, 118) cho bản tổng hợp. Tr89–96 chỉ minh họa DHCP request/ACK rút gọn; xem T4 tr. 59–61 cho mô hình DORA. Slide tr112 chỉ ghi SYN/SYNACK bằng chữ nhưng hình có ACK bước cuối; TCP vẫn bắt tay ba bước. Thứ tự yêu cầu web minh họa một khách mới và DNS qua default gateway; trường hợp cache hoặc máy đã có cấu hình có thể bỏ bớt bước. |

