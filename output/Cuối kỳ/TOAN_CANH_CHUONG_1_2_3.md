# Toàn cảnh Chương 1, 2 và 3

Sơ đồ cấp bậc các phần thi cuối kỳ, theo [giới hạn ôn tập được thầy cô xác nhận](../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận): **1.4–1.5, 2.1–2.4 và toàn bộ Chương 3 (3.1–3.6)**. Xem tiếp [toàn cảnh Chương 4 và 5](TOAN_CANH_CHUONG_4_5.md).

## Ba chương nối với nhau thế nào?

| | Chương 1 | Chương 2 | Chương 3 |
|---|---|---|---|
| Nội dung | Hiệu năng và mô hình phân tầng | Tầng ứng dụng | Tầng vận chuyển |
| Câu hỏi chính | Gói đi mất bao lâu? Mạng chia mấy tầng? | Ứng dụng nói chuyện bằng giao thức nào? | Dữ liệu đến đúng tiến trình và đủ bằng cách nào? |
| Đơn vị dữ liệu | Mỗi tầng một loại | Message | Segment |
| Định danh | – | Tên miền, URL | Số port |

## Chương 1: Giới thiệu (1.4–1.5)

```text
CHƯƠNG 1
│
├── 1.4 Hiệu năng mạng
│   ├── Độ trễ tại mỗi nút
│   │   ├── Xử lý: kiểm tra gói, chọn cổng ra
│   │   ├── Hàng đợi: chờ tới lượt gửi
│   │   ├── Truyền: đẩy hết các bit lên dây, L/R
│   │   └── Lan truyền: bit chạy trên dây, d/s
│   ├── Mất gói: hàng đợi đầy thì gói bị bỏ
│   └── Thông lượng: bị giới hạn bởi đoạn chậm nhất (nút thắt)
│
└── 1.5 Mô hình phân tầng
    ├── Mô hình Internet 5 tầng
    ├── Mô hình OSI 7 tầng: thêm Presentation, Session
    └── Đóng gói: mỗi tầng thêm header của mình
```

### Năm tầng Internet

| Tầng | Việc chính | Đơn vị dữ liệu | Ví dụ |
|---|---|---|---|
| Application | Phục vụ ứng dụng | Message | HTTP, SMTP, DNS |
| Transport | Tiến trình đến tiến trình | Segment | TCP, UDP |
| Network | Máy nguồn đến máy đích | Datagram | IP |
| Link | Qua một chặng kề nhau | Frame | Ethernet, Wi-Fi |
| Physical | Truyền bit trên đường truyền | Bit | Cáp, sóng |

Một số tài liệu gộp Link và Physical nên nói TCP/IP có **4 lớp**. Đọc kỹ đề đang dùng mô hình nào.

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Trễ truyền / Trễ lan truyền | `L/R`: phụ thuộc độ dài gói và tốc độ link / `d/s`: phụ thuộc khoảng cách và tốc độ tín hiệu |
| Byte / bit | 1 byte = 8 bit; tốc độ thường tính bằng bit/s |
| Trễ lan truyền / RTT | Một chiều / Cả đi lẫn về |

## Chương 2: Tầng ứng dụng (2.1–2.4)

```text
CHƯƠNG 2
│
├── 2.1 Nguyên lý ứng dụng mạng
│   ├── Kiến trúc: client-server, P2P
│   ├── Tiến trình gửi/nhận qua socket
│   ├── Định danh tiến trình: địa chỉ IP + số port
│   └── Chọn dịch vụ vận chuyển: TCP hay UDP
│
├── 2.2 Web và HTTP
│   ├── Kết nối
│   │   ├── Không bền vững: mỗi object một kết nối
│   │   └── Bền vững: dùng lại một kết nối cho nhiều object
│   ├── Thông điệp
│   │   ├── Request: GET, POST, HEAD...; Host, Connection...
│   │   └── Response: mã trạng thái 200, 301, 304, 400, 404...
│   ├── Cookie: giúp server nhớ người dùng
│   └── Web cache, conditional GET: tránh tải lại nội dung cũ
│
├── 2.3 E-mail
│   ├── Thành phần: user agent, mail server
│   ├── SMTP: gửi và chuyển thư
│   └── POP3, IMAP, HTTP (webmail): lấy thư về đọc
│
└── 2.4 DNS
    ├── Việc chính: đổi tên miền thành địa chỉ IP
    ├── Phân cấp: root → TLD → authoritative; có local DNS server
    ├── Truy vấn: lặp (iterative), đệ quy (recursive)
    ├── Cache và TTL
    └── Bản ghi: A, NS, CNAME, MX
```

### Giao thức và cổng

| Giao thức | Vận chuyển | Cổng | Dùng để |
|---|---|---:|---|
| HTTP | TCP | 80 | Web |
| HTTPS | TCP | 443 | Web có mã hóa |
| SMTP | TCP | 25 | Gửi, chuyển thư |
| POP3 | TCP | 110 | Lấy thư |
| IMAP | TCP | 143 | Lấy và quản lý thư trên server |
| DNS | UDP (chủ yếu) | 53 | Phân giải tên miền |
| FTP | TCP | 21, 20 | Điều khiển, dữ liệu |
| Telnet | TCP | 23 | Đăng nhập từ xa |

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Cookie / Cache | Nhớ người dùng / Lưu bản sao nội dung |
| SMTP / POP3, IMAP | Đẩy thư đi / Lấy thư về |
| Lặp / Đệ quy | Server chỉ sang nơi khác để hỏi tiếp / Server hỏi giúp rồi trả kết quả |
| Bản ghi A / CNAME | Tên → IP / Bí danh → tên thật |
| 200 / 304 | Trả nội dung / Nội dung chưa đổi, dùng bản trong cache |

## Chương 3: Tầng vận chuyển (thi hết)

```text
CHƯƠNG 3
│
├── 3.1 Dịch vụ: truyền thông logic giữa các TIẾN TRÌNH
│
├── 3.2 Multiplexing / Demultiplexing
│   ├── UDP: chọn socket theo IP đích, port đích
│   └── TCP: chọn socket theo bộ 4
│            (IP nguồn, port nguồn, IP đích, port đích)
│
├── 3.3 UDP: đơn giản, không kết nối, không bảo đảm
│   ├── Header 8 byte: port nguồn, port đích, length, checksum
│   └── Checksum: phát hiện lỗi, không sửa lỗi
│
├── 3.4 Truyền tin cậy (rdt)
│   ├── Từng gói một (stop-and-wait)
│   │   └── rdt 1.0 → 2.0 → 2.1 → 2.2 → 3.0
│   └── Nhiều gói cùng lúc (pipelining)
│       ├── Go-Back-N: gửi lại từ gói bị mất trở đi
│       └── Selective Repeat: chỉ gửi lại gói bị mất
│
├── 3.5 TCP: có kết nối, tin cậy, đúng thứ tự
│   ├── Seq và ACK: đếm theo byte
│   ├── Timeout: EstimatedRTT, DevRTT
│   ├── Truyền lại: do timeout, hoặc nhanh do 3 ACK trùng
│   ├── Điều khiển luồng: rwnd, không làm tràn BÊN NHẬN
│   └── Kết nối
│       ├── Mở, bắt tay 3 bước: SYN → SYN+ACK → ACK
│       └── Đóng: mỗi chiều gửi FIN và nhận ACK
│
└── 3.6 Điều khiển tắc nghẽn TCP: cwnd, không làm quá tải MẠNG
    ├── Slow Start: cwnd nhân đôi mỗi RTT
    ├── Congestion Avoidance: cwnd tăng 1 MSS mỗi RTT
    └── Fast Recovery: sau khi nhận 3 ACK trùng
```

### Mỗi phiên bản rdt giải quyết vấn đề gì?

| Phiên bản | Vấn đề | Thêm gì |
|---|---|---|
| rdt 1.0 | Kênh hoàn hảo | Không cần thêm |
| rdt 2.0 | Gói bị lỗi bit | Checksum, ACK/NAK, gửi lại |
| rdt 2.1 | Chính ACK/NAK bị hỏng | Số thứ tự 0/1 để nhận ra gói trùng |
| rdt 2.2 | Muốn bỏ NAK | ACK kèm số thứ tự |
| rdt 3.0 | Gói hoặc ACK bị **mất** | Bộ đếm thời gian (timer) |

### Go-Back-N và Selective Repeat

| | Go-Back-N | Selective Repeat |
|---|---|---|
| ACK | Tích lũy | Riêng từng gói |
| Gói đến sai thứ tự | Tùy triển khai; ví dụ trong slide là bỏ | Lưu vào bộ đệm |
| Timer | Một, cho gói cũ nhất chưa ACK | Mỗi gói một timer |
| Khi timeout | Gửi lại mọi gói chưa ACK trong cửa sổ | Chỉ gửi lại gói đó |

### TCP và UDP

| | TCP | UDP |
|---|---|---|
| Thiết lập kết nối | Có | Không |
| Tin cậy, đúng thứ tự | Có | Không |
| Điều khiển luồng, tắc nghẽn | Có | Không |
| Header | Tối thiểu 20 byte | 8 byte |

### Tắc nghẽn: chuyện gì xảy ra với cwnd? (TCP Reno)

| Sự kiện | ssthresh | cwnd | Giai đoạn tiếp theo |
|---|---|---|---|
| Bắt đầu | Giá trị ban đầu | 1 MSS | Slow Start |
| cwnd đạt ssthresh | Giữ nguyên | Tăng tuyến tính | Congestion Avoidance |
| 3 ACK trùng | cwnd/2 | cwnd/2 + 3 | Fast Recovery |
| Đang Fast Recovery, nhận ACK mới | Giữ nguyên | Bằng ssthresh | Congestion Avoidance |
| Timeout | cwnd/2 | 1 MSS | Slow Start |

**Đọc đồ thị:** dốc lên rất nhanh là Slow Start; tăng đều thành đường thẳng là Congestion Avoidance; giảm khoảng một nửa là do 3 ACK trùng; rơi về 1 là do timeout.

### Công thức cần nhớ

| Cần tính | Công thức |
|---|---|
| ACK khi nhận đủ, liên tục | `Seq + số byte dữ liệu` |
| Dữ liệu đã gửi mà chưa ACK | Không vượt quá `min(cwnd, rwnd)` |
| EstimatedRTT | `(1 − α) × EstimatedRTT + α × SampleRTT` |
| TimeoutInterval | `EstimatedRTT + 4 × DevRTT` |

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Điều khiển luồng / Tắc nghẽn | Bảo vệ bên nhận (rwnd) / Bảo vệ mạng (cwnd) |
| Tầng Transport / Tầng Network | Tiến trình đến tiến trình / Máy đến máy |
| Socket UDP / Socket TCP | IP đích, port đích / Đủ bộ 4 |
| Slow Start / Congestion Avoidance | Tăng theo cấp số nhân / Tăng tuyến tính |

## Nguồn

- T1 tr. 46–67; T2 tr. 3–77; T3 tr. 5–102; T3-TCP-2023 tr. 9–11. Đường dẫn ở [danh sách nguồn](../../memory/nguon-va-lich-su.md).
- Phần câu hỏi, mẹo đọc đồ thị và cặp dễ nhầm là tự soạn. Ghi chú mô hình TCP/IP 4 lớp và một số cổng dịch vụ (như IMAP 143) là bổ sung.
