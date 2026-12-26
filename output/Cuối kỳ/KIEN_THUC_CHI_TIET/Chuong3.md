# Chương 3: Tầng vận chuyển

- **Phạm vi cuối kỳ:** 3.1–3.6 (**thi hết**), theo [giới hạn ôn tập](../../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận). Riêng 3.4 chỉ cần biết mỗi phiên bản rdt giải quyết gì, Go-Back-N và Selective Repeat chạy ra sao; không cần thuộc FSM. Không ôn QUIC.
- **Mức độ gặp trong đề tham khảo:** 18/161 lượt ở CK01–CK04, trong đó 9 lượt về tắc nghẽn; 18/40 câu ở CK05. Đây là chương nặng nhất trong ba chương.
- **Nguồn:** [T3](<../../../Lý thuyết/[BHT CNPM] NMMMT_Chương 3_Tầng vận chuyển.pdf>) và [T3-TCP-2023](<../../../Lý thuyết/Chapter_3_2023_3.6 TCP_1st.pdf>), ghi theo trang PDF. Chỗ ghi *(bổ sung)* không có trong slide.

Sơ đồ tổng quát: [toàn cảnh Chương 1–3](../TOAN_CANH_CHUONG_1_2_3.md). Chương khác: [Chương 1](Chuong1.md) · [Chương 2](Chuong2.md).

---

## 3.1 Dịch vụ tầng vận chuyển

(T3 tr. 5–8)

- Cung cấp **truyền thông logic giữa các tiến trình** trên các host khác nhau.
- Chỉ chạy ở **thiết bị đầu cuối**, không chạy ở router.

| Bên gửi | Bên nhận |
|---|---|
| Nhận message từ ứng dụng | Nhận segment từ tầng mạng |
| Chia thành segment, điền header | Kiểm tra header |
| Chuyển xuống tầng mạng | Lấy dữ liệu ra, giao lên ứng dụng qua socket |

| Tầng | Nối ai với ai | So sánh với gửi thư |
|---|---|---|
| Vận chuyển | Tiến trình ↔ tiến trình | Giao đúng **người** trong nhà |
| Mạng | Host ↔ host | Giao đúng **ngôi nhà** |

### TCP và UDP

| | TCP | UDP |
|---|---|---|
| Thiết lập kết nối | Có | Không |
| Tin cậy | Có | Không |
| Đúng thứ tự | Có | Không bảo đảm |
| Điều khiển luồng | Có | Không |
| Điều khiển tắc nghẽn | Có | Không |
| Lưu trạng thái kết nối | Có | Không |
| Header | Tối thiểu 20 byte | 8 byte |
| Bảo đảm độ trễ, băng thông | **Không** | **Không** |
| Ứng dụng tiêu biểu | Web, e-mail, truyền tệp | DNS, SNMP, streaming, HTTP/3 |

---

## 3.2 Multiplexing và demultiplexing

### 3.2.1 Hai chiều công việc (T3 tr. 17–18)

| | Ở đâu | Làm gì |
|---|---|---|
| **Multiplexing** (gộp) | Bên **gửi** | Gom dữ liệu từ nhiều socket, thêm header vận chuyển |
| **Demultiplexing** (tách) | Bên **nhận** | Đọc header để đưa segment tới **đúng socket** |

Port nguồn, port đích nằm trong **header TCP/UDP**. IP nguồn, IP đích nằm trong **header IP**. Mỗi port dài 16 bit, từ 0 đến 65535.

### 3.2.2 UDP và TCP chọn socket khác nhau (T3 tr. 19–22)

| | UDP | TCP |
|---|---|---|
| Dựa vào | IP đích, port đích | **Bộ 4:** IP nguồn, port nguồn, IP đích, port đích |
| Nhiều client gửi tới cùng IP, port đích | Vào **cùng một** socket | Mỗi kết nối **một socket riêng** |

T3 tr. 22 viết gọn là UDP “chỉ dùng port đích”, vì gói đã tới đúng IP của host.

### 3.2.3 Ví dụ TCP (T3 tr. 21)

Server B mở cổng 80, có ba kết nối tới:

| Segment | IP nguồn | Port nguồn | IP đích | Port đích |
|---|---|---:|---|---:|
| 1 | A | 9157 | B | 80 |
| 2 | C | 5775 | B | 80 |
| 3 | C | 9157 | B | 80 |

Cả ba cùng tới B:80 nhưng bộ 4 khác nhau → vào **ba socket khác nhau**. Segment 1 và 3 trùng port nguồn vẫn không lẫn, vì IP nguồn khác.

Nếu ba gói này là UDP thì cả ba vào **một socket**.

### 3.2.4 Khi trả lời, đảo port nguồn và đích (T3 tr. 19)

| Chiều | Port nguồn | Port đích |
|---|---:|---:|
| Client → Server | 9157 | 6428 |
| Server → Client | 6428 | 9157 |

---

## 3.3 UDP

### 3.3.1 Đặc điểm (T3 tr. 24–28, 34)

- Dịch vụ **best effort**: gửi đi và hy vọng, có thể mất hoặc sai thứ tự.
- Không bắt tay, không lưu trạng thái, mỗi segment xử lý độc lập.

**Vì sao vẫn dùng UDP?**

1. Không tốn thời gian thiết lập kết nối.
2. Đơn giản, không lưu trạng thái.
3. Header nhỏ, 8 byte.
4. Không bị điều khiển tắc nghẽn ghìm tốc độ.

Cần tin cậy thì ứng dụng tự làm thêm, ví dụ HTTP/3.

### 3.3.2 Header UDP (T3 tr. 29)

```text
 0               16              32 bit
 ┌───────────────┬───────────────┐
 │  Port nguồn   │   Port đích   │
 ├───────────────┼───────────────┤
 │    Length     │   Checksum    │
 ├───────────────┴───────────────┤
 │        Dữ liệu (payload)      │
 └───────────────────────────────┘
```

Bốn trường × 16 bit = 64 bit = **8 byte**.

```text
Length  = 8 + số byte dữ liệu      (nhỏ nhất là 8)
Payload = Length − 8
```

Ví dụ: Length = 50 → dữ liệu 42 byte.

### 3.3.3 Tính checksum (T3 tr. 30–32)

**Bên gửi:**

1. Chia nội dung thành các từ 16 bit.
2. Cộng các từ lại.
3. Nếu tràn sang bit thứ 17, lấy bit tràn cộng vào cuối (**wraparound**).
4. **Đảo bit** kết quả → checksum.

**Ví dụ trong slide:**

```text
    1110 0110 0110 0110
  + 1101 0101 0101 0101
  ─────────────────────
  1 1011 1011 1011 1011    ← tràn 1 bit
  +                   1    ← cộng bit tràn vào cuối
  ─────────────────────
    1011 1011 1011 1100    ← tổng
    0100 0100 0100 0011    ← đảo bit = CHECKSUM
```

Kiểm bằng hệ 16: E666 + D555 = 1BBBB → BBBC → đảo thành **4443**.

**Bên nhận:** cộng tất cả các từ **kể cả checksum**.

| Kết quả | Kết luận |
|---|---|
| Toàn bit 1 (FFFF) | Không phát hiện lỗi |
| Có bit 0 | Có lỗi |

Ví dụ trên: BBBC + 4443 = FFFF.

### 3.3.4 Điểm yếu của checksum (T3 tr. 33)

Lỗi ở hai từ bù trừ nhau thì tổng không đổi, checksum **không phát hiện được**. Ví dụ hai bit cuối của số thứ nhất đổi `10 → 01` và của số thứ hai đổi `01 → 10`.

Checksum chỉ **phát hiện** lỗi, không **sửa** lỗi.

---

## 3.4 Truyền dữ liệu tin cậy

### 3.4.1 Các phiên bản rdt (T3 tr. 42–61)

Mỗi phiên bản sửa đúng một vấn đề của phiên bản trước:

| Phiên bản | Vấn đề | Cách giải quyết |
|---|---|---|
| **1.0** | Kênh hoàn toàn tin cậy | Không cần gì thêm |
| **2.0** | Gói bị **lỗi bit** | Checksum + **ACK/NAK** + gửi lại |
| **2.1** | Chính **ACK/NAK bị hỏng** → gửi lại → bên nhận có thể nhận trùng | **Đánh số gói 0/1** để nhận ra gói trùng |
| **2.2** | Muốn **bỏ NAK** | Chỉ dùng ACK có số; ACK lặp lại của gói cũ thay cho NAK |
| **3.0** | Gói hoặc ACK bị **mất** | **Timer**: hết giờ thì gửi lại |

Từ 2.0 đến 3.0 đều là **stop-and-wait**: gửi một gói, chờ ACK rồi mới gửi gói tiếp.

**Bốn tình huống của rdt 3.0 (T3 tr. 59–60):**

| Tình huống | Bên gửi | Bên nhận |
|---|---|---|
| Không mất gì | Nhận ACK, gửi gói kế | Nhận bình thường |
| Mất gói | Timeout, gửi lại | Nhận bản gửi lại |
| Mất ACK | Timeout, gửi lại | Thấy trùng số: **bỏ dữ liệu trùng, vẫn gửi lại ACK** |
| ACK tới trễ, timer quá ngắn | Gửi lại thừa | Thấy trùng, bỏ, gửi lại ACK |

Timeout **không chứng tỏ** gói bị mất, chỉ cho biết chưa nhận được ACK đúng hạn.

### 3.4.2 Hiệu suất stop-and-wait (T3 tr. 62–64)

```text
U = (L/R) / (RTT + L/R)
```

`U` là tỷ lệ thời gian bên gửi thực sự bận gửi dữ liệu.

**Ví dụ trong slide:** link 1 Gbps, gói 8000 bit, trễ lan truyền một chiều 15 ms.

1. L/R = 8000 / 10⁹ = 8 µs = 0,008 ms.
2. RTT = 2 × 15 = 30 ms.
3. U = 0,008 / 30,008 ≈ **0,00027**, tức 0,027%.

Bên gửi gần như chỉ ngồi chờ.

### 3.4.3 Pipelining (T3 tr. 65–66)

Gửi nhiều gói liên tiếp mà chưa cần chờ ACK. Với cửa sổ N gói:

```text
U = N × (L/R) / (RTT + L/R)     (không vượt quá 1)
```

Gửi 3 gói cùng lúc thì hiệu suất tăng 3 lần, khoảng 0,0008. Cái giá: cần nhiều số thứ tự hơn và cần bộ đệm.

### 3.4.4 Go-Back-N và Selective Repeat (T3 tr. 67–73)

| | Go-Back-N (GBN) | Selective Repeat (SR) |
|---|---|---|
| Ý nghĩa ACK(n) | **Tích lũy:** đã nhận đủ tới gói n | **Riêng:** đã nhận gói n |
| Gói tới sai thứ tự | Bỏ (ví dụ trong slide); tùy cách triển khai có thể lưu | **Lưu bộ đệm** |
| Timer | Một, cho gói cũ nhất chưa ACK | Mỗi gói một timer |
| Khi timeout gói n | Gửi lại **n và mọi gói sau** đã gửi trong cửa sổ | Chỉ gửi lại **gói n** |
| Ưu | Bên nhận đơn giản | Ít gửi lại thừa |
| Nhược | Gửi lại nhiều | Cần bộ đệm, quản lý phức tạp hơn |

### 3.4.5 Cùng một tình huống, hai cách xử lý (T3 tr. 69, 73)

Cửa sổ N = 4, **gói 2 bị mất**:

| Diễn biến | Go-Back-N | Selective Repeat |
|---|---|---|
| Gửi 0, 1, 2, 3 | Gói 2 mất | Gói 2 mất |
| Bên nhận có 0, 1 | ACK0, ACK1 | ACK0, ACK1 |
| Bên gửi nhận ACK0, ACK1 | Cửa sổ trượt, gửi 4, 5 | Cửa sổ trượt, gửi 4, 5 |
| Bên nhận có 3, 4, 5 | **Bỏ**, mỗi lần gửi lại **ACK1** | **Lưu**, gửi ACK3, ACK4, ACK5 |
| Timeout gói 2 | Gửi lại **2, 3, 4, 5** | Gửi lại **chỉ gói 2** |
| Bên nhận có gói 2 | Giao 2, rồi 3, 4, 5 khi chúng tới | Giao luôn 2, 3, 4, 5; gửi ACK2 |

![Selective Repeat](../../../tmp/study_audit/ch3_figures/T3_p073.png)

**Khi ACK2 tới bên gửi SR:** gói 3, 4, 5 đã được ACK từ trước, nên cửa sổ trượt thẳng tới 6, 7, 8, 9. Trước lúc đó cửa sổ đứng yên ở 2–5 vì gói 2 còn thiếu ACK.

**Mất ACK trong GBN:** ACK1 mất nhưng ACK2 tới thì vẫn ổn, vì ACK2 xác nhận luôn gói 0, 1, 2.

**Giới hạn cửa sổ *(bổ sung)*:** dùng `k` bit đánh số thì GBN cần `N ≤ 2^k − 1`, SR cần `N ≤ 2^(k−1)`. Ví dụ k = 3: GBN tối đa 7, SR tối đa 4.

---

## 3.5 TCP

### 3.5.1 Tổng quan (T3 tr. 75)

| Đặc điểm | Nghĩa là |
|---|---|
| Point-to-point | Một bên gửi, một bên nhận |
| Tin cậy, đúng thứ tự **theo byte** | Dữ liệu là dòng byte, không giữ ranh giới message |
| Full duplex | Hai chiều cùng lúc trong một kết nối |
| ACK tích lũy | ACK = n: đã nhận đủ tới byte n − 1 |
| Pipelining | Gửi nhiều segment, giới hạn bởi cửa sổ |
| Hướng kết nối | Bắt tay trước khi truyền |

**MSS** là số byte **dữ liệu** tối đa trong một segment, **không tính header**. MSS = 1000, header 20 → segment tối đa 1020 byte.

### 3.5.2 Header TCP (T3 tr. 76)

| Trường | Dùng để |
|---|---|
| Port nguồn, port đích | Demultiplexing |
| **Sequence number** (32 bit) | Số thứ tự **byte đầu tiên** của dữ liệu trong segment |
| **Acknowledgement number** (32 bit) | Byte **tiếp theo đang chờ** nhận |
| Header length | Độ dài header; tối thiểu 20 byte |
| **Receive window** | Số byte bên nhận còn nhận được → điều khiển luồng |
| Checksum | Phát hiện lỗi |
| Cờ **SYN**, **FIN**, RST | Mở, đóng, hủy kết nối |
| Cờ **ACK** | Trường ACK number có hiệu lực |
| Cờ C, E | Báo tắc nghẽn |

### 3.5.3 Sequence number và ACK number (T3 tr. 78–79)

```text
Segment có Seq = s, dữ liệu L byte:
  - mang các byte s ... s + L − 1
  - segment mới kế tiếp:  Seq = s + L
  - bên nhận, nếu đã đủ mọi byte trước đó:  ACK = s + L
```

**Ví dụ 1: gửi 9000 byte, MSS 2000, bắt đầu từ byte 0**

| Segment | Seq | Độ dài | Mang byte | ACK trả về |
|---:|---:|---:|---|---:|
| 1 | 0 | 2000 | 0–1999 | 2000 |
| 2 | 2000 | 2000 | 2000–3999 | 4000 |
| 3 | 4000 | 2000 | 4000–5999 | 6000 |
| 4 | 6000 | 2000 | 6000–7999 | 8000 |
| 5 | 8000 | **1000** | 8000–8999 | 9000 |

**Ví dụ 2: dữ liệu đi hai chiều**

| Gói | Seq | ACK | Dữ liệu | Giải thích |
|---|---:|---:|---:|---|
| A → B | 42 | 79 | 30 byte | A gửi byte 42–71, chờ byte 79 từ B |
| B → A | 79 | 72 | 50 byte | B nhận đủ tới 71, chờ 72; gửi byte 79–128 |
| A → B | 72 | 129 | – | A nhận đủ tới 128, chờ 129 |

Mẹo: khi trả lời, **Seq mới = ACK vừa nhận**, **ACK mới = Seq vừa nhận + số byte vừa nhận** (khi dữ liệu tới liên tục).

**Khi có lỗ hổng:** B đã có đủ tới byte 99, sau đó nhận segment Seq = 120. B vẫn gửi **ACK = 100** vì byte 100 còn thiếu. Khi phần 100–119 tới, ACK nhảy thẳng qua phần đã lưu.

### 3.5.4 Bên nhận gửi ACK khi nào? (T3 tr. 81)

| Sự kiện | Hành động |
|---|---|
| Nhận đúng segment đang chờ, trước đó không nợ ACK | Chờ tối đa 500 ms xem có segment kế không, rồi mới ACK (**delayed ACK**) |
| Nhận đúng segment đang chờ, còn nợ một ACK | Gửi ngay **một ACK tích lũy** cho cả hai |
| Nhận segment **sai thứ tự** (số lớn hơn) | Gửi ngay **ACK trùng**, nhắc byte còn thiếu |
| Nhận segment lấp chỗ trống | Gửi ACK ngay |

### 3.5.5 Khi nào TCP gửi lại? (T3 tr. 80, 82–84)

| Cách | Điều kiện |
|---|---|
| **Timeout** | Hết giờ mà segment cũ nhất chưa được ACK |
| **Truyền lại nhanh** (fast retransmit) | Nhận **3 ACK trùng**, không cần chờ timeout |

TCP không có NAK. Segment lỗi bị bên nhận bỏ, bên gửi biết qua ACK trùng hoặc timeout.

**Ba tình huống trong slide:**

| Tình huống | Diễn biến |
|---|---|
| **Mất ACK** | A gửi Seq = 92, 8 byte. ACK = 100 bị mất. A timeout, gửi lại Seq = 92. B trả lại ACK = 100 |
| **Timeout sớm** | A gửi Seq = 92 (8 byte) và Seq = 100 (20 byte). ACK tới trễ, A gửi lại Seq = 92. B đã có đủ tới 119 nên trả **ACK = 120** |
| **ACK tích lũy** | ACK = 100 mất nhưng ACK = 120 tới kịp → **không cần gửi lại gì** |

**Truyền lại nhanh:**

```text
A gửi: Seq 92 (8 byte), Seq 100 (20 byte) ✗ MẤT, rồi thêm 3 segment nữa
B gửi: ACK 100   ← ACK gốc
       ACK 100   ← trùng lần 1
       ACK 100   ← trùng lần 2
       ACK 100   ← trùng lần 3  → A gửi lại Seq 100 ngay
```

“3 ACK trùng” nghĩa là **1 ACK gốc + 3 ACK lặp lại**, tổng cộng 4 ACK giống nhau.

### 3.5.6 Ước lượng RTT và timeout (T3-TCP-2023 tr. 9–11)

- Timeout **quá ngắn** → gửi lại thừa. **Quá dài** → phản ứng chậm khi mất gói.
- `SampleRTT`: đo từ lúc gửi segment tới lúc nhận ACK, **không đo segment gửi lại**.

```text
EstimatedRTT = (1 − α) × EstimatedRTT + α × SampleRTT          α = 0,125
DevRTT       = (1 − β) × DevRTT + β × |SampleRTT − EstimatedRTT|   β = 0,25
TimeoutInterval = EstimatedRTT + 4 × DevRTT
```

| Đại lượng | Ý nghĩa |
|---|---|
| EstimatedRTT | RTT ước lượng, làm mượt các lần đo |
| DevRTT | RTT dao động nhiều hay ít |
| 4 × DevRTT | Biên độ an toàn |

**Ví dụ (tự soạn):** EstimatedRTT cũ = 100 ms, DevRTT cũ = 10 ms, SampleRTT mới = 120 ms.

1. DevRTT = 0,75 × 10 + 0,25 × |120 − 100| = 7,5 + 5 = **12,5 ms**.
2. EstimatedRTT = 0,875 × 100 + 0,125 × 120 = **102,5 ms**.
3. TimeoutInterval = 102,5 + 4 × 12,5 = **152,5 ms**.

Slide không nói rõ tính DevRTT bằng EstimatedRTT cũ hay mới. Ví dụ trên dùng giá trị **cũ** theo RFC 6298 *(bổ sung)*. Đề quy định khác thì theo đề. Phân tích thêm ở [bài EstimatedRTT](<../../Giữa Kỳ/ESTIMATED_RTT.md>).

### 3.5.7 Điều khiển luồng (T3 tr. 85–89)

**Vấn đề:** dữ liệu tới nhanh hơn tốc độ ứng dụng đọc → tràn bộ đệm **bên nhận**.

**Cách làm:** bên nhận báo chỗ trống `rwnd` trong header TCP, bên gửi không gửi quá mức đó.

```text
rwnd = RcvBuffer − dữ liệu đang nằm trong bộ đệm
Còn gửi thêm được = rwnd − số byte đã gửi mà chưa ACK
```

**Ví dụ (tự soạn):** rwnd = 5000, A đã gửi 1200 byte chưa được ACK → A gửi thêm tối đa **3800 byte**.

- ACK rồi chưa chắc ứng dụng đã đọc; dữ liệu có thể vẫn chiếm bộ đệm.
- Ứng dụng đọc bớt thì `rwnd` tăng, dù ACK number không đổi.
- T3 tr. 88–89 in nhầm “bên **gửi** thông báo bộ đệm trống”; đúng là **bên nhận** thông báo.

### 3.5.8 Mở kết nối: bắt tay 3 bước (T3 tr. 90–91)

```text
Client                                         Server
  │ ── SYN=1, Seq=x ───────────────────────────> │   1. Xin kết nối
  │ <── SYN=1, ACK=1, Seq=y, ACKnum=x+1 ──────── │   2. Đồng ý
  │ ── ACK=1, Seq=x+1, ACKnum=y+1 ─────────────> │   3. Xác nhận (có thể kèm dữ liệu)
```

- Mỗi bên tự chọn số thứ tự ban đầu: `x` và `y`.
- **SYN tốn 1 số thứ tự**, dù không mang dữ liệu. Vì vậy mới có `x + 1`, `y + 1`.
- Gói đầu tiên của client: **SYN = 1, ACK = 0**. Gói có cả SYN và ACK là của server.
- Ví dụ: SYN+ACK mang ACKnum = 100 nghĩa là client đã dùng Seq = 99, server đang chờ byte 100.

| Trạng thái | Client | Server |
|---|---|---|
| Ban đầu | CLOSED *(bổ sung)* | LISTEN |
| Sau khi gửi SYN / SYN+ACK | SYN_SENT | SYN_RCVD |
| Sau bước 3 | ESTAB | ESTAB |

T3 tr. 91 ghi LISTEN ở cả phía client; LISTEN là trạng thái của **server** đang chờ kết nối.

### 3.5.9 Đóng kết nối (T3 tr. 93–94)

![Đóng kết nối TCP](../../../tmp/study_audit/ch3_figures/T3_p094.png)

| Bước | Gói | Bên gửi gói chuyển sang |
|---:|---|---|
| 1 | Client → Server: FIN = 1, Seq = x | Client: FIN_WAIT_1 |
| 2 | Server → Client: ACKnum = x + 1 | Server: CLOSE_WAIT. Client nhận xong vào FIN_WAIT_2 |
| 3 | Server → Client: FIN = 1, Seq = y | Server: LAST_ACK |
| 4 | Client → Server: ACKnum = y + 1 | Client: TIME_WAIT, chờ **2 × MSL** rồi CLOSED |

- FIN chỉ đóng **một chiều**: bên đã gửi FIN không gửi dữ liệu nữa nhưng **vẫn nhận được**.
- FIN cũng tốn 1 số thứ tự.
- Server có thể gộp ACK với FIN, nên đôi khi chỉ còn 3 gói.
- MSL là thời gian sống tối đa của một segment.

---

## 3.6 Điều khiển tắc nghẽn TCP

### 3.6.1 Tắc nghẽn là gì?

Quá nhiều dữ liệu đổ vào mạng, router không kịp xử lý → hàng đợi dài, trễ lớn, mất gói.

| | Điều khiển luồng | Điều khiển tắc nghẽn |
|---|---|---|
| Bảo vệ | **Bên nhận** | **Mạng** |
| Biến dùng | `rwnd` | `cwnd` |
| Ai quyết định | Bên nhận báo cho bên gửi | Bên gửi tự suy ra từ việc mất gói |

Bên gửi phải tuân theo cả hai:

```text
Dữ liệu đã gửi mà chưa ACK ≤ min(cwnd, rwnd)
```

Tốc độ gửi xấp xỉ `cwnd / RTT` khi `cwnd` là giới hạn *(bổ sung)*.

### 3.6.2 Ý tưởng AIMD (T3 tr. 96)

- **Tăng cộng:** chưa mất gói thì tăng dần, 1 MSS mỗi RTT.
- **Giảm nhân:** mất gói thì giảm một nửa.

Đồ thị có dạng răng cưa. TCP cứ “thăm dò” xem mạng chịu được bao nhiêu.

### 3.6.3 Hai biến cần theo dõi (T3 tr. 97)

| Biến | Ý nghĩa |
|---|---|
| `cwnd` | Cửa sổ tắc nghẽn: được gửi bao nhiêu mà chưa cần ACK |
| `ssthresh` | Ngưỡng chuyển từ tăng nhanh (Slow Start) sang tăng chậm (Congestion Avoidance) |

### 3.6.4 Ba giai đoạn (T3 tr. 98–102)

| Giai đoạn | cwnd thay đổi mỗi RTT | Mỗi ACK mới | Trên đồ thị |
|---|---|---|---|
| **Slow Start** | **Nhân đôi:** 1, 2, 4, 8... | + 1 MSS | Cong, dốc lên rất nhanh |
| **Congestion Avoidance** | **+ 1 MSS** | + MSS × (MSS/cwnd) | Đường thẳng tăng đều |
| **Fast Recovery** | – | ACK **trùng**: + 1 MSS. ACK **mới**: cwnd = ssthresh rồi thoát | Đoạn ngắn sau khi giảm |

“Slow” Start chỉ chậm ở **điểm xuất phát** (1 MSS), còn tốc độ tăng là cấp số nhân.

### 3.6.5 Khi có dấu hiệu mất gói (T3 tr. 100–102)

| Sự kiện | ssthresh mới | cwnd mới | Sang giai đoạn |
|---|---|---|---|
| **3 ACK trùng** | cwnd/2 | ssthresh + 3 | Fast Recovery |
| **Timeout** | cwnd/2 | **1 MSS** | Slow Start |
| `cwnd ≥ ssthresh` khi đang Slow Start | Giữ nguyên | Tiếp tục tăng | Congestion Avoidance |
| ACK mới khi đang Fast Recovery | Giữ nguyên | ssthresh | Congestion Avoidance |

`cwnd/2` luôn lấy cwnd **ngay trước lúc mất gói**.

**Vì sao timeout bị phạt nặng hơn?** 3 ACK trùng chứng tỏ các gói sau vẫn tới nơi, mạng còn chạy được. Timeout nghĩa là không có tin gì về, tắc nghẽn nghiêm trọng hơn.

![Sơ đồ chuyển trạng thái](../../../tmp/study_audit/ch3_figures/T3_p102.png)

### 3.6.6 Ví dụ đi từng bước (tự soạn)

Ban đầu cwnd = 1 MSS, ssthresh = 8 MSS. Có 3 ACK trùng ở cuối RTT 8 và timeout ở cuối RTT 12.

| RTT | cwnd | ssthresh | Giai đoạn | Giải thích |
|---:|---:|---:|---|---|
| 1 | 1 | 8 | Slow Start | Bắt đầu |
| 2 | 2 | 8 | Slow Start | × 2 |
| 3 | 4 | 8 | Slow Start | × 2 |
| 4 | 8 | 8 | Đạt ngưỡng | Chuyển sang Congestion Avoidance |
| 5 | 9 | 8 | Congestion Avoidance | + 1 |
| 6 | 10 | 8 | Congestion Avoidance | + 1 |
| 7 | 11 | 8 | Congestion Avoidance | + 1 |
| 8 | 12 | 8 | Congestion Avoidance | **3 ACK trùng** |
| 9 | 9 | **6** | Fast Recovery | ssthresh = 12/2 = 6; cwnd = 6 + 3 |
| 10 | 6 | 6 | Congestion Avoidance | ACK mới: cwnd = ssthresh |
| 11 | 7 | 6 | Congestion Avoidance | + 1 |
| 12 | 8 | 6 | Congestion Avoidance | **Timeout** |
| 13 | 1 | **4** | Slow Start | ssthresh = 8/2 = 4; cwnd = 1 |
| 14 | 2 | 4 | Slow Start | × 2 |
| 15 | 4 | 4 | Đạt ngưỡng | Chuyển sang Congestion Avoidance |
| 16 | 5 | 4 | Congestion Avoidance | + 1 |

```text
cwnd (MSS)
 12 │                       ●
 11 │                    ●
 10 │                 ●
  9 │              ●           ●
  8 │           ●                       ●
  7 │                                ●
  6 │                             ●
  5 │                                               ●
  4 │        ●                                   ●
  3 │
  2 │     ●                                   ●
  1 │  ●                                   ●
    └─────────────────────────────────────────────────
       1  2  3  4  5  6  7  8  9 10 11 12 13 14 15 16   RTT
```

### 3.6.7 Cách đọc đồ thị cwnd trong đề

| Thấy trên đồ thị | Kết luận |
|---|---|
| Tăng gấp đôi mỗi RTT | Slow Start |
| Tăng đều 1 mỗi RTT | Congestion Avoidance |
| Giảm còn khoảng **một nửa** | 3 ACK trùng |
| Rơi thẳng về **1** | Timeout |
| Chỗ đổi từ cong sang thẳng | Giá trị ssthresh đang dùng |

**Các dạng câu hỏi hay gặp:**

1. **ssthresh tại thời điểm t là bao nhiêu?** Tìm lần mất gói **gần nhất trước** t, lấy cwnd ngay trước khi giảm chia 2.
2. **Segment thứ n gửi ở RTT nào?** Cộng dồn cwnd từng RTT cho tới khi đủ n.
3. **Mất gói do nguyên nhân nào?** Nhìn cwnd rơi về 1 hay về khoảng một nửa.

**Ví dụ dạng 2,** dùng bảng trên, hỏi segment thứ 25:

| RTT | 1 | 2 | 3 | 4 | 5 | 6 |
|---|---:|---:|---:|---:|---:|---:|
| cwnd | 1 | 2 | 4 | 8 | 9 | 10 |
| Tổng đã gửi | 1 | 3 | 7 | 15 | 24 | 34 |

Hết RTT 5 mới gửi 24 segment → segment 25 nằm ở **RTT 6**.

**Lưu ý khi so đồ thị với lý thuyết:**

- Nhiều đồ thị vẽ cwnd sau 3 ACK trùng bằng đúng `ssthresh`, bỏ qua phần `+ 3` của Fast Recovery. Đọc số trên hình của đề.
- Slow Start mà nhân đôi sẽ vượt ssthresh thì đồ thị thường dừng ở ssthresh rồi tăng tuyến tính. Ví dụ ssthresh = 6: 1, 2, 4, 6, 7, 8.
- Tất cả ở trên là **TCP Reno**. **TCP Tahoe** đưa cwnd về 1 trong **cả hai** trường hợp *(bổ sung)*.

---

## Tổng hợp công thức

| Cần tính | Công thức |
|---|---|
| UDP Length | `8 + payload` |
| Hiệu suất stop-and-wait | `(L/R) / (RTT + L/R)` |
| Hiệu suất pipelining N gói | `N(L/R) / (RTT + L/R)`, tối đa 1 |
| Seq kế tiếp, ACK khi nhận đủ | `Seq + số byte dữ liệu` |
| ACK cho SYN hoặc FIN không kèm dữ liệu | `Seq + 1` |
| EstimatedRTT | `(1 − α) × cũ + α × SampleRTT` |
| DevRTT | `(1 − β) × cũ + β × \|SampleRTT − EstimatedRTT\|` |
| TimeoutInterval | `EstimatedRTT + 4 × DevRTT` |
| Còn gửi thêm được | `min(cwnd, rwnd) − số byte chưa ACK` |

## Dễ nhầm

| Chỗ nhầm | Nhớ đúng |
|---|---|
| ACK trong rdt/GBN và ACK trong TCP | ACK(n) của GBN: **đã nhận** tới gói n / ACK = n của TCP: **đang chờ** byte n |
| Seq đếm gói | TCP đếm theo **byte** |
| Cờ ACK và ACK number | Cờ chỉ 0 hoặc 1 / ACK number là số byte đang chờ |
| MSS gồm cả header | MSS chỉ tính dữ liệu |
| UDP Length chỉ tính dữ liệu | Gồm cả 8 byte header |
| Checksum sửa được lỗi | Chỉ phát hiện |
| Checksum khớp là chắc chắn đúng | Chỉ là không phát hiện lỗi |
| rwnd và cwnd | Bảo vệ bên nhận / bảo vệ mạng |
| 3 ACK trùng và timeout | Giảm một nửa / về 1 MSS |
| Slow Start tăng chậm | Tăng theo cấp số nhân |
| FIN đóng cả hai chiều | Chỉ đóng chiều gửi của bên gửi FIN |

## Nguồn và lưu ý lỗi slide

- T3 tr. 5–34 (dịch vụ, mux/demux, UDP), tr. 36–73 (truyền tin cậy), tr. 75–94 (TCP), tr. 96–102 (tắc nghẽn). T3-TCP-2023 tr. 9–11 (RTT, timeout).
- Lỗi in cần nhớ: T3 tr. 19 ghi `SOCK_STREAM` cho hai client trong ví dụ UDP, đúng phải là `SOCK_DGRAM`; tr. 78 ghi 9000 byte tới byte `#9999`, đúng là `#8999`, và segment cuối chỉ 1000 byte; tr. 88–89 và tr. 91 đã nêu ở mục 3.5.7, 3.5.8.
- Tự soạn: các ví dụ có ghi chú, mẹo đọc đồ thị, bảng dễ nhầm. Bổ sung ngoài slide: giới hạn cửa sổ GBN/SR, quy ước RFC 6298, TCP Tahoe, tốc độ ≈ cwnd/RTT.
