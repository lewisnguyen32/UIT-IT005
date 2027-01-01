# Chương 5 — Tầng liên kết và mạng cục bộ

- **Phạm vi cuối kỳ:** 5.2–5.4 theo giới hạn nhận ngày 24/12/2026. Mục 5.1 làm nền. Trong 5.3, trọng tâm là **CSMA/CD và CSMA/CA**. Với các họ đa truy cập còn lại, ưu tiên nhận diện cơ chế. Mục 5.4 có cả **VLAN**. [Giới hạn ôn tập](../../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận)
- **Cách tra tài liệu:** số trang tính từ đầu PDF. Ví dụ có nhãn *tự soạn* dùng để minh họa cách làm. Công thức chi tiết Pure ALOHA, DOCSIS và mục 5.5 nằm ở phần đọc thêm.

[Toàn cảnh Chương 4–5](../TOAN_CANH_CHUONG_4_5.md) · [Thứ tự học theo bước](../THU_TU_HOC_CUOI_KY.md) · [Chương 4 — Tầng mạng](Chuong4.md)

## 5.1 Giới thiệu tầng liên kết

*Bước 17 · LMS5_1 tr. 4–9 · T5 tr. 5–10.*

**Tầng liên kết vận chuyển một IP datagram qua một chặng**, giữa các nút láng giềng trên liên kết. Host và router đều là nút. Liên kết có thể có dây, không dây hoặc đi qua một LAN chuyển mạch. Đơn vị truyền của tầng 2 là **frame** (khung), còn đơn vị của tầng 3 là **datagram** (gói IP). Một datagram đi qua nhiều chặng có thể được đóng vào các kiểu frame khác nhau trên từng chặng.

| Dịch vụ | Việc thực hiện |
|---|---|
| Đóng khung (framing) | Bọc datagram bằng header và trailer của tầng liên kết. Trong Ethernet, các trường MAC nguồn và đích trong header xác định giao diện gửi và nhận trên chặng. |
| Truy cập kênh | Quyết định nút nào được truyền, khi nào được truyền trên môi trường dùng chung. |
| Truyền tin cậy | Nếu giao thức liên kết hỗ trợ, dùng cơ chế xác nhận và truyền lại giữa hai nút lân cận. Hữu ích hơn trên liên kết dễ lỗi, chẳng hạn Wi-Fi. |
| Điều khiển luồng | Điều tiết việc gửi để nút nhận trên liên kết theo kịp. |
| Phát hiện lỗi | Bên nhận kiểm tra bit lỗi do nhiễu, suy hao. Tùy giao thức, frame lỗi bị bỏ hoặc có cơ chế để gửi lại. |
| Sửa lỗi | Bên nhận dùng thông tin dư để tìm và sửa được một số mẫu lỗi tại chỗ. |
| Bán song công và song công toàn phần | Half-duplex cho hai đầu truyền lần lượt. Full-duplex cho hai đầu truyền đồng thời. |

**NIC** (*Network Interface Card*, card mạng/adapter) và chip mạng triển khai các chức năng tầng liên kết và tầng vật lý. NIC có thể nối bus hệ thống như PCI, phối hợp phần cứng, firmware và phần mềm. Ở đầu gửi, NIC nhận datagram từ tầng mạng, đóng frame, tạo thông tin kiểm lỗi rồi truyền. Ở đầu nhận, NIC xử lý frame theo giao thức liên kết, kiểm lỗi, tách datagram hợp lệ và giao lên tầng mạng.

*Ví dụ tự soạn.* A kết nối Wi-Fi với router R, còn R kết nối Ethernet với LAN của B. R lấy IP datagram từ frame Wi-Fi, xử lý ở tầng mạng, rồi đóng **frame Ethernet mới** với địa chỉ MAC của cổng ra R và của nút kế tiếp. Truyền lại tại một liên kết có thể tiết kiệm việc gửi lại qua cả đường đi. TCP vẫn cần cơ chế đầu cuối vì thất lạc cũng có thể xảy ra ở các chặng khác hoặc tại router.

## 5.2 Phát hiện và sửa lỗi

### 5.2.1 Bit kiểm lỗi và parity

*Bước 18 · LMS5_2 tr. 2–3 · T5 tr. 12–13.*

Gọi `D` là dữ liệu cần bảo vệ, có thể gồm cả header. Bên gửi tính `EDC` (*Error Detection and Correction*) từ `D` và gửi cả hai. Bên nhận kiểm tra cặp nhận được `D′, EDC′`. Kết quả hợp lệ nghĩa là phép kiểm **chưa phát hiện lỗi**. Khả năng phát hiện hoặc sửa phụ thuộc thuật toán và mẫu lỗi. Các cơ chế sửa lỗi dùng dữ liệu dư để khôi phục một số lỗi ngay tại bên nhận (FEC).

**Parity một chiều.** Với parity chẵn, thêm một bit để tổng số bit `1` trong chuỗi gồm dữ liệu và parity là **chẵn**. Bit parity bằng XOR của toàn bộ bit dữ liệu. Với parity lẻ, đảo bit parity so với trường hợp chẵn. Ví dụ `101100` có ba bit `1`, nên parity chẵn là `1` và chuỗi gửi là `1011001`. Khi kiểm tra, tính cả bit parity. Một bit bị đảo luôn bị phát hiện. Tổng quát, parity một chiều phát hiện mọi **số lẻ** bit đảo, bỏ sót **số chẵn** bit đảo và chưa đủ thông tin để biết vị trí bit sai.

**Parity hai chiều.** Xếp dữ liệu thành ma trận. Thêm bit parity cho từng hàng, từng cột và bit góc để hoàn tất cả hàng và cột parity. Với **một bit bị đảo**, hàng và cột sai giao nhau tại bit cần sửa. Nếu có nhiều bit sai, cần nhận diện khả năng mơ hồ. Chẳng hạn bốn lỗi ở bốn góc hình chữ nhật làm mỗi hàng/cột liên quan có hai bit đảo, nên cả hai kiểm tra có thể cùng qua.

*Ví dụ tự soạn.* Dùng parity chẵn. Lúc gửi, ô hàng 2 cột 4 bằng `0`. Giả sử nó thành `1` trên đường truyền, bên nhận có bảng sau.

| Hàng | Cột 1 | Cột 2 | Cột 3 | Cột 4 | Parity hàng | Số bit `1` nhận được |
|---|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 0 | 1 | 1 | 1 | 4 |
| 2 | 0 | 1 | 1 | **1** | 0 | **3** |
| Parity cột | 1 | 1 | 0 | 1 | 1 | 4 |
| Số bit `1` nhận được | 2 | 2 | 2 | **3** | 2 | |

Hàng 2 và cột 4 cùng có số `1` lẻ. Với giả thiết chỉ một lỗi, đổi giao điểm về `0` để cả hai cùng trở về chẵn.

### 5.2.2 Internet checksum

*Bước 18 · LMS5_2 tr. 4 · T5 tr. 14.*

Internet checksum trong ví dụ slide thuộc **UDP**. Cách làm là gộp các byte thành từ 16 bit, cộng bù một (*one’s-complement addition*) rồi đảo bit của kết quả.

1. Khi tính, đặt trường checksum bằng `0`. Nếu số byte lẻ, đệm một byte `0` vào cuối **chỉ để tính**.
2. Cộng các từ 16 bit. Mỗi khi có carry vượt bit 16, cộng phần carry vòng lại vào 16 bit thấp. Lặp lại nếu còn carry. Gọi kết quả là `S`.
3. Checksum là `~S & 0xFFFF`, tức đảo đúng 16 bit. Bên nhận cộng theo cùng cách, lần này gồm cả checksum nhận được. Tổng đủ `16` bit `1` (`0xFFFF`) thì phép kiểm đạt.

*Ví dụ tự soạn.* Hai từ cần bảo vệ là `0xF234` và `0x2BCD`. Tổng thường `0x11E01` có carry `1`. Cộng vòng `0x1E01 + 1 = 0x1E02`. Đảo 16 bit được checksum **`0xE1FD`**. Khi kiểm, `0x1E02 + 0xE1FD = 0xFFFF`. Hai lỗi làm các phần tăng và giảm triệt tiêu nhau, hoặc việc đảo thứ tự các từ 16 bit, có thể cho cùng checksum.

**Làm rõ cách đọc slide.** LMS5_2 tr. 4 viết “header UDP và IP”. Với UDP trên IPv4, phần tính gồm UDP header, UDP data và **pseudo-header** có IP nguồn, IP đích, byte `0`, protocol và UDP Length. Pseudo-header được dựng để tính, nên không thêm vào UDP datagram gửi đi. Khi tính ra `0x0000`, bên gửi ghi `0xFFFF` vào trường checksum. Trên IPv4, bên gửi ghi `0x0000` khi bỏ qua checksum UDP. [RFC 768](https://www.rfc-editor.org/rfc/rfc768.html) · [RFC 1071, mục 1](https://www.rfc-editor.org/rfc/rfc1071.html#section-1)

### 5.2.3 CRC (Cyclic Redundancy Check)

*Bước 19 · LMS5_2 tr. 5–6 · T5 tr. 15–16.*

CRC xem chuỗi bit như đa thức nhị phân. Phép cộng và trừ modulo 2 đều là **XOR**, không có nhớ hay mượn. Ví dụ `1100 XOR 1011 = 0111`. Ethernet và Wi-Fi dùng CRC để phát hiện lỗi khung.

| Ký hiệu | Ý nghĩa |
|---|---|
| `D` | Chuỗi bit dữ liệu. |
| `G` | Chuỗi bit của đa thức sinh, hai bên cùng biết. Nếu dài `m` bit và bắt đầu bằng `1` thì bậc là `r = m − 1`. |
| `R` | Phần dư CRC, biểu diễn bằng đúng `r` bit, kể cả các số `0` ở đầu. |
| `D × 2^r` | `D` dịch trái `r` vị trí, tương đương nối `r` bit `0`. |

**Bên gửi.** Chia modulo 2 `D × 2^r` cho `G`, lấy dư `R`. Để chia, canh bit `1` đầu của `G` vào bit `1` ngoài cùng bên trái của số đang chia, XOR và lặp tới khi phần còn lại có bậc nhỏ hơn `G`. Chuỗi gửi `T = (D × 2^r) XOR R` là chuỗi ghép **`D || R`**. **Bên nhận** chia `T′` cho chính `G`. Dư khác `0` thì phát hiện lỗi. Dư bằng `0` thì đạt phép kiểm.

*Ví dụ tự soạn.* `D = 101101`, `G = 1011` dài `4` bit, nên `r = 3`.

```text
  101101000       D nối 000
⊕ 101100000       G đặt ở bit 1 cao nhất
  000001000
⊕ 000001011       G đặt ở bit 1 kế tiếp
  000000011       dư R = 011
```

Gửi `101101011`. Phía nhận XOR lần lượt với `101100000` và `000001011` cho dư `000`. Nếu bit cuối bị đảo, nhận `101101010`, dư là `001` và phát hiện lỗi. Giữ `011` đủ ba bit để chuỗi gửi có đúng số bit kiểm tra.

**Quy ước trong đề.** Nếu đề gọi bộ sinh dài **`r` bit** thì CRC dài **`r−1` bit** và dịch trái `r−1`. Nếu bộ sinh được ghi dài **`r+1` bit** như LMS thì phần dư dài **`r` bit**. Xác định bậc từ độ dài thật của `G` trước khi thay số.

**Khả năng phát hiện.** Khi `G` bậc `r` (`r ≥ 1`) có hệ số tự do bằng `1` (bit cuối là `1`), CRC phát hiện mọi **cụm lỗi (burst) có chiều dài ≤ `r` bit**. Chiều dài cụm tính từ vị trí lỗi đầu đến vị trí lỗi cuối, kể cả các bit ở giữa. LMS5_2 tr. 5 và T5 tr. 15 diễn đạt theo “số bit lỗi”, dễ nhầm với các lỗi rời rạc. Khả năng phát hiện mẫu lỗi dài hơn phụ thuộc `G`. Phép kiểm CRC thông thường dùng để phát hiện lỗi. [Slide bổ sung ETH Zürich, tr. 14](https://disco.ethz.ch/courses/ss06/vs/material/chapter5/chapter5_1.pdf#page=14)

## 5.3 Giao thức đa truy cập

### 5.3.1 Môi trường dùng chung và phân hoạch kênh

*Bước 20 · LMS5_3 tr. 2–6, 19 · T5 tr. 18–23.*

- **Điểm–điểm:** hai đầu kết nối qua một liên kết riêng, ví dụ máy nối một cổng switch Ethernet. **Quảng bá/dùng chung:** nhiều nút chia sẻ cùng môi trường, ví dụ Wi-Fi, Ethernet bus, mạng truy cập cáp và vô tuyến vệ tinh.
- **Xung đột (collision)** xảy ra khi tín hiệu các lượt phát chồng lên nhau tại nơi nhận, làm hỏng việc thu. **Giao thức MAC** (*Medium Access Control*) quy định cách truy cập kênh và dùng chính kênh đó để phối hợp. **Địa chỉ MAC** là định danh giao diện dùng trong frame, thuộc mục 5.4.
- **Mô hình MAC lý tưởng** (T5 tr. 20) có kênh tốc độ `R` bps. Khi một nút cần gửi, nó dùng `R`. Khi `M` nút cần gửi, mỗi nút đạt trung bình `R/M`. Mô hình còn mong muốn cách điều phối đơn giản, phi tập trung, không cần nút điều khiển riêng hay đồng bộ khe.

| Họ giao thức | Cách chia sẻ | Điểm nhận diện |
|---|---|---|
| Phân hoạch kênh (*channel partitioning*) | Cấp khe thời gian, dải tần hoặc mã | Phần cấp cố định bị bỏ trống nếu chủ phần đó không gửi. |
| Truy cập ngẫu nhiên (*random access*) | Nút tranh quyền dùng kênh, mỗi lượt phát có thể dùng cả tốc độ `R` | Có thể va chạm. Giao thức quy định cách chờ và thử lại. |
| Luân phiên (*taking turns*) | Cấp lượt bằng polling hoặc chuyền token | Truyền khi có quyền. Cần bản tin điều khiển và thời gian chờ lượt. |

- **TDMA** (*Time Division Multiple Access*). Một vòng có các khe cố định. Mỗi trạm được gán khe riêng, độ dài khe theo thời gian truyền frame. Ví dụ bốn trạm, chỉ trạm 1 và 3 có frame thì khe 2 và 4 bỏ trống.
- **FDMA** (*Frequency Division Multiple Access*). Chia phổ thành các dải riêng. Trạm đang rảnh để dải của nó trống, trạm khác vẫn dùng phần đã cấp cho mình.
- **CDMA** (*Code Division Multiple Access*). Nhận diện bằng việc phân biệt người dùng theo mã trên môi trường chung. Sơ đồ LMS ghi nhánh mã là “CMD”, tương ứng với **CDMA**.

Trong mô hình chia đều cố định cho `N` nút, TDMA/FDMA cấp cho mỗi nút trung bình `R/N` ngay cả khi chỉ một nút hoạt động. Cách phân hoạch giúp chia kênh công bằng khi tải cao. Khi tải thấp, nút hoạt động trong họ truy cập ngẫu nhiên có thể tận dụng phần lớn kênh nếu ít tranh chấp. Khi tải cao, số lượt phát chồng lấn có thể tăng.

### 5.3.2 Pure ALOHA và Slotted ALOHA

*Bước 21 · LMS5_3 tr. 7–10, 19 · T5 tr. 24–28.*

| | Pure ALOHA | Slotted ALOHA |
|---|---|---|
| Khi bắt đầu phát | Vừa có frame thì gửi. | Gửi ở đầu khe kế tiếp. |
| Cấu trúc thời gian | Thời gian liên tục, các nút không cần đồng bộ khe. | Đồng bộ khe, mỗi khe dài đúng một thời gian truyền frame `T = L/R` với các frame cùng kích thước. |
| Khi đụng độ | Sau khi xác định gửi thất bại, đợi một khoảng ngẫu nhiên trước khi thử lại. | Thử lại trong mỗi khe sau với xác suất `p` cho tới khi thành công. |
| Cửa sổ dễ va chạm | Hai khung có thể chồng nhau một phần. Với frame bắt đầu lúc `t₀`, các lượt khác bắt đầu trong `(t₀−T, t₀+T)` có thể đụng, bỏ qua trễ lan truyền. | Các lượt phát cạnh tranh có chung đầu khe. Một khe thành công khi đúng một nút gửi. Khe trống khi không nút nào gửi. |

*Ví dụ tự soạn.* Một frame mất `1 ms` để gửi. A có frame lúc `0,4 ms`, B có frame lúc `1,1 ms`. Pure gửi ngay, hai lượt phát chồng từ `1,1` đến `1,4 ms`. Slotted gửi ở đầu khe `1 ms` và `2 ms`, hai frame nằm ở hai khe kế tiếp. Nếu các nút vừa đụng độ đều phát lại ở mọi khe (`p = 1`), chúng sẽ tiếp tục đụng. Ngẫu nhiên hóa tạo cơ hội chỉ một nút gửi ở một khe.

**Hiệu suất Slotted ALOHA (tính thêm theo slide).** Giả sử `N` nút luôn có frame, mỗi nút quyết định phát độc lập với xác suất `p` trong mỗi khe. Đây là mô hình tính hiệu suất lúc nhiều nút hoạt động. Trong mô tả hoạt động, `p` dùng cho lần thử lại sau xung đột.

| Sự kiện | Xác suất |
|---|---|
| Một nút **được chỉ tên** thành công | `p(1−p)^(N−1)` |
| Đúng một nút bất kỳ thành công | `η = Np(1−p)^(N−1)` |
| Khe rỗng | `(1−p)^N` |
| Khe xung đột | `1 − (1−p)^N − Np(1−p)^(N−1)` |

Với `N > 1`, cực đại tại `p* = 1/N`. Khi `N` rất lớn, `η_max → 1/e ≈ 36,8%`. Đây là giới hạn của mô hình nhiều nút luôn có frame. Khi chỉ một nút phát ở mọi khe, nó có thể dùng toàn kênh. *Ví dụ tự soạn.* `N = 4`, `p = 1/4` thì một nút được chỉ tên thành công với xác suất `27/256`, còn một nút bất kỳ thành công với xác suất `27/64 ≈ 42,19%`. T5 tr. 28 nêu mốc khoảng `18%` của Pure ALOHA, kém Slotted vì cửa sổ dễ va chạm dài gấp đôi.

### 5.3.3 CSMA, CSMA/CD và Ethernet backoff

*Bước 22 · LMS5_3 tr. 11–15, 19 · T5 tr. 29–33, 39.*

**CSMA** (*Carrier Sense Multiple Access*) nghe kênh trước khi phát. Nút phát khi nghe kênh rảnh và trì hoãn khi nghe kênh bận. Ví dụ A đã phát, nhưng tín hiệu **chưa lan tới B**, nên B vẫn có thể nghe rỗi và bắt đầu gửi. Vì vậy hai lượt phát có thể chồng nhau dù cả hai đã nghe trước. Khoảng cách lớn làm trễ lan truyền tăng.

**CSMA/CD** (*Collision Detection*) áp dụng cho Ethernet dùng chung, bán song công. NIC tạo frame, nghe trước rồi **tiếp tục theo dõi kênh trong lúc phát**. Nếu phát hiện đụng độ, NIC ngừng phát frame và gửi tín hiệu **jam** để các trạm liên quan nhận biết va chạm. NIC chọn thời gian chờ ngẫu nhiên, rồi quay lại bước nghe kênh. Dừng sớm giảm thời gian kênh bị chiếm bởi một frame đã hỏng. Nếu phát xong mà chưa phát hiện va chạm, NIC kết thúc lượt phát ở tầng MAC.

Sau lần va chạm thứ `m` của **cùng frame**, theo mô hình slide, chọn ngẫu nhiên `K ∈ {0, 1, …, 2^m−1}`. Cận trên của miền chọn tăng, còn mỗi lần có thể bốc được giá trị từ `0`. Ở tốc độ `R` bps, một bit time bằng `1/R` giây.

```text
Thời gian đợi = K × 512 bit time = K × 512/R giây
```

*Ví dụ tự soạn.* Sau lần đụng độ thứ 4, `K` từ `0` đến `15`. Ở `100 Mb/s`, nếu chọn `K = 12` thì đợi `6144/100 000 000 s = 61,44 µs`, rồi nghe lại. Trong mô hình phát hiện va chạm, bên phát cần còn đang phát khi tín hiệu từ đầu xa quay lại, nên `L_min/R ≥ 2t_prop` với `L_min` tính theo bit và `t_prop` là trễ một chiều xa nhất. Ví dụ lý tưởng ở `10 Mb/s` và `t_prop = 25,6 µs` cho cận dưới `512 bit = 64 byte`.

*Bổ sung triển khai.* Slot time `512` bit áp dụng cho Ethernet `10/100 Mb/s` half-duplex. Trong chuẩn 802.3, miền chọn backoff lấy số mũ `min(m, 10)` và MAC bỏ frame sau `16` lần phát thất bại tính cả lần đầu. Khi đề cho mô hình của slide, dùng miền và thông số theo dữ kiện đề. [UNH InterOperability Laboratory, kiểm chuẩn backoff 802.3](https://www.iol.unh.edu/sites/default/files/testsuites/ethernet/MAC/MAC_Test_Suite_v5.3.pdf#page=91) · [Cisco, slot time và backoff Ethernet](https://www.cisco.com/en/US/docs/internetworking/troubleshooting/guide/tr1904.html)

**Hiệu suất theo slide** `η ≈ 1 / (1 + 5t_prop/t_trans)`, với `t_prop` là trễ lan truyền **một chiều tối đa** giữa hai nút LAN và `t_trans = L_max/R` là thời gian đẩy frame kích thước tối đa lên kênh. Lấy hai thời gian cùng đơn vị. Ví dụ `t_prop = 3 µs`, `t_trans = 120 µs` cho `η ≈ 88,89%`. Nếu giảm `t_prop` hoặc tăng `t_trans`, hiệu suất tiến gần `1`. IEEE 802.3 Ethernet qua switch dùng liên kết full-duplex ngày nay hoạt động không cần cơ chế phát hiện va chạm của đường truyền chia sẻ.

### 5.3.4 CSMA/CA trong Wi-Fi 802.11

*Bước 22 · LMS5_3 tr. 19 và T5 tr. 39 nêu ứng dụng. Cơ chế dưới đây bổ sung từ tài liệu 802.11.*

Wi-Fi khó phát hiện va chạm trong lúc phát vì tín hiệu phát của chính trạm lấn át tín hiệu khác. Thêm vào đó, có thể có **nút ẩn**: A và C nằm ngoài vùng nghe của nhau nhưng cùng tới được B, nên mỗi trạm có thể nghe kênh rảnh và cùng gây nhiễu tại B. CSMA/CA (*Collision Avoidance*) giảm xác suất đụng độ bằng nghe kênh, chờ ngẫu nhiên và cơ chế dành kênh tùy chọn. [IEEE 802.11 tutorial, tr. 3–5](https://www.ieee802.org/11/Tutorial/MAC.pdf#page=3)

1. Bên gửi cảm nhận kênh. Theo DCF (*Distributed Coordination Function*), kênh đã rảnh đủ **DIFS** (*DCF Interframe Space*) và trạm không còn backoff đang chờ thì có thể phát. Khi phải backoff, đợi kênh rảnh đủ DIFS rồi đếm ngược số khe đã chọn ngẫu nhiên. Kênh bận thì tạm dừng đếm. Khi kênh lại rỗi đủ DIFS, tiếp tục đếm.
2. Khi bộ đếm backoff về **0**, trạm được gửi frame dữ liệu. Trong trao đổi unicast kèm ACK, bên nhận giải mã đúng và nhận frame dành cho mình thì đợi **SIFS** (*Short Interframe Space*) rồi gửi **ACK**. `SIFS < DIFS` giúp ACK có cơ hội đi trước trạm mới tranh kênh.
3. ACK đến đúng hạn thì lượt gửi được xác nhận. Nếu hết hạn chưa thấy ACK, có thể **frame dữ liệu không tới đúng** (ví dụ va chạm hoặc nhiễu), hoặc **dữ liệu đã tới nhưng ACK trên đường về thất lạc/lỗi**. Bên gửi xem lần gửi chưa được xác nhận, chọn lại backoff trong cửa sổ tranh chấp đã tăng nếu còn được tăng, rồi thử lại theo quy tắc tới giới hạn. Thiếu ACK chỉ cho biết lần gửi chưa được xác nhận.

**RTS/CTS (tùy chọn).** Sau khi giành được kênh, trạm gửi có thể phát `RTS` (*Request to Send*) và trạm nhận đáp `CTS` (*Clear to Send*). Chuỗi thành công là `RTS → SIFS → CTS → SIFS → DATA → SIFS → ACK`. Trạm nghe được RTS hoặc CTS dùng trường Duration để biết khoảng thời gian cần hoãn phát. A và C cùng nghe được CTS của B thì tránh phát chồng lên dữ liệu gửi tới B trong thời gian đã dành. RTS vẫn có thể va chạm và hai frame điều khiển làm tăng chi phí. [IEEE 802.11 tutorial, tr. 3–5](https://www.ieee802.org/11/Tutorial/MAC.pdf#page=3) · [Cisco, cơ chế DCF](https://www.cisco.com/en/US/docs/solutions/Enterprise/Mobility/emob30dg/WANQoS.html)

| Trường hợp | Điểm cần nhận ra |
|---|---|
| Ethernet chia sẻ, bán song công | CSMA/CD phát hiện đụng độ **đang lúc gửi**, dùng jam và backoff. |
| Wi-Fi 802.11 | CSMA/CA giảm đụng độ **trước khi gửi**, nhận ACK để biết unicast thành công. |
| Ethernet chuyển mạch full-duplex | Các liên kết điểm–điểm tách nhau, mỗi đầu có thể gửi và nhận đồng thời. |

### 5.3.5 Polling và token passing

*Bước 23 · LMS5_3 tr. 16–19 · T5 tr. 34–39.*

| | Polling (thăm dò) | Token passing (chuyền thẻ) |
|---|---|---|
| Ai cấp lượt? | Nút điều khiển lần lượt mời các nút khách truyền. | Token là bản tin cấp quyền, chuyền theo thứ tự giữa các nút. |
| Khi có quyền | Khách truyền trong lượt được mời. | Nút có frame thì gửi trong lượt. Nếu rỗng, chuyền token đi. |
| Vì sao tránh va chạm? | Một lượt chỉ cấp cho một nút theo quy tắc. | Khi hệ thống có đúng một token hợp lệ, chỉ nút đang giữ token được gửi dữ liệu. |
| Chi phí và điểm lỗi | Có câu hỏi thăm dò, phải chờ tới lượt. Nút điều khiển hỏng có thể làm ngưng cấp lượt. | Phải chuyền token và chờ token tới. Token mất cần được phục hồi. |

Khi ít nút có dữ liệu, người giữ token có thể truyền ở tốc độ kênh trong lượt được phép, dù mỗi vòng vẫn có thời gian chuyền token qua các nút rảnh. Một nút chạy một mình trong truy cập ngẫu nhiên có thể tận dụng kênh tốt hơn vì ít chi phí điều phối. Ví dụ nhận diện trong slide gồm Bluetooth dùng điều phối lượt và FDDI/Token Ring dùng token.

## 5.4 Mạng cục bộ (LAN)

### 5.4.1 Địa chỉ MAC và ARP trong cùng subnet

*Bước 24 · LMS5_4 tr. 2–7 · T5 tr. 41–47 · sơ đồ LMS Ch5.*

| | Địa chỉ IPv4 | Địa chỉ MAC Ethernet |
|---|---|---|
| Tầng, độ dài | Tầng 3, `32 bit` | Tầng 2, `48 bit = 6 byte` |
| Mục đích | Chuyển datagram tới đích qua các mạng IP | Chuyển frame tới giao diện đích trên liên kết/LAN |
| Cách ghi | Bốn octet thập phân, có thể kèm prefix như `/24` | 12 chữ số hex, mỗi chữ số là `4 bit`, ví dụ `02-00-00-00-01-45` |
| Khi di chuyển giao diện | Địa chỉ thường đổi theo subnet được kết nối | MAC gắn với NIC, có thể cài lại bằng phần mềm |

MAC còn gọi là **địa chỉ vật lý, địa chỉ LAN, địa chỉ Ethernet**. Theo cách chia địa chỉ cấp toàn cục điển hình trên sơ đồ LMS, `24 bit` đầu là khối IEEE cấp cho tổ chức/nhà sản xuất (OUI) và `24 bit` cuối do tổ chức cấp cho giao diện. Một thiết bị có thể có nhiều giao diện và nhiều địa chỉ. MAC broadcast toàn bit `1`, viết `FF-FF-FF-FF-FF-FF` hoặc `ffff.ffff.ffff`.

**ARP** (*Address Resolution Protocol*) tìm **MAC của giao diện trên cùng liên kết khi đã biết IPv4 của giao diện đó**. Host và router lưu bộ nhớ đệm ARP dạng `<IPv4, MAC, thời gian tồn tại>` cho các láng giềng cần giao tiếp. Bản ghi hết hạn sẽ bị loại. Slide lấy mốc thường khoảng 20 phút để minh họa, thời gian thật tùy hệ thống và khác với TTL trong IPv4 header.

Khi A gửi cho B, xét đường đi trước, rồi mới hỏi ARP. Trong bài subnet cơ bản, A dùng mask của mình để so `IP_A AND mask` với `IP_B AND mask`. Nếu cùng mạng trực tiếp, IP cần phân giải là `IP_B`. Nếu đi qua router, IP cần phân giải là **IP của next hop trên liên kết của A**, thường là default gateway. Dòng cache còn hạn thì dùng luôn. Nếu thiếu dòng, A dùng quy trình dưới đây.

1. A gửi **ARP Request broadcast** trong miền quảng bá. Frame có MAC nguồn của A, MAC đích toàn `FF`. Bản tin ARP bên trong mang IP/MAC của A và IP của giao diện được hỏi. ARP được đóng trực tiếp trong frame Ethernet, với EtherType `0x0806`. [RFC 826](https://www.rfc-editor.org/rfc/rfc826.html)
2. Các nút thuộc miền quảng bá có thể nhận request. Thông thường, nút sở hữu IP được hỏi gửi **ARP Reply** unicast về MAC của A. Trong bản tin ARP Reply, **Sender IP/MAC** là cặp của nút trả lời, **Target IP/MAC** là cặp của A. Ở LMS5_4 tr. 6, dòng bên trong liệt kê cặp ánh xạ mà bên trả lời cung cấp, còn địa chỉ Ethernet đích bên dưới hình là MAC của A.
3. A lưu ánh xạ và dùng MAC vừa học để gửi **frame dữ liệu unicast** chứa IP datagram. Router ngăn ARP broadcast thông thường đi sang mạng khác. Các switch lớp 2 chuyển broadcast trong cùng VLAN.

*Ví dụ tự soạn.* A `192.0.2.69/26` có MAC `02-00-00-00-01-45`. B `192.0.2.117/26` có MAC `02-00-00-00-01-75`. `/26` là mask `255.255.255.192`, hai IP đều thuộc `192.0.2.64/26`. Viết tắt MAC là `M_A` và `M_B`.

| Lượt | MAC nguồn → MAC đích của frame | Thông tin cần đọc |
|---|---|---|
| ARP Request | `M_A → FF-FF-FF-FF-FF-FF` | Hỏi ai có `192.0.2.117`. |
| ARP Reply | `M_B → M_A` | `192.0.2.117` ứng với `M_B`. |
| Dữ liệu của A | `M_A → M_B` | Datagram `192.0.2.69 → 192.0.2.117`. |

Bản ghi `192.0.2.117 → M_B` dùng lại được khi còn hợp lệ. DNS giải tên miền thành địa chỉ IP, ARP giải IP của nút kề thành MAC, còn bảng MAC của switch ánh xạ MAC sang **cổng**.

### 5.4.2 IP và MAC trên đường qua router

*Bước 25 · LMS5_4 tr. 8–13 · T5 tr. 48–53.*

1. Đặt **IP nguồn = IP đầu gửi**, **IP đích = IP đầu nhận**. Với đường đi IP thông thường, không có NAT, hai địa chỉ này được giữ qua các router. Router vẫn xử lý những trường như TTL.
2. Trên **mỗi chặng Ethernet**, xác định giao diện phát và cổng/giao diện của **nút IP kế tiếp**. MAC nguồn là MAC của giao diện phát trên chặng đó, MAC đích là MAC của next hop. Khi cần, bên phát tra hoặc gửi ARP để lấy MAC next hop.
3. Router nhận frame gửi cho cổng của mình, gỡ phần bao tầng 2, lấy datagram lên IP để tra bảng chuyển tiếp, rồi đóng vào frame mới. Switch tầng 2 trên cùng đoạn chuyển frame theo MAC, nên việc đi qua switch không làm thay cặp MAC nguồn/đích. Nếu next hop vẫn là một router khác, MAC đích thuộc **cổng vào của router đó**. Chỉ ở mạng chứa host đích mới dùng MAC của host đích.

*Ví dụ tự soạn.* Giữ A là `192.0.2.69/26`. A gửi cho C `198.51.100.23/24` qua R. R có cổng trái `192.0.2.65/26` (`M_RL`) và cổng phải `198.51.100.1/24` (`M_RP`). Gọi MAC của A/C là `M_A`/`M_C`, A dùng gateway `192.0.2.65`, C dùng gateway `198.51.100.1`. Ví dụ bỏ qua NAT.

| Chặng | IP nguồn → IP đích của datagram | MAC nguồn → MAC đích của frame | IP được hỏi ARP nếu thiếu dòng |
|---|---|---|---|
| A → R | `192.0.2.69 → 198.51.100.23` | `M_A → M_RL` | `192.0.2.65` |
| R → C | `192.0.2.69 → 198.51.100.23` | `M_RP → M_C` | `198.51.100.23` |
| C → R (trả lời) | `198.51.100.23 → 192.0.2.69` | `M_C → M_RP` | `198.51.100.1` |
| R → A (trả lời) | `198.51.100.23 → 192.0.2.69` | `M_RL → M_A` | `192.0.2.69` |

T5 tr. 50 có câu dịch “datagram bị loại bỏ”. Trong tình huống này, thao tác đúng là **tách datagram ra khỏi frame và chuyển datagram lên IP**, như LMS5_4 tr. 10. Frame cũ kết thúc ở router.

### 5.4.3 Ethernet, cấu trúc frame và cáp

*Bước 26 · LMS5_4 tr. 15–17 · T5 tr. 55–60.*

**Ethernet** là họ công nghệ LAN có dây thuộc IEEE 802.3, có nhiều tốc độ và môi trường vật lý như cáp đồng xoắn đôi, cáp đồng trục đời cũ và cáp quang. Kiểu **bus** dùng một đường chia sẻ và một miền xung đột. Kiểu **switched Ethernet** nối các thiết bị vào các cổng switch riêng biệt. Liên kết full-duplex cho phép đồng thời hai chiều. Tên chuẩn có thể cho biết tốc độ và môi trường, ví dụ `100BASE-TX` dùng cặp xoắn và `100BASE-FX` dùng quang. [T5 tr. 60](<../../../Lý thuyết/Chương 5 - Tầng liên kết và mạng cục bộ.pdf#page=60>)

Các trường xuất hiện trên đường truyền theo thứ tự trong bảng.

| Trường | Độ dài | Chức năng |
|---|---:|---|
| Preamble + SFD | `7 + 1 byte` | 7 byte `10101010` theo sau bởi `10101011` theo cách slide vẽ. Đồng bộ xung và báo bắt đầu frame. |
| Destination MAC | `6 byte` | MAC đích, ví dụ MAC của NIC nhận hoặc MAC broadcast. |
| Source MAC | `6 byte` | MAC nguồn của NIC gửi. |
| Length/Type | `2 byte` | Trong dạng dùng EtherType, xác định bên nhận giao payload cho giao thức nào. Ví dụ IPv4 `0x0800`, ARP `0x0806`. |
| Data + pad | `46–1500 byte` | Chứa dữ liệu giao thức bên trên, thêm đệm nếu cần đạt kích thước tối thiểu. |
| FCS | `4 byte` | Mang kết quả CRC-32 tính từ MAC đích đến hết Data + pad, gồm cả thẻ VLAN nếu có. Preamble và SFD đứng ngoài phần tính. |

**Kích thước và phần đệm** (bổ sung để làm bài). Tính từ MAC đích đến hết FCS, frame thường không gắn thẻ có `6 + 6 + 2 + (46…1500) + 4 = 64…1518 byte`. Preamble/SFD đứng trước và thêm 8 byte trên đường truyền. Với một datagram dài `40 byte`, pad `6 byte` cho payload đủ `46`, frame tính từ MAC đích dài `64 byte`. MTU Ethernet thường là `1500 byte` cho datagram, lớn nhất `1518 byte` khi tính cả header và FCS của frame không gắn thẻ. [IEEE 802.3, sơ đồ trường](https://www.ieee802.org/misc-docs/GlobeCom2009/IEEE_802d3_Law.pdf#page=4) · [IEEE 802.3 EFM, độ dài frame](https://www.ieee802.org/3/efm/public/may02/oksman_1_0502.pdf#page=3)

**Adapter nhận hay bỏ frame?** Với bài cơ bản chỉ xét unicast và broadcast, frame qua kiểm FCS rồi được nhận nếu **MAC đích trùng MAC của adapter** hoặc là **MAC broadcast**. Frame mang MAC unicast của máy khác bị bỏ tại adapter, kể cả FCS đúng. Frame phát hiện lỗi FCS bị bỏ, kể cả khi MAC đích trùng. Type giúp phân kênh lên IPv4, ARP hoặc giao thức tương ứng. Ethernet **không kết nối** vì không bắt tay trước mỗi lượt trao đổi và **không cung cấp truyền tin cậy** vì không có ACK/NAK để khôi phục từng frame lỗi ở giao diện Ethernet. Nếu lớp trên dùng TCP thì TCP có cơ chế truyền lại khi phát hiện mất. UDP không tự phục hồi frame mất.

**Cáp và đầu nối** (bổ sung luyện dạng thực hành). `10BASE-T` là Ethernet `10 Mb/s`, `BASE` chỉ baseband và `T` chỉ cặp xoắn, thường dùng đầu RJ-45. `10BASE2` là bus cáp đồng trục mỏng, thường dùng BNC. AUI là giao diện 15 chân trên thiết bị cũ dùng để nối transceiver. [Cisco, 10BASE-T và 100BASE-TX](https://www.cisco.com/c/en/us/support/docs/routers/10000-series-routers/46792-ethbase.html) · [Cisco, cổng AUI](https://www.cisco.com/c/en/us/support/docs/routers/1600-series-routers/46791-ethaui.html)

| Với cổng 10/100 cặp xoắn kiểu cũ, không bật Auto-MDIX | Loại cáp |
|---|---|
| PC ↔ switch/hub, router ↔ switch/hub | **Thẳng**, ghép MDI với MDI-X. |
| PC ↔ PC, PC ↔ router, router ↔ router | **Chéo**, ghép MDI với MDI. |
| Switch ↔ switch, switch ↔ hub, hub ↔ hub | **Chéo**, ghép MDI-X với MDI-X. |

Cáp chéo đổi cặp phát với cặp nhận. Với Auto-MDIX hoạt động, thiết bị tự điều chỉnh và có thể dùng một trong hai kiểu cáp. [Cisco, bảng cáp theo thiết bị](https://www.cisco.com/c/en/us/support/docs/routers/10000-series-routers/46792-ethbase.html) · [Cisco, Auto-MDIX](https://www.cisco.com/c/en/us/td/docs/switches/lan/catalyst2960/software/release/15-2_3_e/consolidated_guide/b_1523e_2960p_2960c_cg/m_1522e_int_automdix_2960s_cg.html)

### 5.4.4 Switch, tự học và các miền mạng

*Bước 27 · LMS5_4 tr. 19–25 · T5 tr. 62–77.*

Switch tầng 2 nhận, lưu đệm và chuyển frame dựa vào header liên kết. Một switch tự học trong LAN cơ bản hoạt động trong suốt với các host. Nó tạo và duy trì **bảng MAC riêng**, dạng `<MAC, cổng học được, thời điểm hoặc thời hạn>`. Bản ghi động được làm mới khi lại thấy MAC nguồn, hết hạn nếu không được làm mới. Khi có VLAN, xét bản ghi theo VLAN của frame. Hai luồng qua các cổng ra khác nhau có thể được truyền đồng thời. Nếu cùng tới một cổng ra, switch phải lần lượt đẩy các frame ra cổng đó và có thể dùng bộ đệm trong lúc chờ.

Với một frame hợp lệ đến cổng `i`, switch **học nguồn trước, xét đích sau**.

1. Ghi hoặc làm mới `(MAC nguồn, cổng i)` trong bảng. Nếu MAC nguồn chuyển sang cổng mới thì cập nhật cổng học được. Học nguồn vẫn diễn ra khi quyết định sau đó là lọc frame.
2. Nếu MAC đích unicast có mục trỏ sang cổng `j ≠ i`, chuyển tiếp (**forward**) chỉ qua `j`. Nếu mục trỏ về ngay cổng `i`, **filter**, tức không phát frame đó sang cổng khác.
3. Nếu MAC unicast đích chưa biết hoặc đích là broadcast, **flood** qua các cổng tham gia chuyển tiếp cùng VLAN, trừ `i`. Flood do chưa biết MAC đích vẫn mang MAC unicast ban đầu. Máy không sở hữu MAC đó sẽ loại frame khi nhận bản sao.

*Ví dụ tự soạn với hai switch, bảng ban đầu trống.* S1 cổng `1` nối hub có M và N, cổng `2` nối X, cổng `3` nối S2 cổng `1`. S2 cổng `2` nối Y, cổng `3` nối Z. Tất cả cổng cùng VLAN. M, N, X, Y, Z là ký hiệu cho MAC các máy. Xem từng frame đến, bỏ qua ARP trừ hàng cuối.

| Lượt frame | S1 học và xử lý | S2 học và xử lý |
|---|---|---|
| `M → Y` | Học `M→1`, chưa biết Y, flood ra `2, 3`. | Nhận cổng `1`, học `M→1`, flood ra `2, 3`. Chỉ Y nhận frame unicast đúng MAC. |
| `Y → M` | Nhận cổng `3`, học `Y→3`, chuyển ra `1` đến hub. | Học `Y→2`, tra M, chuyển ra `1` sang S1. |
| `N → M` | Học `N→1`. M cũng ở cổng `1`, nên lọc. Hub đã phát frame của N đến M trong cùng đoạn. | Không thấy frame. |
| `Z → Y` | Không thấy frame. | Học `Z→3`, Y đã biết ở cổng `2`, chuyển ra `2`. |
| X gửi ARP Request | Học `X→2`, flood broadcast ra `1, 3`. | Học `X→1`, flood broadcast ra `2, 3`. |

Sau các lượt trên, S1 có `M→1, Y→3, N→1, X→2`. S2 có `M→1, Y→2, Z→3, X→1`. Bảng của S1 chưa có Z vì frame của Z không đi qua S1. Trong bài có nhiều switch, dùng cổng vào **của switch đang xét** và chỉ cập nhật bảng của switch thực sự nhận frame.

**Miền xung đột** gồm các giao diện có thể đụng độ khi cùng phát trên môi trường chia sẻ. **Miền quảng bá** là phạm vi mà frame broadcast tầng 2 có thể lan tới. Trong bài đếm mô hình cổ điển, mỗi segment sau một cổng switch/bridge được xem là một miền xung đột riêng. Trên liên kết điểm–điểm full-duplex thực tế không có đụng độ. [ETH Zürich, phần hub/bridge/switch](https://disco.ethz.ch/courses/ss06/vs/material/chapter5/chapter5_1.pdf)

| Thiết bị | Hoạt động điển hình | Ảnh hưởng đến hai loại miền |
|---|---|---|
| Hub/repeater | Tầng 1, lặp tín hiệu ra các cổng khác | Các nhánh chung môi trường va chạm và chung miền quảng bá. |
| Bridge / switch L2 | Tầng 2, lọc/chuyển frame theo MAC. Switch là bridge nhiều cổng trong mô hình này. | Mỗi cổng tách segment xung đột. Broadcast vẫn lan qua các cổng có cùng VLAN. |
| Router | Tầng 3, chọn cổng/next hop dựa vào IP đích | Các cổng nối các segment riêng. Router tách miền xung đột theo segment và chặn broadcast tầng 2 thông thường giữa các mạng. |

Trong ví dụ, có **5 miền xung đột** theo cách đếm segment: hub–S1 (gồm M và N), X–S1, S1–S2, S2–Y và S2–Z. Có **1 miền quảng bá** vì cùng VLAN và không có router chen giữa. Tách một miền dùng chung thành nhiều segment nhỏ hơn giúp các luồng qua segment khác nhau truyền đồng thời. Tách broadcast tầng 2 cần router hoặc chia VLAN. MAC table do switch tự học từ frame. Bảng forwarding của router gắn đích IP/prefix với cổng ra/next hop, được thiết lập từ tuyến kết nối trực tiếp, cấu hình hoặc giao thức định tuyến.

### 5.4.5 VLAN, trunk và thẻ IEEE 802.1Q

*Bước 28 · LMS5_4 tr. 27–32 · T5 tr. 79–84.*

**VLAN** (*Virtual LAN*) tạo nhiều LAN logic trên cùng hạ tầng switch. Mỗi VLAN là một miền quảng bá riêng. Port-based VLAN nhóm các cổng theo cấu hình, nên khi di chuyển thiết bị sang một cổng vật lý khác có thể gán cổng mới về đúng nhóm logic. Slide cũng nhắc cách xác định thành viên theo MAC. Switch giữ lưu lượng broadcast và unknown unicast trong VLAN của frame. T5 tr. 79 gộp “MAC chưa biết” vào lưu lượng cần phát rộng. **Unknown unicast** là frame địa chỉ đích unicast đang bị flood do thiếu bản ghi MAC đích, còn **broadcast** có MAC đích toàn `FF`.

- **Cổng access** thuộc một VLAN trong mô hình cơ bản. Thiết bị đầu cuối thường gửi/nhận frame không mang thẻ. Switch biết VLAN dựa vào cổng vào.
- **Cổng trunk** mang nhiều VLAN đã cho phép trên một đường nối. Thẻ `802.1Q` nhận diện VLAN của frame. Switch đầu kia đọc thẻ để chuyển trong VLAN tương ứng. Một số cấu hình có *native VLAN* được gửi không gắn thẻ theo mặc định. Nếu cần chở hai VLAN giữa hai switch, dùng chung một trunk hoặc dùng các đường nối riêng cho từng VLAN. [Juniper, access và trunk](https://www.juniper.net/documentation/us/en/software/junos/multicast-l2/topics/topic-map/bridging-and-vlans.html)
- **Định tuyến liên VLAN** dùng router hoặc switch tầng 3 cho các host ở khác VLAN giao tiếp IP. Thông thường mỗi VLAN có subnet và gateway riêng.

*Ví dụ tự soạn.* SW1 cổng `1` nối A, cổng `2` nối E (cùng VLAN 10), cổng `3` nối C (VLAN 20). SW2 cổng `1` nối B, cổng `3` nối F (cùng VLAN 10), cổng `2` nối D (VLAN 20). Trunk nối cổng `8` của hai switch và chở VLAN 10, 20. Một ARP Request từ A vào SW1 cổng `1` được flood qua cổng `2` và `8`. Trên trunk, frame mang thông tin VLAN 10. SW2 học MAC của A tại cổng `8` trong VLAN 10, rồi phát ra cổng `1` và `3` theo mô hình access. C và D ở VLAN 20 không nhận broadcast này. Nếu thay trunk bằng một dây nối hai cổng access cùng VLAN 10, chỉ VLAN 10 đi được giữa hai switch. Nếu thiếu mọi đường chở VLAN 10 qua hai switch, A và B không liên lạc lớp 2 dù cùng số VLAN.

**Thẻ 802.1Q dài `4 byte`, nằm ngay sau MAC nguồn, trước Length/Type cũ.** Sau khi switch thêm hoặc gỡ thẻ, FCS được tính lại vì nội dung được bảo vệ đã đổi.

```text
Frame thường:         MAC đích | MAC nguồn |              Length/Type | Data + pad | FCS
Frame gắn thẻ 802.1Q: MAC đích | MAC nguồn | TPID | TCI | Length/Type | Data + pad | FCS mới
```

| Thành phần | Số bit | Ý nghĩa |
|---|---:|---|
| TPID | `16` | Mã nhận diện thẻ, thường `0x8100`, đúng với `81-00` trong slide. |
| TCI — PCP | `3` | Ưu tiên lớp 2 (0–7). |
| TCI — DEI | `1` | Chỉ báo frame có thể bị loại khi tắc nghẽn. Tài liệu cũ gọi vị trí bit này là CFI. |
| TCI — VID | `12` | ID của VLAN. Dải VLAN thường là `1…4094`. Mã `0` cho thẻ chỉ ưu tiên, `4095` được dành riêng. |

Với cùng payload `1500 byte`, frame từ `1518 byte` khi chưa gắn thẻ thành `1522 byte` sau khi thêm thẻ, tính từ MAC đích tới hết FCS. LMS5_4 tr. 31–32 và T5 tr. 83–84 ghi “Ethernet frame 802.1” cho hình frame thường. Hình đang mô tả Ethernet/IEEE 802.3 và phần thêm thẻ là **IEEE 802.1Q**. [Cisco, vị trí thẻ và kích thước frame](https://www.cisco.com/c/en/us/support/docs/lan-switching/8021q/17056-741-4.html) · [Juniper, trường DEI](https://www.juniper.net/documentation/us/en/software/junos/cos-ex/cos/topics/task/cos-configuring-and-applying-ieee-802-1ad-classifiers.html) · [Juniper, VID dành riêng](https://www.juniper.net/documentation/us/en/software/junos/cli-reference/topics/ref/statement/vlan-id-edit-vlans-qfx-series.html)

## 5.5 Đọc thêm — từ kết nối LAN đến trang web

*Bước 29\* · LMS5_5 tr. 2–9 · T5 tr. 86–119.*

Bảng dưới đây mô tả các bước khi một máy mới vào LAN tải trang web bằng HTTP qua TCP theo kịch bản của slide.

| Thứ tự | Giao thức | Vì sao xảy ra |
|---:|---|---|
| 1 | DHCP trên UDP | Lấy IP, mask/prefix, địa chỉ gateway và DNS. Request/ACK trong slide là dạng rút gọn. DORA đầy đủ là Discover → Offer → Request → ACK. Lượt tìm DHCP server ban đầu có thể dùng Ethernet broadcast. |
| 2 | ARP | Tìm MAC của next hop trên LAN trước khi gửi IP. Trong kịch bản, DNS ở ngoài subnet nên cần MAC của gateway. |
| 3 | DNS | Hỏi tên máy chủ web để lấy IP. Ví dụ slide dùng DNS trên UDP. Gói IP có IP đích của máy chủ DNS, còn frame đầu tiên có MAC đích của gateway. |
| 4 | TCP | Bắt tay `SYN → SYN-ACK → ACK` với máy chủ web. Định tuyến IP đưa gói qua nhiều router và mỗi chặng có frame tương ứng. |
| 5 | HTTP | Gửi request trên kết nối TCP, nhận response và hiển thị trang. |

## Đọc thêm — Pure ALOHA và DOCSIS

- **Pure ALOHA chi tiết** (T5 tr. 28). Với các lượt phát độc lập theo mô hình Poisson, đặt `g` là số lượt phát thử trung bình trong một thời gian frame `T`, tính cả phát lại. Vì cửa sổ dễ va chạm dài `2T`, xác suất không có lượt khác là `e^(−2g)`. Thông lượng chuẩn hóa là `g e^(−2g)`, đạt cực đại ở `g = 1/2` và bằng `1/(2e) ≈ 18,4%`. Slide nêu cửa sổ và kết quả xấp xỉ. Công thức này giải thích kết quả theo mô hình Poisson. [Northwestern, phân tích thông lượng Pure ALOHA](https://www.eecs.northwestern.edu/~rberry/ECE333/Lect2001/lec14.PDF#page=3)
- **DOCSIS** (T5 tr. 37–38) là ví dụ phối hợp kỹ thuật trên mạng truy cập cáp. CMTS ở đầu mạng cáp trao đổi với các modem. Hạ lưu và thượng lưu được chia theo dải tần. Ở thượng lưu, CMTS thông báo lịch `MAP` ở hạ lưu, cấp một số khe theo thời gian và để một số khe tranh chấp cho yêu cầu lên kênh. Các yêu cầu va chạm có thể được gửi lại theo backoff.

## Bảng công thức và đơn vị

| Dạng | Công thức hoặc cách kiểm | Điều kiện cần nhìn trước khi tính |
|---|---|---|
| Parity chẵn | XOR tất cả bit dữ liệu để lấy bit parity, XOR toàn bộ chuỗi nhận để kiểm `0` | Phát hiện tổng số bit đảo lẻ. Hai chiều định vị được lỗi đơn bằng hàng và cột sai. |
| Internet checksum | Cộng bù một theo từ 16 bit rồi đảo 16 bit. Kiểm lại tổng có checksum bằng `0xFFFF`. | Cộng carry vòng về 16 bit thấp. Dùng pseudo-header đúng khi tính UDP. |
| CRC | `r = len(G)−1`, `R = (D × 2^r) mod₂ G`, chuỗi gửi là `D` ghép `R` | Chia bằng XOR, giữ đủ `r` bit phần dư. Bên nhận chia chuỗi nhận được, phát hiện lỗi nếu dư khác `0`. |
| Thời gian truyền và lan truyền | `t_trans = L/R`, `t_prop = d/v` | `L` tính theo bit, `R` bps, `d` là khoảng cách, `v` là tốc độ lan truyền. Kết quả theo giây. |
| Slotted ALOHA | `p(1−p)^(N−1)` cho một nút cụ thể. `Np(1−p)^(N−1)` cho đúng một nút bất kỳ. | `N` nút luôn có frame, phát độc lập. Với `N > 1`, `p* = 1/N` cho hiệu suất cực đại, tiến đến `1/e` khi `N` lớn. |
| CSMA/CD — chờ phát lại | `K ∈ {0,…,2^m−1}`, chờ `512K/R` giây | `m` là lần xung đột của cùng frame trong mô hình slide, `R` bps. Slot time 512 bit dùng với Ethernet 10/100 half-duplex. |
| CSMA/CD — độ dài phát hiện va chạm | `L_min ≥ 2R × t_prop` | Cận theo mô hình chung kênh bán song công. `L_min` tính theo bit, `t_prop` là trễ lan truyền một chiều xa nhất. |
| CSMA/CD — hiệu suất | `η ≈ (1 + 5t_prop/t_trans)^−1` | `t_prop` lan truyền tối đa một chiều. `t_trans` ứng với frame cỡ tối đa. |
| Ethernet và VLAN | Frame thường `18 + Data/pad` byte, từ `64` tới `1518`. Thẻ `802.1Q` thêm `4 byte`. | Tính từ MAC đích đến FCS. Nếu đề hỏi phần phát có cả Preamble/SFD, cộng thêm `8 byte`. |

## Các điểm dễ mất điểm

- TDMA cấp khe riêng, Slotted ALOHA cho các nút tranh khe chung. CSMA nghe rỗi tại máy gửi nhưng tín hiệu từ nút xa có thể chưa tới. CSMA/CA dùng ACK để xác nhận chiều gửi. Dữ liệu hoặc ACK đều có thể lỗi.
- ARP hỏi IP của giao diện next hop trên chính liên kết. Khi đi khác subnet, frame đầu gửi đến MAC gateway, còn datagram vẫn chỉ tới IP của host đích.
- Switch học MAC nguồn kể cả khi lọc đích về cùng cổng. Với flood, gạch cổng vào khỏi danh sách cổng ra. Bảng MAC ở các switch được cập nhật riêng.
- Adapter kiểm cả CRC và MAC đích. Khi làm bài cáp cổ điển, xác định cặp MDI/MDI-X trước khi chọn thẳng hay chéo.
- Cùng VLAN trên hai switch cần đường kết nối chở được VLAN đó. Ghi đúng vị trí thẻ **sau MAC nguồn** và trường **VLAN ID 12 bit**.

## Nguồn slide

| Mã | Tệp | Trang dùng |
|---|---|---|
| LMS5_1 | [5.1 — Giới thiệu tầng liên kết](<../../../Lý thuyết/LMS/5.1 - Tang Lien ket - Gioi thieu.pdf>) | 4–9 |
| LMS5_2 | [5.2 — Phát hiện và sửa lỗi](<../../../Lý thuyết/LMS/5.2 - Tang Lien ket - Phat hien va sua loi.pdf>) | 2–6 |
| LMS5_3 | [5.3 — Giao thức đa truy cập](<../../../Lý thuyết/LMS/5.3 - Tang Lien ket - Giao thuc da truy cap.pdf>) | 2–19 |
| LMS5_4 | [5.4 — Mạng LAN](<../../../Lý thuyết/LMS/5.4 - Tang Lien ket - Mang LAN.pdf>) | 2–32 |
| LMS5_5 | [5.5 — Dịch vụ web](<../../../Lý thuyết/LMS/5.5 - Tang Lien ket - Dich vu web.pdf>) | 2–9, đọc thêm |
| T5 | [Chương 5 — Tầng liên kết và mạng cục bộ](<../../../Lý thuyết/Chương 5 - Tầng liên kết và mạng cục bộ.pdf>) | 5–119 theo các mục trên |
| Sơ đồ LMS Ch5 | [Chương 5 — Sơ đồ ôn tập](<../../../Lý thuyết/LMS/Chương 5 - Sơ đồ ôn tập.png>) | Toàn sơ đồ |
