# Toàn cảnh Chương 4 và Chương 5

Sơ đồ cấp bậc để biết mỗi khái niệm nằm ở đâu. Phạm vi theo [giới hạn ôn tập được thầy cô xác nhận](../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận), số bước theo [thứ tự học](THU_TU_HOC_CUOI_KY.md). Tiến độ xem [memory.md](../../memory.md). Xem thêm [toàn cảnh Chương 1, 2 và 3](TOAN_CANH_CHUONG_1_2_3.md).

**Ký hiệu:** ★ trọng tâm ghi trong giới hạn · `*` đọc thêm, ngoài phạm vi ôn chính.

## Hai chương khác nhau ở đâu?

| | Chương 4: Tầng mạng | Chương 5: Tầng liên kết |
|---|---|---|
| Việc chính | Đưa gói từ máy nguồn đến máy đích, qua nhiều router | Đưa dữ liệu qua **một chặng** giữa hai nút kề nhau |
| Đơn vị dữ liệu | Datagram | Frame |
| Địa chỉ | IP | MAC |
| Thiết bị tiêu biểu | Router | Switch |

## Chương 4: Tầng mạng

```text
CHƯƠNG 4: TẦNG MẠNG
│
├── 4.1 Giới thiệu                                 [bước 1] ★
│   ├── Forwarding: chuyển gói từ cổng vào sang cổng ra (data plane)
│   └── Routing: tìm đường từ nguồn đến đích (control plane)
│
├── 4.2 Bên trong router
│   ├── Bảng chuyển tiếp, longest-prefix match     [bước 3] ★
│   └── Switching fabric, hàng đợi *               [bước 4]
│
├── 4.3 Giao thức IP
│   ├── Gói IPv4: header, MTU, phân mảnh           [bước 5]
│   ├── Địa chỉ IPv4                               [bước 6] ★
│   │   ├── Phần mạng và phần host
│   │   ├── Phân lớp A, B, C
│   │   ├── Subnet mask, CIDR, chia subnet
│   │   └── Địa chỉ mạng, broadcast, dải host
│   ├── DHCP: tự động cấp địa chỉ IP               [bước 7] ★
│   ├── NAT: đổi IP private ↔ IP public            [bước 8] ★
│   └── IPv6: tại sao, số bit, cấu trúc địa chỉ    [bước 9] ★
│
├── 4.4 Thuật toán định tuyến
│   ├── Link-state: biết toàn mạng
│   │   ├── Thuật toán Dijkstra                    [bước 10]
│   │   └── Giao thức OSPF                         [bước 13]
│   ├── Distance vector: chỉ hỏi láng giềng
│   │   ├── Thuật toán Bellman–Ford                [bước 11]
│   │   └── Giao thức RIP                          [bước 12]
│   └── Giữa các AS: BGP (chi tiết *)              [bước 13]
│
├── 4.5 ICMP: báo lỗi, ping, traceroute            [bước 9]
│
└── Đọc thêm *
    ├── Mạch ảo (VC)                               [bước 2]
    ├── SDN, OpenFlow                              [bước 14]
    ├── Quản lý mạng, SNMP                         [bước 15]
    └── Định tuyến broadcast, multicast            [bước 16]
```

### Hai họ thuật toán định tuyến

| | Link-state | Distance vector |
|---|---|---|
| Router biết gì | Sơ đồ và chi phí toàn mạng | Chi phí tới láng giềng và bảng khoảng cách họ gửi |
| Trao đổi với ai | Quảng bá cho mọi router | Chỉ láng giềng |
| Thuật toán | Dijkstra | Bellman–Ford |
| Giao thức | OSPF | RIP |

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| Forwarding / Routing | Chọn cổng ra tại một router / Tìm đường cho cả hành trình |
| DHCP / NAT | Cấp IP cho máy / Đổi IP và port khi đi qua router |
| Địa chỉ mạng / Broadcast | Các bit host toàn 0 / Các bit host toàn 1 |
| IPv4 / IPv6 | 32 bit / 128 bit |

## Chương 5: Tầng liên kết

```text
CHƯƠNG 5: TẦNG LIÊN KẾT
│
├── 5.1 Giới thiệu: frame, dịch vụ, NIC            [bước 17]
│
├── 5.2 Phát hiện và sửa lỗi
│   ├── Parity, checksum                           [bước 18]
│   └── CRC                                        [bước 19]
│
├── 5.3 Đa truy cập: nhiều máy chung một kênh
│   │
│   ├── ① Phân hoạch kênh: chia phần cố định       [bước 20]
│   │   ├── TDMA: chia theo thời gian
│   │   ├── FDMA: chia theo tần số
│   │   └── CDMA: chia theo mã
│   │
│   ├── ② Truy cập ngẫu nhiên: có thể xung đột
│   │   ├── ALOHA: không nghe kênh                 [bước 21]
│   │   │   ├── Pure ALOHA: gửi bất kỳ lúc nào
│   │   │   └── Slotted ALOHA: gửi ở đầu khe
│   │   │
│   │   └── CSMA: nghe kênh trước khi gửi          [bước 22] ★
│   │       ├── CSMA/CD: phát hiện xung đột → Ethernet
│   │       └── CSMA/CA: tránh xung đột → Wi-Fi
│   │
│   └── ③ Luân phiên: lần lượt từng máy            [bước 23]
│       ├── Polling: máy chủ hỏi từng máy
│       └── Token passing: ai giữ token thì gửi
│
├── 5.4 Mạng LAN
│   ├── Địa chỉ MAC, ARP                           [bước 24]
│   ├── Gửi qua router: IP và MAC từng chặng       [bước 25]
│   ├── Ethernet                                   [bước 26]
│   ├── Switch                                     [bước 27]
│   └── VLAN                                       [bước 28]
│
└── 5.5 Tổng hợp một lần truy cập web *            [bước 29]
```

### Ba nhóm giao thức đa truy cập

| Nhóm | Hình dung | Xung đột? | Điểm yếu chính |
|---|---|---|---|
| ① Phân hoạch | Mỗi người có phòng riêng | Không | Phần không dùng bị bỏ trống |
| ② Ngẫu nhiên | Họp nhóm, ai cần thì nói | Có thể | Nhiều người nói cùng lúc thì hỏng |
| ③ Luân phiên | Chuyền micro | Không | Chờ đến lượt; hỏng máy chủ hoặc mất token thì kẹt |

### Các giao thức truy cập ngẫu nhiên

| Giao thức | Quy tắc |
|---|---|
| Pure ALOHA | Có là gửi |
| Slotted ALOHA | Đợi đầu khe rồi gửi |
| CSMA | Nghe kênh, rảnh mới gửi |
| CSMA/CD | Như CSMA, đang gửi mà phát hiện xung đột thì dừng |
| CSMA/CA | Như CSMA, nhưng cố tránh xung đột từ trước |

**Mẹo nhớ:** C**D** = **D**etection (phát hiện), C**A** = **A**voidance (tránh).

### Dễ nhầm

| Cặp | Phân biệt |
|---|---|
| TDMA / Slotted ALOHA | Khe riêng cho từng máy / Khe chung, máy nào cũng có thể gửi |
| Giao thức MAC / Địa chỉ MAC | Cách chia sẻ kênh / Địa chỉ của card mạng |
| ARP / DNS | Từ IP tìm MAC / Từ tên miền tìm IP |
| Switch / Router | Xét MAC đích / Xét IP đích |

## Nguồn

- Chương 4: T4 và hai PDF chia mạng con LMS. Chương 5: LMS5_1–LMS5_5, đối chiếu T5. Trang cụ thể của từng bước ở [thứ tự học](THU_TU_HOC_CUOI_KY.md).
- Slide chỉ nêu CSMA/CA được dùng trong 802.11. Ý "tránh xung đột" là phần bổ sung, lấy từ nghĩa của tên giao thức.
- Phần hình dung và mẹo nhớ là tự soạn.
