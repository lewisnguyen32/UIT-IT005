# Chương 2: Tầng ứng dụng

- **Phạm vi cuối kỳ:** 2.1–2.4, theo [giới hạn ôn tập](../../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận). Không ôn phân phối file P2P và 2.5 lập trình socket.
- **Mức độ gặp trong đề tham khảo:** 11/161 lượt ở CK01–CK04 và 4/40 câu ở CK05. Hay hỏi cổng dịch vụ, đọc thông điệp HTTP, mã trạng thái, cookie, bản ghi DNS.
- **Nguồn:** [T2](<../../../Lý thuyết/[BHT CNPM] NMMMT_Chương 2 _Tầng ứng dụng.pdf>), ghi là `T2 tr. x` theo trang PDF. Chỗ ghi *(bổ sung)* không có trong slide.

Sơ đồ tổng quát: [toàn cảnh Chương 1–3](../TOAN_CANH_CHUONG_1_2_3.md). Chương khác: [Chương 1](Chuong1.md) · [Chương 3](Chuong3.md).

---

## 2.1 Nguyên lý ứng dụng mạng

### 2.1.1 Hai kiến trúc ứng dụng (T2 tr. 5–7)

| | Client–server | P2P (ngang hàng) |
|---|---|---|
| Ai cung cấp dịch vụ | Server | Mỗi peer vừa yêu cầu vừa cung cấp |
| Máy luôn hoạt động | Server luôn bật | Không cần |
| Địa chỉ IP | Server cố định, client có thể đổi | Peer có thể đổi |
| Hai client nói chuyện trực tiếp | Không | Có |
| Mở rộng | Thêm server, trung tâm dữ liệu | Tự mở rộng: thêm peer là thêm cả nhu cầu lẫn năng lực |
| Khó khăn | Server có thể quá tải | Quản lý phức tạp |
| Ví dụ | HTTP, IMAP, FTP | BitTorrent |

Ứng dụng chỉ chạy trên **thiết bị đầu cuối**. Router, switch ở lõi mạng không chạy ứng dụng của người dùng.

### 2.1.2 Tiến trình, socket, cổng (T2 tr. 8–9)

| Khái niệm | Hiểu ngắn gọn |
|---|---|
| Tiến trình (process) | Chương trình đang chạy trên host |
| Socket | “Cánh cửa” giữa tiến trình và tầng vận chuyển. Bên trong cửa do lập trình viên quản lý, bên ngoài do hệ điều hành quản lý |
| Địa chỉ IP | Xác định **host nào** |
| Số cổng (port) | Xác định **tiến trình nào** trên host đó |

Chỉ có IP là chưa đủ, vì một host chạy nhiều tiến trình cùng lúc. Phải dùng **IP + port**.

Ví dụ: gửi HTTP tới `gaia.cs.umass.edu` là gửi tới IP `128.119.245.12`, cổng `80`.

### 2.1.3 Một giao thức tầng ứng dụng quy định gì? (T2 tr. 10)

1. **Loại thông điệp:** request, response...
2. **Cú pháp:** có những trường nào, viết ra sao.
3. **Ngữ nghĩa:** mỗi trường có ý nghĩa gì.
4. **Quy tắc:** khi nào gửi, khi nào và cách trả lời.

- **Giao thức mở:** định nghĩa trong RFC, ai cũng đọc được. Ví dụ HTTP, SMTP.
- **Giao thức độc quyền:** ví dụ Skype, Zoom.

### 2.1.4 Ứng dụng cần gì ở tầng vận chuyển? (T2 tr. 11–12)

Bốn nhu cầu: **toàn vẹn dữ liệu, định thì (độ trễ thấp), thông lượng, an ninh**.

| Ứng dụng | Chịu mất dữ liệu? | Thông lượng | Nhạy thời gian? |
|---|---|---|---|
| Truyền tệp, e-mail, web | Không | Mềm dẻo | Không |
| Audio/video thời gian thực | Có | Audio 5 Kbps–1 Mbps, video 10 Kbps–5 Mbps | Có, cỡ chục ms |
| Streaming audio/video | Có | Như trên | Có, vài giây |
| Game tương tác | Có | Từ vài Kbps | Có, cỡ chục ms |
| Nhắn tin | Không | Mềm dẻo | Có và không |

“Mềm dẻo” (elastic) nghĩa là có bao nhiêu thông lượng dùng bấy nhiêu.

### 2.1.5 TCP và UDP cho ứng dụng (T2 tr. 13–15)

| Dịch vụ | TCP | UDP |
|---|---|---|
| Truyền tin cậy | Có | Không |
| Điều khiển luồng | Có | Không |
| Điều khiển tắc nghẽn | Có | Không |
| Thiết lập kết nối | Có | Không |
| Bảo đảm độ trễ | **Không** | Không |
| Bảo đảm thông lượng tối thiểu | **Không** | Không |
| Mã hóa | **Không** | Không |

**TLS** bổ sung mã hóa, toàn vẹn dữ liệu và chứng thực đầu cuối cho kết nối TCP. TLS được triển khai ở **tầng ứng dụng**: ứng dụng dùng thư viện TLS, TLS dùng TCP. HTTPS là HTTP chạy trên TLS.

| Ứng dụng | Giao thức ứng dụng | Vận chuyển |
|---|---|---|
| Truyền tệp | FTP | TCP |
| E-mail | SMTP | TCP |
| Web | HTTP | TCP |
| Điện thoại Internet | SIP, RTP, độc quyền | TCP hoặc UDP |
| Streaming | HTTP, DASH | TCP |
| Game tương tác | Độc quyền | UDP hoặc TCP |

### 2.1.6 Bảng cổng cần thuộc

T2 chỉ in cổng 80 và 25. Các cổng còn lại là *bổ sung*, đã đối chiếu ở [bản tổng hợp giữa kỳ](<../../Giữa Kỳ/TONG_HOP_KIEN_THUC_NMMMT_3_CHUONG.md>), trừ SSH, Telnet, DHCP theo quy ước chuẩn.

| Giao thức | Vận chuyển | Cổng | Dùng để |
|---|---|---:|---|
| HTTP | TCP | **80** | Web |
| HTTPS | TCP | **443** | Web có mã hóa |
| SMTP | TCP | **25** | Gửi, chuyển thư |
| POP3 | TCP | **110** | Tải thư về |
| IMAP | TCP | **143** | Đọc, quản lý thư trên server |
| DNS | UDP, có hỗ trợ TCP | **53** | Phân giải tên miền |
| FTP | TCP | **21** điều khiển, **20** dữ liệu (chế độ active) | Truyền tệp |
| SSH | TCP | 22 | Đăng nhập từ xa có mã hóa |
| Telnet | TCP | 23 | Đăng nhập từ xa không mã hóa |
| DHCP | UDP | 67, 68 | Cấp địa chỉ IP (học ở Chương 4) |

- Đây là cổng **mặc định phía server**. Client thường dùng một cổng tạm thời khác.
- URL có thể chỉ định cổng khác: `http://www.example.com:8080/` thì truy cập cổng **8080**, không phải 80.
- Tất cả giao thức trong bảng đều thuộc **tầng ứng dụng**, kể cả DNS và DHCP.

---

## 2.2 Web và HTTP

### 2.2.1 Trang web, đối tượng, URL (T2 tr. 17)

- Trang web gồm **một file HTML cơ sở** và các **đối tượng** (object) được tham chiếu: ảnh, audio...
- Mỗi đối tượng có một URL riêng.

```text
www.someschool.edu / someDept/pic.gif
└── tên máy ──────┘ └── đường dẫn ──┘
```

Một HTML tham chiếu 5 ảnh thì trình duyệt phải lấy **6 đối tượng**.

### 2.2.2 HTTP hoạt động ra sao? (T2 tr. 18–19)

1. Client mở kết nối TCP tới cổng 80 của server.
2. Server chấp nhận kết nối.
3. Client gửi **request**, server trả **response**.
4. Đóng kết nối TCP.

**HTTP là giao thức không lưu trạng thái (stateless):** server không nhớ các request trước đó. Muốn nhớ người dùng thì dùng cookie (mục 2.2.7).

### 2.2.3 Kết nối không bền vững và bền vững (T2 tr. 20–24)

| | Không bền vững | Bền vững |
|---|---|---|
| Số đối tượng mỗi kết nối TCP | Tối đa **1** | **Nhiều** |
| Mặc định ở | HTTP/1.0 *(bổ sung)* | HTTP/1.1 |
| Nhược / ưu | Mỗi đối tượng tốn 2 RTT, tốn tài nguyên hệ điều hành | Chỉ tốn 1 RTT mở kết nối một lần |

**RTT** là thời gian một gói nhỏ đi từ client đến server rồi quay lại.

**Lấy một đối tượng qua kết nối mới:**

```text
1 RTT  mở kết nối TCP
1 RTT  gửi request, nhận những byte đầu của response
t      thời gian truyền đối tượng
──────────────────────────────
Tổng = 2 RTT + t
```

**Lấy một HTML tham chiếu `m` đối tượng** (tất cả cùng server, mỗi đối tượng truyền mất `t`, bỏ qua DNS, TLS, xử lý và thời gian truyền request):

| Cách tải | Tổng thời gian |
|---|---|
| Không bền vững, tuần tự | `(m + 1) × (2 RTT + t)` |
| Không bền vững, `k` kết nối song song | `(2 RTT + t) + ⌈m/k⌉ × (2 RTT + t)`, coi như `t` không đổi khi tải song song |
| Bền vững, không pipelining | `(m + 2) RTT + (m + 1) t` |
| Bền vững, có pipelining | `3 RTT + (m + 1) t` |

**Pipelining** là gửi nhiều request liền nhau, không chờ từng response. Bền vững **không có nghĩa** là luôn có pipelining.

**Ví dụ (tự soạn):** m = 10, RTT = 100 ms, t = 10 ms.

| Cách tải | Tính | Kết quả |
|---|---|---:|
| Không bền vững, tuần tự | 11 × 210 | 2310 ms |
| Không bền vững, 5 kết nối song song | 210 + 2 × 210 | 630 ms |
| Bền vững, không pipelining | 12 × 100 + 11 × 10 | 1310 ms |
| Bền vững, có pipelining | 3 × 100 + 11 × 10 | 410 ms |

> T2 tr. 24 ghi “chỉ cần một RTT cho tất cả đối tượng được tham chiếu”. Câu này đúng khi client gửi request liên tiếp (pipelining). Tải tuần tự từng đối tượng vẫn tốn 1 RTT mỗi đối tượng.

### 2.2.4 HTTP request (T2 tr. 25–27)

```text
GET /index.html HTTP/1.1              ← dòng yêu cầu: method, URL, phiên bản
Host: www-net.cs.umass.edu            ┐
User-Agent: Mozilla/5.0 ...           │
Accept: text/html                     │ các dòng header
Accept-Language: en-us                │
Connection: keep-alive                ┘
                                      ← dòng trống: hết phần header
(body nếu có)
```

Mỗi dòng kết thúc bằng `\r\n`.

| Header | Ý nghĩa |
|---|---|
| `Host` | Tên máy chủ muốn truy cập |
| `User-Agent` | Trình duyệt, phần mềm phía client |
| `Accept-Language` | Ngôn ngữ mong muốn |
| `Connection: keep-alive` / `close` | Giữ kết nối / đóng sau khi trả lời |
| `If-Modified-Since` | Chỉ gửi nội dung nếu đã đổi sau thời điểm này |
| `Cookie` | Gửi lại mã cookie đã nhận |
| `Authorization` | Thông tin xác thực của người dùng *(bổ sung)* |

**Ghép URL đầy đủ:** lấy `Host` + đường dẫn trong dòng yêu cầu. Ví dụ trên là `http://www-net.cs.umass.edu/index.html`.

| Method | Dùng để |
|---|---|
| GET | Lấy đối tượng. Có thể gửi dữ liệu trong URL sau dấu `?`: `/animalsearch?monkeys&banana` |
| POST | Gửi dữ liệu người dùng nhập, nằm trong **body** |
| HEAD | Giống GET nhưng chỉ lấy **header**, không lấy nội dung |
| PUT | Tải tệp lên, thay thế hoàn toàn tệp tại URL đó |

### 2.2.5 HTTP response (T2 tr. 28)

```text
HTTP/1.1 200 OK                       ← dòng trạng thái: phiên bản, mã, cụm từ
Date: Tue, 08 Sep 2020 00:53:20 GMT   ┐
Server: Apache/2.4.6                  │
Last-Modified: Tue, 01 Mar 2016 ...   │ các dòng header
Content-Length: 2651                  │
Content-Type: text/html               ┘
                                      ← dòng trống
data data data ...                    ← body
```

| Header | Ý nghĩa |
|---|---|
| `Date` | Lúc server tạo response |
| `Last-Modified` | Lần cuối **đối tượng** được sửa |
| `Content-Length` | Độ dài **body** tính bằng byte, không gồm header |
| `Content-Type` | Loại dữ liệu trong body |
| `Set-Cookie` | Yêu cầu trình duyệt lưu cookie |

### 2.2.6 Mã trạng thái (T2 tr. 29, 47)

| Mã | Ý nghĩa |
|---|---|
| **200 OK** | Thành công, đối tượng nằm trong response |
| **301 Moved Permanently** | Đã chuyển vĩnh viễn, địa chỉ mới ở header `Location` |
| **304 Not Modified** | Chưa thay đổi, dùng bản trong cache |
| **400 Bad Request** | Server không hiểu request |
| **404 Not Found** | Không có tài liệu này trên server |
| **502 Bad Gateway** *(bổ sung)* | Máy chủ trung gian nhận phản hồi không hợp lệ từ server phía sau |
| **505 HTTP Version Not Supported** | Server không hỗ trợ phiên bản HTTP |

Nhóm mã: `2xx` thành công, `3xx` chuyển hướng hoặc dùng cache, `4xx` lỗi phía client, `5xx` lỗi phía server *(bổ sung)*.

**Người dùng có xem được nội dung không?** 200: có. 304: có, lấy từ cache. 404 và 502: không xem được nội dung yêu cầu.

### 2.2.7 Cookie (T2 tr. 31–39)

Cookie giúp website nhớ người dùng dù HTTP không lưu trạng thái. Bốn thành phần:

1. Header `Set-Cookie` trong response.
2. Header `Cookie` trong các request sau.
3. Tệp cookie trên máy người dùng, do trình duyệt quản lý.
4. Cơ sở dữ liệu phía website.

**Ví dụ lần đầu vào Amazon:**

| Bước | Diễn biến |
|---:|---|
| 1 | Trình duyệt gửi request bình thường |
| 2 | Server tạo ID 1678, lưu vào cơ sở dữ liệu, trả về `Set-Cookie: 1678` |
| 3 | Trình duyệt lưu lại |
| 4 | Các lần sau trình duyệt gửi `Cookie: 1678`, server nhận ra người dùng |

- **Dùng cho:** cấp phép, giỏ hàng, gợi ý, phiên đăng nhập webmail.
- **Quyền riêng tư:** cookie *bên thứ nhất* của trang mình chủ động truy cập; cookie *bên thứ ba* của trang khác (ví dụ mạng quảng cáo) có thể theo dõi mình qua nhiều website.

### 2.2.8 Web cache, còn gọi là proxy (T2 tr. 41–46)

```text
Client ──request──> Cache ──(nếu chưa có)──> Server gốc
```

1. Trình duyệt gửi request tới cache.
2. Cache có đối tượng → trả ngay.
3. Cache chưa có → lấy từ server gốc, lưu lại, rồi trả cho client.

Cache vừa là **server** (với client) vừa là **client** (với server gốc).

**Lợi ích:** giảm thời gian đáp ứng, giảm lưu lượng trên link ra Internet. Cache **không** làm link nhanh hơn.

**Bài toán trong slide:** mỗi đối tượng 100 Kbit, 15 request/giây, link ra Internet 1,54 Mbps, trễ phía Internet 2 giây.

| Phương án | Mức sử dụng link ra Internet | Kết quả |
|---|---|---|
| Ban đầu | 15 × 100 Kbit = 1,5 Mbps; 1,5/1,54 ≈ **0,97** | Trễ hàng đợi rất lớn, cỡ phút |
| Nâng link lên 154 Mbps | 1,5/154 ≈ 0,0097 | Trễ khoảng 2 giây, nhưng đắt |
| Đặt cache, tỷ lệ trúng 0,4 | 0,6 × 1,5 = 0,9 Mbps; 0,9/1,54 ≈ **0,58** | 0,6 × 2,01 + 0,4 × (vài ms) ≈ **1,2 giây**, rẻ |

Slide dịch *utilization* là “độ khả dụng”; hiểu đúng là **mức sử dụng link**, càng gần 1 thì hàng đợi càng dài.

### 2.2.9 GET có điều kiện (T2 tr. 47)

Trình duyệt đã có bản lưu, muốn hỏi bản đó còn mới không:

```text
Client → If-Modified-Since: <thời điểm>
Server → 304 Not Modified          (chưa đổi, KHÔNG gửi lại đối tượng)
      hoặc 200 OK + nội dung mới   (đã đổi)
```

### 2.2.10 HTTP/2 (T2 tr. 48–50)

| | HTTP/1.1 | HTTP/2 |
|---|---|---|
| Thứ tự trả đối tượng | Theo thứ tự yêu cầu (FCFS) | Theo mức ưu tiên client chỉ định |
| Vấn đề | Đối tượng nhỏ phải chờ sau đối tượng lớn (**HOL blocking**) | Chia đối tượng thành các frame, gửi xen kẽ để giảm chờ |
| Method, mã trạng thái, header | – | Hầu hết giữ nguyên |

---

## 2.3 E-mail

### 2.3.1 Ba thành phần (T2 tr. 53–54)

| Thành phần | Vai trò |
|---|---|
| User agent (UA) | Phần mềm soạn, đọc thư: Outlook, ứng dụng Mail |
| Mail server | Giữ **mailbox** (thư đã đến) và **message queue** (thư chờ gửi đi) |
| SMTP | Giao thức gửi, chuyển thư |

### 2.3.2 Alice gửi thư cho Bob (T2 tr. 56)

```text
UA Alice ──SMTP──> Mail server Alice ──SMTP──> Mail server Bob ──POP3/IMAP/HTTP──> UA Bob
```

| Bước | Diễn biến |
|---:|---|
| 1 | Alice soạn thư bằng UA |
| 2 | UA gửi thư tới mail server của Alice (SMTP), thư vào **message queue** |
| 3 | Mail server của Alice mở kết nối TCP tới mail server của Bob |
| 4 | Gửi thư qua kết nối đó (SMTP) |
| 5 | Mail server của Bob cất thư vào **mailbox** của Bob |
| 6 | Bob mở UA đọc thư (POP3, IMAP hoặc HTTP) |

Bob tắt máy thì thư vẫn tới được mailbox, vì mailbox nằm trên server.

### 2.3.3 SMTP (T2 tr. 55, 57–59)

- Dùng **TCP, cổng 25**. Thư đi thẳng từ server gửi tới server nhận.
- Ba giai đoạn: **bắt tay → truyền thư → đóng**.
- Client gửi lệnh dạng ASCII, server trả mã trạng thái và cụm từ.

```text
S: 220 hamburger.edu                         ← server sẵn sàng
C: HELO crepes.fr                            ← chào
S: 250 Hello crepes.fr
C: MAIL FROM: <alice@crepes.fr>              ← người gửi
S: 250 ... Sender ok
C: RCPT TO: <bob@hamburger.edu>              ← người nhận
S: 250 ... Recipient ok
C: DATA                                      ← bắt đầu nội dung
S: 354 Enter mail, end with "." on a line by itself
C: Do you like ketchup?
C: .                                         ← dấu chấm một mình: hết thư
S: 250 Message accepted for delivery
C: QUIT
S: 221 closing connection
```

| | HTTP | SMTP |
|---|---|---|
| Kiểu | **Kéo** (pull): client lấy dữ liệu về | **Đẩy** (push): client đẩy thư đi |
| Nhiều đối tượng | Mỗi đối tượng một response | Gộp nhiều phần trong một thư |
| Mã hóa ký tự | Không bắt buộc ASCII 7 bit cho body *(bổ sung)* | Header và body phải là ASCII 7 bit |
| Kết nối | Bền vững hoặc không | Bền vững |
| Dấu hiệu hết thông điệp | Ví dụ dựa vào `Content-Length` *(bổ sung)* | `CRLF.CRLF` |

**Định dạng thư:** header (`To:`, `From:`, `Subject:`) → dòng trống → body. Các dòng này nằm trong phần `DATA`, **khác** lệnh SMTP `MAIL FROM`, `RCPT TO`.

### 2.3.4 Lấy thư về đọc (T2 tr. 60)

| Giao thức | Cách làm |
|---|---|
| POP3 | Xác thực rồi **tải thư về** máy |
| IMAP | Thư **nằm trên server**; đọc, xóa, tạo thư mục ngay trên server |
| HTTP (webmail) | Đọc thư qua trình duyệt: Gmail, Yahoo! Mail. Phía sau vẫn dùng SMTP để gửi, IMAP hoặc POP để lấy |

T2 ghi IMAP là “Internet Mail Access Protocol”; tên chuẩn là **Internet Message Access Protocol** *(bổ sung)*.

---

## 2.4 DNS

### 2.4.1 DNS là gì? (T2 tr. 62–64)

- Con người dùng tên (`uit.edu.vn`), mạng dùng địa chỉ IP. DNS đổi qua lại giữa hai thứ.
- DNS là **cơ sở dữ liệu phân tán, phân cấp**, đồng thời là **giao thức tầng ứng dụng**.

| Dịch vụ | Giải thích |
|---|---|
| Dịch tên máy → IP | Việc chính |
| Bí danh máy (host aliasing) | Một máy có tên gốc và nhiều bí danh |
| Bí danh mail server | Tên miền e-mail trỏ tới tên mail server |
| Cân bằng tải | Một tên ứng với nhiều IP của các server bản sao |

**Vì sao không dùng một server DNS duy nhất?** Hỏng một chỗ là hỏng hết, lưu lượng dồn về một nơi, ở xa nhiều người dùng, khó bảo trì → **không mở rộng được**.

### 2.4.2 Phân cấp (T2 tr. 65–69)

```text
                  Root (gốc)
        ┌────────────┼────────────┐
      .com         .org          .edu        ← TLD
     ┌──┴───┐        │         ┌───┴────┐
  yahoo   amazon    pbs       nyu     umass  ← Authoritative
```

| Loại server | Việc |
|---|---|
| Root | Chỉ đường tới server TLD. Có 13 máy chủ gốc (logic), mỗi máy có nhiều bản sao |
| TLD | Phụ trách `.com`, `.org`, `.edu`, `.vn`...; chỉ đường tới server có thẩm quyền |
| Authoritative | Server của tổ chức, giữ ánh xạ tên → IP chính thức |
| Local DNS | Do ISP, trường, công ty đặt. Host hỏi server này **trước tiên**. **Không hoàn toàn thuộc** hệ thống phân cấp |

Local DNS có câu trả lời trong cache thì trả lời ngay, không phải hỏi root.

### 2.4.3 Truy vấn lặp (iterative) (T2 tr. 70–71)

![Truy vấn lặp](../../../tmp/pdfs/dns_page70.png)

`engineering.nyu.edu` cần IP của `gaia.cs.umass.edu`:

| Bước | Ai → ai | Nội dung |
|---:|---|---|
| 1 | Host → Local DNS | Cho tôi IP của gaia.cs.umass.edu |
| 2 → 3 | Local ↔ Root | “Tôi không biết, hỏi TLD .edu đi” |
| 4 → 5 | Local ↔ TLD .edu | “Hỏi dns.cs.umass.edu đi” |
| 6 → 7 | Local ↔ Authoritative | Trả về địa chỉ IP |
| 8 | Local → Host | Đây là IP |

Tổng cộng 8 thông điệp khi chưa có gì trong cache. **Local DNS là bên phải chạy đi hỏi từng nơi.**

### 2.4.4 Truy vấn đệ quy (recursive) (T2 tr. 72)

Server được hỏi **tự đi hỏi tiếp** rồi trả kết quả cuối cùng:

```text
Host → Local → Root → TLD → Authoritative
Host ← Local ← Root ← TLD ← Authoritative
```

| | Lặp | Đệ quy |
|---|---|---|
| Server trả lời | “Hỏi server kia đi” hoặc kết quả | Kết quả cuối cùng |
| Ai làm việc nhiều | Bên hỏi (local DNS) | Server được hỏi |
| Nhược điểm | Bên hỏi phải gửi nhiều lần | Dồn tải lên cấp trên như root |

Trong hình truy vấn lặp, bước 1 và 8 giữa host và local DNS vẫn mang tính đệ quy: host chỉ hỏi một lần, local lo phần còn lại.

### 2.4.5 Cache và TTL (T2 tr. 73)

- Server học được ánh xạ nào thì **lưu lại** để trả lời nhanh lần sau.
- Mỗi mục hết hạn sau thời gian **TTL**.
- Local DNS thường lưu sẵn địa chỉ các server TLD nên ít khi phải hỏi root.
- Máy đổi IP thì nơi khác có thể vẫn dùng IP cũ cho tới khi hết TTL.

TTL của DNS tính bằng **thời gian**, khác TTL trong gói IP (đếm số router đi qua).

### 2.4.6 Bản ghi DNS (T2 tr. 74)

Dạng chung: `(name, value, type, ttl)`

| Type | `name` | `value` | Ví dụ |
|---|---|---|---|
| **A** | Tên máy | Địa chỉ IP | (dns1.networkutopia.com, 212.212.212.1, A) |
| **NS** | Tên miền | Tên server DNS có thẩm quyền | (networkutopia.com, dns1.networkutopia.com, NS) |
| **CNAME** | Bí danh | Tên gốc | (www.ibm.com, servereast.backup2.ibm.com, CNAME) |
| **MX** | Tên miền | Tên mail server | (networkutopia.com, mail.networkutopia.com, MX) |

Chỉ **A** có `value` là địa chỉ IP. NS, CNAME, MX đều trả về **một cái tên**, cần tra thêm bản ghi A để có IP. Tên mail server ở dòng MX là ví dụ tự đặt.

### 2.4.7 Thông điệp DNS (T2 tr. 75–76)

Truy vấn và trả lời **dùng chung một định dạng**:

| Phần | Nội dung |
|---|---|
| Identification (16 bit) | Mã truy vấn, câu trả lời mang cùng mã |
| Flags | Truy vấn hay trả lời, muốn đệ quy, có hỗ trợ đệ quy, trả lời có thẩm quyền |
| 4 trường đếm | Số question, answer RR, authority RR, additional RR |
| Questions | Tên và loại cần hỏi |
| Answers | Các bản ghi trả lời |
| Authority | Bản ghi về server có thẩm quyền |
| Additional | Thông tin phụ hữu ích |

### 2.4.8 Đăng ký tên miền mới (T2 tr. 77)

Công ty Network Utopia đăng ký `networkutopia.com`:

1. Đăng ký với **registrar**, cung cấp tên và IP của server DNS có thẩm quyền.
2. Registrar thêm vào server TLD `.com` hai bản ghi: một **NS** và một **A**.
3. Trên server có thẩm quyền của mình, công ty tạo bản ghi **A** cho `www.networkutopia.com` và **MX** cho mail server.

---

## Dễ nhầm

| Chỗ nhầm | Nhớ đúng |
|---|---|
| Cookie và cache | Nhớ người dùng / lưu bản sao nội dung |
| `Set-Cookie` và `Cookie` | Trong response / trong request |
| 304 là lỗi | Không. Trình duyệt vẫn hiển thị được bản trong cache |
| GET không gửi được dữ liệu | Gửi được, nằm trong URL sau `?` |
| Bền vững = pipelining | Hai khái niệm khác nhau |
| `Date` và `Last-Modified` | Lúc tạo response / lần sửa đối tượng gần nhất |
| SMTP để đọc thư | SMTP chỉ đẩy thư đi; đọc thư dùng POP3, IMAP, HTTP |
| Mailbox và message queue | Thư đã đến / thư chờ gửi đi |
| DNS thuộc tầng mạng | DNS là giao thức **tầng ứng dụng** |
| Local DNS là authoritative | Local chỉ hỏi hộ và cache, không giữ bản chính thức của mọi tên miền |
| TCP có mã hóa, bảo đảm tốc độ | Không. Mã hóa là do TLS |

## Nguồn và lưu ý lỗi slide

- T2 tr. 3–51 (nguyên lý ứng dụng, HTTP), tr. 53–60 (e-mail), tr. 62–77 (DNS).
- T2 tr. 27 mô tả PUT nhưng ghi nhầm “HTTP POST”. T2 tr. 77 có chỗ viết `networkuptopia`, đúng là `networkutopia`.
- Tự soạn: ví dụ tính HTTP nhiều đối tượng, bảng dễ nhầm. Công thức tải nhiều đối tượng suy ra từ mốc 2 RTT + t ở T2 tr. 23.
