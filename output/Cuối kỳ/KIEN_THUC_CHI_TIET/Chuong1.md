# Chương 1: Hiệu năng mạng và mô hình phân tầng

- **Phạm vi cuối kỳ:** 1.4 và 1.5, theo [giới hạn ôn tập](../../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận). Mục 1.1–1.3 chỉ nhắc phần nền cần để hiểu bài.
- **Mức độ gặp trong đề tham khảo:** 7/161 lượt ở CK01–CK04 và 1/40 câu ở CK05. Hay hỏi tính độ trễ, thứ tự tầng, thiết bị thuộc tầng nào.
- **Nguồn:** [T1](<../../../Lý thuyết/[BHT CNPM] NMMMT_Chương1_Giới thiệu.pdf>), ghi là `T1 tr. x` theo trang PDF. Chỗ ghi *(bổ sung)* không có trong slide.

Sơ đồ tổng quát: [toàn cảnh Chương 1–3](../TOAN_CANH_CHUONG_1_2_3.md). Chương tiếp: [Chương 2](Chuong2.md) · [Chương 3](Chuong3.md).

## 0. Phần nền cần nhớ

| Khái niệm | Hiểu ngắn gọn |
|---|---|
| Host | Thiết bị đầu cuối chạy ứng dụng (máy tính, điện thoại, server) |
| Router | Thiết bị chuyển tiếp gói giữa các liên kết |
| Chuyển mạch gói | Dữ liệu chia thành gói, các luồng dùng chung liên kết, có thể phải xếp hàng |
| Store-and-forward | Router phải **nhận đủ cả gói** rồi mới bắt đầu gửi gói đó sang liên kết kế tiếp (T1 tr. 29) |

**Đổi đơn vị trước khi tính:**

| Đơn vị | Đổi ra |
|---|---|
| 1 byte (B) | 8 bit (b) |
| 1 Kbps, 1 Mbps, 1 Gbps | 10³, 10⁶, 10⁹ bit/s |
| 1 km | 1000 m |
| 1 s | 1000 ms = 10⁶ µs |

`MB` là megabyte, `Mb` là megabit, chênh nhau 8 lần. Trong bài này 1 MB = 10⁶ byte; nếu đề quy ước 2²⁰ byte thì theo đề.

---

## 1.4 Độ trễ, mất gói, thông lượng

### 1.4.1 Bốn loại độ trễ tại một nút (T1 tr. 47–48)

```text
d_nodal = d_proc + d_queue + d_trans + d_prop
```

| Loại trễ | Gói đang làm gì | Công thức | Phụ thuộc vào |
|---|---|---|---|
| Xử lý (processing) | Router kiểm tra gói, chọn cổng ra | Đề cho sẵn | Thiết bị |
| Hàng đợi (queuing) | Chờ tới lượt được gửi | Không có công thức cố định | Lượng gói đang chờ |
| Truyền (transmission) | Được đẩy hết các bit lên dây | `L/R` | Độ dài gói, tốc độ link |
| Lan truyền (propagation) | Bit chạy dọc theo dây | `d/s` | Khoảng cách, tốc độ tín hiệu |

| Ký hiệu | Nghĩa | Đơn vị |
|---|---|---|
| `L` | Độ dài gói | bit |
| `R` | Tốc độ truyền của link | bit/s |
| `d` | Chiều dài link | m |
| `s` | Tốc độ lan truyền, thường khoảng 2×10⁸ | m/s |

### 1.4.2 Trễ truyền khác trễ lan truyền thế nào?

Hình dung đoàn xe qua trạm thu phí (T1 tr. 49):

- Trạm thu phí mất 1 phút phục vụ một xe → giống **trễ truyền**.
- Xe chạy 100 km tới trạm kế tiếp → giống **trễ lan truyền**.

Slide cho đoàn 10 xe, tốc độ 1000 km/giờ:

1. Xe đầu qua trạm 1 ở phút thứ 1.
2. Chạy 100 km hết 100/1000 giờ = 6 phút, nên tới trạm 2 ở phút thứ 7.
3. Lúc đó trạm 1 mới xong 7 xe, còn 3 xe.

Kết luận: **bit đầu của gói có thể đã tới nút sau trong khi các bit cuối còn chưa rời nút trước.**

| Thay đổi | Trễ truyền `L/R` | Trễ lan truyền `d/s` |
|---|---|---|
| Gói dài gấp đôi | Tăng gấp đôi | Không đổi |
| Tốc độ link gấp đôi | Giảm một nửa | Không đổi |
| Khoảng cách gấp đôi | Không đổi | Tăng gấp đôi |

### 1.4.3 Ví dụ 1: một link (tự soạn)

Gói 1500 byte, link 10 Mbps, dài 2000 km, s = 2×10⁸ m/s. Bỏ qua xử lý và hàng đợi.

```text
L       = 1500 × 8 = 12 000 bit
d_trans = 12 000 / 10 000 000 = 0,0012 s = 1,2 ms
d_prop  = 2 000 000 / (2×10⁸) = 0,01 s   = 10 ms
Tổng    = 1,2 + 10 = 11,2 ms
```

### 1.4.4 Ví dụ 2: qua một router, store-and-forward (tự soạn)

```text
A ──10 Mbps, 100 km── Router ──2 Mbps, 400 km── B
```

Vẫn gói 12 000 bit, s = 2×10⁸ m/s, bỏ qua xử lý và hàng đợi.

| Chặng | Trễ truyền | Trễ lan truyền |
|---|---:|---:|
| A → Router | 12 000 / 10⁷ = 1,2 ms | 10⁵ / (2×10⁸) = 0,5 ms |
| Router → B | 12 000 / (2×10⁶) = 6 ms | 4×10⁵ / (2×10⁸) = 2 ms |
| **Tổng** | **7,2 ms** | **2,5 ms** |

Tổng trễ đầu cuối = 7,2 + 2,5 = **9,7 ms**. Mỗi chặng đều phải cộng một lần `L/R`, vì router nhận đủ gói mới gửi tiếp.

**Công thức chung cho một gói:**

```text
d_đầu_cuối = Σ (L/R_i) + Σ (d_i/s_i) + trễ xử lý, hàng đợi (nếu đề cho)
```

### 1.4.5 Gửi nhiều gói liên tiếp

Có `P` gói, `N` link cùng tốc độ `R`, bỏ qua lan truyền, xử lý:

```text
T = (N + P − 1) × L/R
```

Lý do: gói đầu cần `N × L/R` để tới đích; sau đó cứ mỗi `L/R` lại có thêm một gói tới. Công thức này suy ra từ store-and-forward, chỉ dùng khi **các link cùng tốc độ**.

Ví dụ: 3 gói, 2 link, L/R = 1 ms → T = (2 + 3 − 1) × 1 = **4 ms**.

### 1.4.6 Đọc kỹ đề đang hỏi mốc nào

| Đề hỏi | Cách tính (một link) |
|---|---|
| Thời gian đẩy hết gói lên link | `L/R` |
| Khi nào bit **đầu tiên** tới đầu kia | `d/s` |
| Khi nào bit **cuối cùng** tới đầu kia (nhận đủ gói) | `L/R + d/s` |
| RTT (đi và về) | Bằng `2d/s` khi bỏ qua các trễ khác, hai chiều giống nhau |

Nếu có router ở giữa, bit đầu tiên chỉ rời router **sau khi router nhận đủ cả gói**. Ví dụ 2 ở trên: bit đầu tới B sau 1,2 + 0,5 + 2 = 3,7 ms, còn bit cuối tới sau 9,7 ms.

### 1.4.7 Trễ hàng đợi và cường độ lưu lượng (T1 tr. 50)

```text
Cường độ lưu lượng = L × a / R
```

`a` là số gói đến trung bình mỗi giây. `L×a` là số bit đến mỗi giây, `R` là số bit gửi đi được mỗi giây.

| La/R | Chuyện gì xảy ra |
|---|---|
| Gần 0 | Trễ hàng đợi rất nhỏ |
| Tiến gần 1 | Trễ hàng đợi tăng rất mạnh |
| Lớn hơn 1 | Đến nhiều hơn khả năng gửi, hàng đợi dài mãi, trễ trung bình tiến tới vô hạn |

Ví dụ: 900 gói/s, mỗi gói 10 000 bit, link 10 Mbps → La/R = 9×10⁶ / 10⁷ = **0,9**: vẫn kịp gửi nhưng trễ hàng đợi đã lớn.

### 1.4.8 Mất gói (T1 tr. 46, 53)

- Bộ đệm trước mỗi link ra có kích thước **hữu hạn**.
- Bộ đệm đầy thì gói mới đến bị **hủy**.
- Gói mất có thể được nút trước gửi lại, được máy nguồn gửi lại, hoặc **không ai gửi lại**, tùy giao thức.

### 1.4.9 Đo trễ thực tế bằng traceroute (T1 tr. 51–52)

- Gửi **3 gói thử** tới từng router trên đường đi; router thứ `i` ứng với TTL = `i`.
- Mỗi dòng kết quả là một router với 3 giá trị thời gian đi–về.
- Dấu `*` nghĩa là không nhận được phản hồi: mất gói hoặc router không trả lời.
- Trễ tăng vọt giữa hai dòng thường do link rất dài, ví dụ cáp xuyên đại dương trong slide.
- Router sau có thể hiện trễ **nhỏ hơn** router trước, vì mỗi dòng là một lần đo riêng, hàng đợi lúc đo khác nhau *(bổ sung)*.

### 1.4.10 Thông lượng (T1 tr. 54–56)

**Thông lượng** là số bit thực sự chuyển được từ nguồn đến đích trong một đơn vị thời gian.

- **Tức thời:** tốc độ tại một thời điểm.
- **Trung bình:** tốc độ tính trên cả khoảng thời gian.

Nhiều link nối tiếp thì **link chậm nhất quyết định**, gọi là **nút thắt cổ chai** (bottleneck):

```text
Thông lượng = min(R1, R2, ..., Rn)
```

Khi 10 kết nối chia đều đường trục tốc độ `R`, mỗi kết nối được:

```text
min(Rs, Rc, R/10)
```

**Ví dụ (tự soạn):** Rs = 2 Mbps, Rc = 1 Mbps, đường trục R = 5 Mbps chia cho 10 kết nối.

1. Phần mỗi kết nối trên đường trục: 5/10 = 0,5 Mbps.
2. min(2; 1; 0,5) = **0,5 Mbps**, nút thắt là đường trục.

Tải tệp rất lớn: thời gian xấp xỉ `F / thông lượng`. Tệp 4 MB = 32 Mbit với thông lượng 0,5 Mbps mất khoảng 64 s.

> **Đừng lẫn:** `min(R_i)` dùng cho **thông lượng**. Tính **độ trễ của một gói** thì phải cộng từng `L/R_i`, không lấy `L/min(R_i)`.

---

## 1.5 Mô hình phân tầng

### 1.5.1 Vì sao chia tầng? (T1 tr. 58–61)

- Mạng rất phức tạp, chia tầng giúp thấy rõ từng phần và quan hệ giữa chúng.
- Mỗi tầng cung cấp dịch vụ cho tầng trên, dựa vào dịch vụ của tầng dưới.
- Thay đổi cách làm bên trong một tầng **không ảnh hưởng** các tầng còn lại, miễn dịch vụ giữ nguyên.

### 1.5.2 Năm tầng Internet (T1 tr. 62, 66)

| # | Tầng | Việc chính | Phạm vi | Đơn vị dữ liệu | Ví dụ |
|---:|---|---|---|---|---|
| 5 | Ứng dụng (Application) | Phục vụ ứng dụng mạng | Ứng dụng ↔ ứng dụng | Message | HTTP, SMTP, IMAP, DNS |
| 4 | Vận chuyển (Transport) | Chuyển dữ liệu giữa các **tiến trình** | Tiến trình ↔ tiến trình | Segment | TCP, UDP |
| 3 | Mạng (Network) | Định tuyến gói từ nguồn đến đích | **Host ↔ host** | Datagram | IP, giao thức định tuyến |
| 2 | Liên kết (Link) | Chuyển dữ liệu giữa hai nút **kề nhau** | Nút ↔ nút kề | Frame | Ethernet, 802.11 (Wi-Fi), PPP |
| 1 | Vật lý (Physical) | Truyền từng bit trên đường truyền | Trên một đường truyền | Bit | Cáp, sóng vô tuyến |

### 1.5.3 Mô hình OSI 7 tầng *(bổ sung, T1 không trình bày)*

| # | OSI | Tương ứng mô hình Internet 5 tầng |
|---:|---|---|
| 7 | Application | Application |
| 6 | Presentation: định dạng, mã hóa, nén | Application |
| 5 | Session: quản lý phiên, đồng bộ | Application |
| 4 | Transport | Transport |
| 3 | Network | Network |
| 2 | Data Link | Link |
| 1 | Physical | Physical |

Từ dưới lên: **Physical → Data Link → Network → Transport → Session → Presentation → Application**.

Một số tài liệu gộp Link và Physical nên nói TCP/IP có **4 lớp**. Gặp câu hỏi số lớp, xem đề đang dùng mô hình nào.

### 1.5.4 Đóng gói (encapsulation) (T1 tr. 63–66)

Mỗi tầng thêm **header** của mình vào trước dữ liệu nhận từ tầng trên:

```text
Ứng dụng     [ M ]                       message
Vận chuyển   [ Ht | M ]                  segment
Mạng         [ Hn | Ht | M ]             datagram
Liên kết     [ Hl | Hn | Ht | M ]        frame
Vật lý       0 1 0 1 1 ...               bit
```

- Bên gửi: đi từ trên xuống, thêm dần header.
- Bên nhận: đi từ dưới lên, gỡ dần header, tầng nào đọc header của tầng đó.
- Tầng vật lý chỉ truyền bit, **không thêm header**.

**Ví dụ (tự soạn):** message 1000 byte, header TCP 20, header IP 20, phần Ethernet thêm 18 byte (14 đầu + 4 CRC, chi tiết ở Chương 5).

| Đơn vị | Kích thước |
|---|---:|
| Message | 1000 byte |
| Segment | 1020 byte |
| Datagram | 1040 byte |
| Frame | 1058 byte |

Phần phụ thêm chiếm 58/1058 ≈ 5,5% frame.

### 1.5.5 Dữ liệu đi qua switch và router ra sao? (T1 tr. 67)

![Đóng gói từ nguồn đến đích](../../../tmp/study_audit/T1_ch1_page_067.png)

| Thiết bị | Xử lý đến tầng | Làm gì với gói |
|---|---|---|
| Host | Cả 5 tầng | Đóng gói khi gửi, mở gói khi nhận |
| Switch | Liên kết (tầng 2) | Đọc header tầng liên kết để chuyển frame |
| Router | Mạng (tầng 3) | Gỡ header liên kết cũ, đọc header IP, đóng header liên kết **mới** cho chặng sau |

Switch và router không cần đọc segment TCP hay message HTTP để chuyển tiếp.

---

## Tổng hợp công thức

| Cần tính | Công thức |
|---|---|
| Trễ truyền | `L/R` |
| Trễ lan truyền | `d/s` |
| Trễ tại một nút | `d_proc + d_queue + d_trans + d_prop` |
| Trễ đầu cuối, một gói | `Σ(L/R_i) + Σ(d_i/s_i)` |
| P gói qua N link cùng tốc độ | `(N + P − 1) × L/R` |
| Cường độ lưu lượng | `L×a/R` |
| Thông lượng nối tiếp | `min(R_i)` |
| n kết nối chia đều link R | `R/n` trên link đó |

## Dễ nhầm

| Chỗ nhầm | Nhớ đúng |
|---|---|
| Byte và bit | Nhân 8 trước khi chia cho `R` |
| Tốc độ `R` và tốc độ `s` | `R` tính bằng bit/s, `s` tính bằng m/s |
| Link nhanh hơn thì tín hiệu chạy nhanh hơn | Sai. `R` tăng chỉ làm giảm trễ truyền |
| Trễ lan truyền và RTT | Một chiều / cả đi lẫn về |
| Trễ và thông lượng | Trễ thì **cộng** từng chặng / thông lượng lấy **min** |
| Tầng vận chuyển và tầng mạng | Tiến trình ↔ tiến trình / host ↔ host |
| Segment, datagram, frame | Tầng 4, tầng 3, tầng 2 |

## Nguồn

- T1 tr. 29 (store-and-forward), tr. 46–56 (trễ, mất gói, thông lượng), tr. 58–67 (phân tầng, đóng gói).
- Tự soạn: các ví dụ có ghi chú, bảng dễ nhầm. Bổ sung ngoài slide: mô hình OSI, cách gọi TCP/IP 4 lớp, giải thích trễ giảm trong traceroute.
