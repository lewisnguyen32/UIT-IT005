# Chương 4 · Tầng mạng (Network Layer)

Đọc theo mục 4.1–4.5 của giới hạn ôn tập. Trọng tâm là hoạt động cơ bản của router, IPv4 và chia subnet, private/public IP, DHCP, NAT và cấu trúc IPv6. Phần định tuyến giữ cả Link-State/Dijkstra và Distance Vector/Bellman–Ford. Số bước dùng để tra lộ trình, số trang tính từ trang đầu của PDF. [Giới hạn ôn tập](../../../memory/nguon-va-pham-vi-cuoi-ky.md#giới-hạn-ôn-tập-được-thầy-cô-xác-nhận) · [Thứ tự học](../THU_TU_HOC_CUOI_KY.md)

[Toàn cảnh Chương 4–5](../TOAN_CANH_CHUONG_4_5.md) · [Chương 5 · Tầng liên kết](Chuong5.md) · [Mốc học](../../../memory.md)

## 4.1 Tổng quan tầng mạng · Bước 1

### Dữ liệu đi từ host nguồn đến host đích

- Tầng vận chuyển tạo **segment**. Host gửi đóng gói segment trong **IP datagram**, rồi tầng liên kết mang datagram trong **frame** qua chặng đầu.
- Router nhận frame trên một cổng, lấy datagram ra, đọc header IP, chọn cổng ra rồi đóng gói lại theo liên kết kế tiếp. Host đích lấy dữ liệu từ IP datagram và giao cho giao thức phù hợp.
- Tầng mạng hoạt động ở **host và router**. Quan hệ host–host của tầng mạng nối với quan hệ tiến trình–tiến trình của tầng vận chuyển và nút–nút kề nhau của tầng liên kết. (T4 tr. 5–7, 48)

| Việc | Phạm vi | Cách hoạt động |
|---|---|---|
| **Forwarding** (chuyển tiếp) | Cục bộ, từng router, thuộc **data plane** | Mỗi datagram tới cổng vào được tra bảng để chọn cổng ra hoặc xử lý theo kết quả tra. |
| **Routing** (định tuyến) | Logic toàn mạng, thuộc **control plane** | Tính đường từ nguồn đến đích và cung cấp thông tin để lập bảng chuyển tiếp. |

Control plane theo cách truyền thống được thực hiện bởi các router trao đổi với nhau. Trong SDN, bộ điều khiển tập trung về mặt logic có thể tính và cài luật vào các thiết bị, còn mỗi thiết bị vẫn chuyển tiếp gói tại chỗ. (T4 tr. 7–9)

### Mô hình dịch vụ Internet

IP cung cấp **best effort**. Gói có thể mất, đến đảo thứ tự hoặc chịu độ trễ khác nhau. Băng thông tối thiểu và hạn mức trễ đầu cuối cũng không được IP bảo đảm. Khi ứng dụng dùng TCP, cơ chế tin cậy của TCP thực hiện ở hai đầu. Các bảo đảm như giao đúng thứ tự, độ trễ tối đa và băng thông tối thiểu trong bảng QoS của slide là các loại dịch vụ mạng có thể thiết kế. (T4 tr. 10–12)

## 4.2 Router và tra bảng chuyển tiếp · Bước 3

- **Cổng vào** xử lý tín hiệu và frame, đọc header, tra bảng. **Bộ chuyển mạch nội bộ** đưa gói sang cổng ra. **Cổng ra** có thể đệm gói trước khi truyền. **Bộ xử lý định tuyến** thực hiện chức năng điều khiển, quản lý và tính hoặc tiếp nhận thông tin dùng để lập bảng chuyển tiếp. (T4 tr. 23–25)
- Trong **destination-based forwarding**, router tra **IP đích**. Với một dòng `N/p`, gói khớp khi `p` bit đầu của IP đích bằng `p` bit đầu của `N`. Trong các dòng khớp, chọn dòng có `p` lớn nhất (**longest-prefix match**, LPM). Tuyến mặc định `0.0.0.0/0` khớp mọi IPv4 và được chọn khi không có dòng khớp dài hơn. Nếu không có dòng khớp và không có tuyến mặc định, router không có đường chuyển tiếp gói theo bảng. (T4 tr. 24–30)
- Có hai cách kiểm cùng một phép khớp. Theo bit, so đúng `p` bit đầu. Theo thập phân, tính dải của prefix rồi kiểm tra IP đích nằm trong dải, hoặc kiểm `(đích AND mask) = N`. Mask và cách tìm dải ở mục 4.3.1.

**Ví dụ tự soạn.** Bốn dòng trong bảng có dải chồng nhau.

| Prefix | Cổng ra | Dải khớp |
|---|---:|---|
| `10.26.48.0/20` | 1 | `10.26.48.0–10.26.63.255` |
| `10.26.56.0/22` | 2 | `10.26.56.0–10.26.59.255` |
| `10.26.58.0/24` | 3 | `10.26.58.0–10.26.58.255` |
| `0.0.0.0/0` | 0 | Mọi địa chỉ IPv4 |

- `10.26.58.7` khớp cả bốn dòng. Prefix dài nhất `/24` cho **cổng 3**.
- `10.26.59.7` khớp `/20`, `/22`, `/0`. Octet thứ ba 56 là `00111000`, còn 59 là `00111011`. Với `/22` cần hai octet đầu và sáu bit đầu của octet thứ ba, tức `001110`. Chọn **cổng 2**.
- `10.26.50.3` khớp `/20` và `/0`, chọn **cổng 1**. `10.26.64.1` chỉ khớp `/0`, chọn **cổng 0**.

## 4.3 Giao thức IP

### 4.3.1 IPv4, subnet mask và địa chỉ trong mạng · Bước 6

IPv4 dài **32 bit = 4 byte**, viết thành bốn octet 0–255. Các bit trong một octet theo trọng số `128, 64, 32, 16, 8, 4, 2, 1`. Ví dụ `197 = 128 + 64 + 4 + 1 = 11000101₂`. Địa chỉ IP gắn với **interface** (giao diện mạng). Router thường có nhiều interface.

Trong mô hình của slide, một **subnet** gồm các interface có chung prefix và có thể liên lạc qua liên kết trực tiếp hoặc qua switch mà không cần qua router. Khi đếm trên sơ đồ, tách các cổng router rồi xét những interface còn nối được với nhau. Trong `LAN A — R1 — R2 — LAN B`, nếu liên kết R1–R2 có prefix riêng, có **ba subnet**, gồm hai LAN và mạng giữa hai router. (T4 tr. 52–56)

**CIDR** (Classless Inter-Domain Routing) viết `a.b.c.d/p`. Prefix có `p` bit, còn `h = 32 − p` bit host. Mask gồm `p` bit 1 liên tiếp từ trái sang, sau đó là `h` bit 0. Ví dụ `/21` có 8 + 8 + 5 bit 1, mask `255.255.248.0`. (T4 tr. 57, LMS4_SUBNET tr. 5–7)

| Số bit 1 trong octet | 0 | 1 | 2 | 3 | 4 | 5 | 6 | 7 | 8 |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Giá trị thập phân | 0 | 128 | 192 | 224 | 240 | 248 | 252 | 254 | 255 |

| Cần tìm | Cách tính trong subnet IPv4 thông thường |
|---|---|
| Địa chỉ mạng `N` | `IP AND mask`, tương đương đặt toàn bộ bit host thành 0. |
| Broadcast của subnet `B` | Đặt toàn bộ bit host thành 1, tức `B = N + 2^h − 1` theo giá trị 32 bit. |
| Dải host dùng được | Từ `N + 1` đến `B − 1`. Một IP ở hai đầu `N`, `B` đã có vai trò dành riêng. |
| Sức chứa | `2^h` địa chỉ, trong đó `2^h − 2` địa chỉ gán được cho host, theo dạng bài để lại `h ≥ 2`. |
| Cùng subnet | Trong dạng bài có cùng prefix `/p`, AND hai địa chỉ với cùng mask. Chúng cùng subnet khi hai kết quả bằng nhau. |

**Tính nhanh bằng bước nhảy.** Với prefix ngắn hơn `/32`, chọn octet đầu tiên của mask có giá trị nhỏ hơn 255. Nếu giá trị mask ở đó là `m` thì bước nhảy `q = 256 − m`. Với octet tương ứng của IP là `a`, đầu của khối là `⌊a/q⌋ × q`, cuối là `đầu + q − 1`. Các octet đứng trước giữ nguyên. Các octet đứng sau đặt thành 0 cho đầu khối và 255 cho cuối khối. Với prefix chia đúng tại biên octet như `/24`, octet được chọn có `m = 0`, tức một khối 0–255. Prefix `/32` khớp đúng một địa chỉ.

**Ví dụ tự soạn.** Với `172.25.75.197/21`, bước nhảy ở octet thứ ba là `256 − 248 = 8`. Số 75 thuộc khoảng 72–79. Vậy mạng là `172.25.72.0`, broadcast `172.25.79.255`, dải host `172.25.72.1–172.25.79.254`. Có `2^11 = 2048` địa chỉ, dùng được 2046 host. Với cùng mask `/21`, `172.25.79.254` thuộc khối này còn `172.25.80.1` thuộc khối kế tiếp.

### 4.3.2 Phân lớp IPv4 và nhận diện private/public · Bước 6, 8

Phân lớp (**classful**) là cách xác định prefix mặc định khi đề yêu cầu dùng lớp địa chỉ. Khi đề đã cho mask hoặc prefix, dùng **mask hoặc prefix được cho** để tìm subnet thực tế. (LMS4_SUBNET tr. 5–9, sơ đồ LMS Ch4)

| Lớp | Bit đầu | Octet đầu | Mask mặc định | Bit host | Host/mạng chưa chia |
|---|---|---|---|---:|---:|
| A | `0` | 1–126 dùng theo lớp A | `/8` · `255.0.0.0` | 24 | 16.777.214 |
| B | `10` | 128–191 | `/16` · `255.255.0.0` | 16 | 65.534 |
| C | `110` | 192–223 | `/24` · `255.255.255.0` | 8 | 254 |
| D | `1110` | 224–239 | Dùng cho multicast | — | — |

- `127.0.0.0/8` dành cho **loopback**, ví dụ `127.0.0.1`. `0.0.0.0` có thể xuất hiện làm IP nguồn lúc client DHCP chưa có IP. `255.255.255.255` là **limited broadcast** trong LAN, còn broadcast của một subnet tính theo prefix của subnet đó.
- **Private IPv4** dùng trong các mạng riêng và không được định tuyến trên Internet công cộng. **Public IPv4** dùng cho định tuyến công cộng khi được cấp và quảng bá phù hợp. Các địa chỉ có mục đích đặc biệt như loopback hoặc multicast được xét theo vai trò của chúng. (T4 tr. 70–74)

| Dải private | Khoảng IP đầy đủ | Điều kiện nhận nhanh |
|---|---|---|
| `10.0.0.0/8` | `10.0.0.0–10.255.255.255` | Octet đầu bằng 10. |
| `172.16.0.0/12` | `172.16.0.0–172.31.255.255` | Octet đầu 172, octet hai 16–31. |
| `192.168.0.0/16` | `192.168.0.0–192.168.255.255` | Hai octet đầu là 192.168. |

Nhận diện private và xác định một IP có gán được cho host là hai phép kiểm liên tiếp. Chẳng hạn `172.25.79.255` thuộc dải private và là broadcast nếu subnet đang xét là `172.25.72.0/21`.

### 4.3.3 Chia đều subnet, chia tiếp và cấp phát theo nhu cầu · Bước 6–7

Chia subnet để tách mạng lớn thành các mạng nhỏ hơn và cấp địa chỉ phù hợp nhu cầu. Gọi `p₀` là prefix của khối cha. Lấy `s` bit đầu từ phần host của khối đó làm **subnet ID** thì prefix mới `p = p₀ + s` và còn `h = 32 − p` bit host. Trong cách trình bày classful của LMS, địa chỉ tách thành `network ID gốc | subnet ID | host ID`. Trong CIDR, `p₀` lấy từ khối cha đã cho nên có thể chia tiếp một subnet. (LMS4_SUBNET tr. 4, 8–14)

| Dữ kiện hoặc yêu cầu | Điều kiện cho chia subnet bằng nhau |
|---|---|
| Cần ít nhất `S` subnet | `2^s ≥ S`, tức `s ≥ ⌈log₂(S)⌉`. |
| Mỗi subnet phải đủ `H` host | `2^(32−p₀−s) − 2 ≥ H` và còn ít nhất hai bit host theo LMS. |
| Số bit mượn tối đa khi cần giữ hai bit host | `s_max = 32 − p₀ − 2`, tương ứng 22, 14 và 6 bit với mạng lớp A, B và C chưa chia. |
| Cần subnet nhỏ nhất đủ `H` host | Chọn `h` nhỏ nhất sao cho `2^h ≥ H + 2` và `h ≥ 2`, rồi lấy `p = 32 − h`. |
| Khối cha bắt đầu tại `N₀` | Mỗi khối con có `2^h` địa chỉ. Các địa chỉ mạng lần lượt là `N₀ + k × 2^h` với `k = 0, …, 2^s − 1`. |

Theo LMS, **`2^s`** tính cả subnet ID toàn 0 và toàn 1. Quy ước bài cũ loại hai subnet biên cho `2^s − 2` subnet khả dụng, chỉ áp dụng khi đề dùng chính quy ước đó. Số địa chỉ gán được cho **host** trong một subnet thông thường là `2^h − 2`. Bài yêu cầu cùng lúc số subnet và số host có thể cho nhiều mask. Tăng `s` cho nhiều subnet hơn. Giảm `s` cho nhiều host hơn trong từng subnet. (LMS4_SUBNET tr. 9–12, LMS4_SUBNET_BT tr. 8–10)

**Ví dụ tự soạn, chia đều và liệt kê đủ khối.** Mạng lớp C `192.168.56.0/24` cần ít nhất 6 subnet và 25 host mỗi subnet.

1. `2^2 = 4 < 6 ≤ 2^3 = 8` nên `s ≥ 3`. Muốn đủ 25 host cần ít nhất `h = 5` vì `2^5 − 2 = 30`. Khối gốc có 8 bit host, do đó chỉ có `s = 3`.
2. Prefix `/27`, mask `255.255.255.224`, 32 địa chỉ mỗi subnet. Theo octet cuối, tám địa chỉ mạng là `.0, .32, .64, .96, .128, .160, .192, .224`.
3. Nếu đếm từ 1, subnet thứ ba là `192.168.56.64/27`, broadcast `192.168.56.95`, host `192.168.56.65–192.168.56.94`.

**Ví dụ tự soạn, nhiều mask hợp lệ.** Với `172.22.0.0/16`, cần ít nhất 17 subnet và 400 host dùng được mỗi subnet. Điều kiện 17 subnet cho `s ≥ 5`. Điều kiện 400 host cần `h ≥ 9`, nên `s ≤ 16 − 9 = 7`. Có ba cách dùng `/21`, `/22`, `/23` cho lần lượt 32, 64, 128 subnet. Số host tương ứng trong mỗi subnet là 2046, 1022, 510.

**Ví dụ tự soạn, chia cấp tiếp.** Chia `192.168.56.64/27` thành bốn khối bằng nhau. Mượn **thêm 2 bit** từ khối `/27`, được bốn khối `/29` tại `.64, .72, .80, .88`, mỗi khối 8 địa chỉ, dùng được 6 host. Mọi khối con nằm trong `.64–.95` của khối cha.

**Ví dụ tự soạn, chia theo số host khác nhau (VLSM).** Khối `192.168.90.0/24` cần các mạng cho 100, 50 và 20 host. Xếp từ nhu cầu lớn đến nhỏ, chọn kích thước lũy thừa 2 đủ chỗ cho cả địa chỉ mạng và broadcast, rồi đặt mỗi khối tại biên phù hợp. Đây là cách áp dụng việc chia cấp tiếp của LMS. (LMS4_SUBNET tr. 12)

| Nhu cầu | Khối cấp | Broadcast | Dải host | Host tối đa |
|---:|---|---|---|---:|
| 100 | `192.168.90.0/25` | `192.168.90.127` | `192.168.90.1–192.168.90.126` | 126 |
| 50 | `192.168.90.128/26` | `192.168.90.191` | `192.168.90.129–192.168.90.190` | 62 |
| 20 | `192.168.90.192/27` | `192.168.90.223` | `192.168.90.193–192.168.90.222` | 30 |

Còn khối `192.168.90.224/27`. Kiểm bằng tổng `128 + 64 + 32 + 32 = 256` địa chỉ và kiểm từng biên để tránh chồng khối.

### 4.3.4 Cấp phát phân cấp và gộp prefix · Bước 7

Mạng nhận một **khối prefix** từ ISP hoặc hệ thống cấp phát địa chỉ. ISP có thể chia khối mình quản lý để cấp cho nhiều mạng và quảng bá một prefix tổng hợp. Trong slide, việc cấp phát toàn cầu được điều phối qua ICANN/IANA và các cơ quan đăng ký Internet khu vực (RIR). Một mạng con chuyển sang ISP khác có thể được quảng bá bằng prefix cụ thể hơn. LPM sẽ chọn tuyến đó cho IP thuộc mạng con. (T4 tr. 58, 65–69)

**Ví dụ tự soạn.** Chia `10.26.48.0/20` thành các khối `/22` được `2^(22−20) = 4` khối. Mỗi khối có `2^10 = 1024` địa chỉ. Liệt kê đủ bốn địa chỉ mạng `10.26.48.0/22`, `10.26.52.0/22`, `10.26.56.0/22`, `10.26.60.0/22`. Octet thứ ba tăng **4** mỗi khối. Khối cuối kết thúc ở `10.26.63.255`.

- **Gộp đúng một prefix** khi các khối thành phần lấp đầy toàn bộ dải của prefix đã gộp. Với `2^k` khối `/p` cùng cỡ, chúng phải liên tiếp và khối đầu phải nằm đúng biên `/(p−k)`. Bốn khối trên gộp đúng thành `10.26.48.0/20`. Riêng `10.26.52.0/22` và `10.26.56.0/22` tuy liền nhau nhưng nằm hai bên biên `/21`. Prefix chung của chúng là `10.26.48.0/20`, bao thêm hai khối còn lại.
- **Tìm prefix chung** bằng cách so bit từ trái sang cho tới bit đầu tiên khác nhau. Lấy hết các bit chung để được khối nhỏ nhất bao trùm dải. Khối này có thể bao thêm địa chỉ. Khi đề yêu cầu gộp chính xác, so lại đầu dải, cuối dải và tổng số địa chỉ.

### 4.3.5 DHCP cấp cấu hình tự động · Bước 7

Host có thể được cấu hình địa chỉ tĩnh hoặc dùng **DHCP** (Dynamic Host Configuration Protocol). Một lần cấp động thường kèm **lease**, khoảng thời gian client được dùng địa chỉ và có thể yêu cầu gia hạn. Cùng với IP, DHCP có thể cấp **subnet mask, default gateway, địa chỉ máy chủ DNS** và thông tin cấu hình khác. Gateway là IP của interface router cục bộ mà host sử dụng để đi ngoài subnet. (T4 tr. 58–64)

| Trình tự cấp mới (DORA) | Hướng | Tác dụng |
|---|---|---|
| **Discover** | Client UDP 68 → server UDP 67 | Khi mới vào LAN, client dùng nguồn `0.0.0.0`, đích broadcast `255.255.255.255` để tìm server. |
| **Offer** | Server UDP 67 → client UDP 68 | Đề xuất một địa chỉ cho client cùng lease và cấu hình. Địa chỉ đề xuất có thể nằm trong trường `yiaddr` của phản hồi. |
| **Request** | Client UDP 68 → server UDP 67 | Yêu cầu dùng địa chỉ được đề xuất và xác định server đã chọn. Lần cấp mới theo hình tr. 61, nguồn vẫn `0.0.0.0` và đích broadcast. |
| **ACK** | Server UDP 67 → client UDP 68 | Xác nhận địa chỉ và cấu hình để client đưa vào sử dụng. |

Trong ví dụ tr. 61, Offer và ACK cũng được chuyển dưới dạng broadcast IPv4. Khi client đã có địa chỉ hoặc nhớ địa chỉ thuê, trao đổi có thể đổi cách gửi và có thể bắt đầu từ Request. Ở LAN Ethernet, một DHCP Request broadcast được bọc theo thứ tự **DHCP → UDP → IPv4 → Ethernet**, với MAC đích `FF:FF:FF:FF:FF:FF` trong hình ở tr. 63. DHCP giúp máy có cấu hình trước khi bắt đầu giao tiếp IP thông thường.

*Bổ sung để đọc hình tr. 61.* Trong DHCPREQUEST chọn một Offer, client lấy địa chỉ từ `yiaddr` của Offer và ghi vào tùy chọn **Requested IP Address**. Hình đặt địa chỉ đó cạnh `yiaddr` ở dòng Request. Hình cũng đổi mã giao dịch `xid` từ 654 sang 655 ở nửa sau. Theo RFC 2131, Request chọn Offer dùng lại `xid` của Offer, mà Offer đã lấy `xid` từ Discover, để ghép đúng các thông điệp của lần cấp này. [RFC 2131 §4.3.2](https://datatracker.ietf.org/doc/html/rfc2131#section-4.3.2) · [RFC 2131 §4.4.1](https://datatracker.ietf.org/doc/html/rfc2131#section-4.4.1)

### 4.3.6 NAT và bảng dịch chiều đi, chiều về · Bước 8

**NAT** (Network Address Translation) trong ví dụ slide dùng cả địa chỉ IP và port TCP/UDP để nhiều kết nối nội bộ có thể chia sẻ một IPv4 phía Internet. Cách này còn gọi là **NAPT/PAT**. Bảng dịch lưu ánh xạ giữa cặp `(IP, port) phía LAN` và cặp `(IP, port) phía WAN` trong mô hình bài tập. IP là thông tin tầng mạng, port là thông tin tầng vận chuyển. (T4 tr. 70–74)

1. Gói **đi LAN → WAN**. NAT đổi cặp **nguồn** từ LAN sang WAN và ghi ánh xạ. Cặp đích server giữ nguyên trong ví dụ.
2. Gói **về WAN → LAN**. NAT tra bằng cặp **đích WAN** rồi đổi cặp đích về LAN. Cặp nguồn server giữ nguyên trong ví dụ.
3. Nếu hai máy nội bộ cùng dùng một port nguồn, NAT có thể cấp hai port WAN khác nhau. Một kết nối tự khởi tạo từ Internet cần có ánh xạ tương ứng, chẳng hạn ánh xạ cấu hình sẵn. Nếu thiếu ánh xạ, cặp đích WAN chưa chỉ ra host nội bộ nhận gói.

**Ví dụ tự soạn.** Hai máy nội bộ dùng port 4600. Dùng IP minh họa cho phía WAN và server.

| LAN | WAN |
|---|---|
| `192.168.15.11:4600` | `198.51.100.32:54011` |
| `192.168.15.12:4600` | `198.51.100.32:54012` |

| Gói ở đâu | Nguồn | Đích |
|---|---|---|
| A gửi, trước khi NAT | `192.168.15.11:4600` | `203.0.113.17:443` |
| A gửi, sau khi NAT | `198.51.100.32:54011` | `203.0.113.17:443` |
| Server trả lời A, trước khi NAT chiều về | `203.0.113.17:443` | `198.51.100.32:54011` |
| Server trả lời A, sau khi NAT chiều về | `203.0.113.17:443` | `192.168.15.11:4600` |

Nếu gói về có đích `198.51.100.32:54012`, bảng trỏ tới `192.168.15.12:4600`. Cách giải bài chắc nhất là ghi cả **IP và port** cho hai cột nguồn/đích ở từng thời điểm. NAT tiết kiệm IPv4 công cộng và cho phép thay cách đánh địa chỉ nội bộ độc lập với phía ngoài. Việc sửa port và phụ thuộc bảng dịch làm kết nối chủ động từ ngoài vào khó hơn và ảnh hưởng tính end-to-end. (T4 tr. 71–74)

### 4.3.7 IPv6 · Bước 9

Động lực chính của IPv6 là **không gian địa chỉ IPv4 32 bit ngày càng cạn**. IPv6 dùng **128 bit = 16 byte** cho mỗi địa chỉ. Header cơ sở có độ dài cố định **40 byte** để đơn giản hóa xử lý và có trường **Flow Label** để hỗ trợ nhận diện luồng. Header 40 byte tính cả hai địa chỉ và các trường điều khiển. (T4 tr. 77–78)

**Cấu trúc và cách viết địa chỉ** *(bổ sung cho giới hạn ôn tập, slide tr. 77–82 chỉ cho kích thước địa chỉ và định dạng gói)*.

- Chia 128 bit thành **8 nhóm, mỗi nhóm 16 bit**, viết mỗi nhóm bằng bốn chữ số hex và ngăn cách bằng dấu hai chấm. Một chữ số hex biểu diễn 4 bit. Có thể bỏ các số 0 đứng đầu từng nhóm, ví dụ `0db8` thành `db8`.
- Có thể dùng `::` ở tối đa một vị trí để thay một hoặc nhiều nhóm 0 liên tiếp. Khi bung địa chỉ, chèn đủ nhóm `0000` để tổng cộng có tám nhóm. Theo dạng chuẩn RFC 5952, viết hex chữ thường, chỉ nén dãy có ít nhất hai nhóm 0, lấy dãy dài nhất và lấy dãy xuất hiện đầu tiên nếu hòa.
- Hậu tố `/p` chỉ **p bit đầu** tạo thành prefix. Với một subnet unicast toàn cục, phần prefix có thể gồm prefix được cấp cho tổ chức và subnet ID, phần sau là interface ID. Dạng `/64` là ví dụ phổ biến cho một subnet.
- Ví dụ tự soạn `2001:0db8:1200:0034:0000:0000:0000:0007/64` viết gọn thành **`2001:db8:1200:34::7/64`**. Nếu tổ chức được cấp `2001:db8:1200::/48`, nhóm thứ tư `0034` là subnet ID trong ví dụ. Prefix subnet là `2001:db8:1200:34::/64`, nửa còn lại là 64 bit interface ID.
- IPv6 hỗ trợ **unicast** đến một interface, **multicast** đến các interface trong nhóm và **anycast** đến một interface thuộc nhóm theo lựa chọn định tuyến. IPv6 dùng multicast cho các chức năng cần gửi tới nhiều interface, với mô hình địa chỉ không có broadcast. `::1` là loopback, `::` là địa chỉ chưa xác định, `fe80::/10` nhận diện link-local và `ff00::/8` nhận diện multicast.

[RFC 4291 §2, kiến trúc và cú pháp IPv6](https://www.rfc-editor.org/rfc/rfc4291.html#section-2) · [RFC 5952 §4, dạng viết chuẩn](https://www.rfc-editor.org/rfc/rfc5952.html#section-4)

| Trường hoặc tính chất | IPv4 | IPv6 |
|---|---|---|
| Địa chỉ nguồn và đích | Mỗi địa chỉ 32 bit | Mỗi địa chỉ 128 bit |
| Độ dài header cơ sở | Tối thiểu 20 byte | Cố định 40 byte |
| Đếm số chặng còn lại | **TTL**, giảm khi router chuyển tiếp | **Hop Limit**, giảm khi router chuyển tiếp |
| Giao thức theo sau | **Protocol** chỉ giao thức trong payload | **Next Header** chỉ extension header hoặc giao thức tiếp theo |
| Độ dài | **Total Length** gồm IPv4 header và payload | **Payload Length** tính phần sau 40 byte, gồm cả extension header nếu có |
| Phân loại và nhận diện luồng | Trường dịch vụ có DS/ECN | **Traffic Class** và **Flow Label** dùng để phân loại, nhận diện luồng |
| Kiểm tra và phân mảnh | Header checksum, ID/Flags/Offset trong header IPv4 | Header cơ sở lược bỏ checksum và trường phân mảnh. Khi cần, nguồn IPv6 dùng Fragment extension header. |

Header IPv6 gồm Version (4 bit), Traffic Class (8), Flow Label (20), Payload Length (16), Next Header (8), Hop Limit (8), Source Address (128) và Destination Address (128), tổng `320 bit = 40 byte`. T4 tr. 78 viết tắt phần phân mảnh/tùy chọn. Các router trung gian IPv6 không phân mảnh gói, còn nguồn có thể dùng extension header cho phân mảnh. [RFC 8200 §3–4](https://www.rfc-editor.org/rfc/rfc8200.html#section-3)

**Tunneling qua vùng IPv4.** Nếu đường đi là `A IPv6 → X đầu tunnel → vùng IPv4 → Y cuối tunnel → B IPv6`, X đặt nguyên datagram IPv6 **A → B** vào payload của datagram IPv4 **X → Y**. Trong tunnel, các router IPv4 tra đích IPv4 là Y. Tại Y, bỏ header IPv4 ngoài rồi gửi tiếp datagram IPv6 vào mạng IPv6. (T4 tr. 79–82)

### 4.3.8 IPv4 header, MTU và phân mảnh · Bước 5

| Trường | Vai trò |
|---|---|
| Version (4 bit) | Phiên bản IP, bằng 4 ở IPv4. |
| IHL (4 bit) | Internet Header Length mã hóa độ dài header theo **từ 32 bit**. Header dài `4 × IHL` byte. IHL = 5 ứng với 20 byte, IHL = 15 ứng với 60 byte. |
| Type of Service (8 bit) | 6 bit DSCP dùng phân loại dịch vụ, 2 bit ECN dùng báo hiệu tắc nghẽn. |
| Total Length | Số byte của cả header và payload. Trường 16 bit nên tối đa 65.535 byte. |
| Identification (16), Flags (3), Fragment Offset (13) | ID giúp ghép đúng các mảnh. DF = 1 cấm phân mảnh. MF = 1 báo còn dữ liệu phía sau. Offset chỉ vị trí dữ liệu của mảnh trong payload ban đầu, theo đơn vị 8 byte. |
| TTL (8 bit) | Giảm một đơn vị qua mỗi router trong bài tính theo hop. Router loại gói khi TTL hết. |
| Protocol (8 bit) | Chỉ giao thức được mang đi, ví dụ TCP (6), UDP (17), ICMP (1). |
| Header Checksum (16 bit) | Chỉ kiểm tra header IPv4. Khi tính, đặt trường này bằng 0, cộng bù một các từ 16 bit của header rồi đảo bit kết quả. Khi router giảm TTL, checksum phải cập nhật. |
| Source/Destination IPv4, Options, Padding, Data | Hai địa chỉ 32 bit, phần tùy chọn và đệm nếu có, cuối cùng là dữ liệu có độ dài thay đổi. |

T4 tr. 49 cho vai trò các trường. Công thức đổi IHL sang byte và giới hạn trường Total Length là phần bổ sung từ đặc tả. Cách tính overhead trong slide dùng TCP header 20 byte và IPv4 header 20 byte khi không có tùy chọn, tổng là 40 byte trước dữ liệu ứng dụng. [RFC 791 §3.1](https://www.rfc-editor.org/rfc/rfc791.html#section-3.1)

**MTU** là giới hạn kích thước gói IP truyền được trên liên kết kế tiếp trong bài IP. So MTU với **Total Length**, gồm cả IPv4 header. Khi `L > MTU` và được phép phân mảnh, nguồn hoặc router có thể chia IPv4 datagram. Mỗi mảnh có header IPv4 riêng. Các mảnh được ghép tại **host đích** dựa vào thông tin gói, vị trí và ID. Với DF = 1 và gói quá MTU, router bỏ gói và có thể báo lỗi ICMP “fragmentation needed”. (T4 tr. 49–51) [RFC 1191 §4](https://www.rfc-editor.org/rfc/rfc1191.html#section-4)

**Cách tính** cho một datagram gốc với cùng độ dài header ở mọi mảnh.

1. Tính payload gốc `D = L − H` với `L` là Total Length gốc và `H` là số byte IPv4 header. Sức chứa dữ liệu trên chặng là `C = MTU − H`.
2. Khi dữ liệu còn lại vượt `C`, lấy `P = 8 × ⌊C/8⌋` byte làm payload mảnh tiếp theo. P là bội 8 lớn nhất có thể. Khi phần còn lại vừa `C`, đặt hết vào mảnh cuối. Payload cuối có thể không chia hết cho 8.
3. `Total Length mảnh = H + payload mảnh`. `Offset mảnh = (tổng byte payload đứng trước mảnh) / 8`. Mảnh đầu có offset 0. Tất cả có cùng ID gốc. MF bằng 1 ở các mảnh trước cuối và 0 ở mảnh chứa phần cuối của datagram gốc.
4. Kiểm bằng tổng payload các mảnh bằng `D`, mọi Total Length mảnh `≤ MTU`, và với hai mảnh liên tiếp theo vị trí, chênh offset nhân 8 bằng payload mảnh trước.

**Ví dụ tự soạn.** Gói `L = 3111 byte`, mỗi header `H = 20 byte`, `MTU = 1045 byte`, ID 42. `D = 3091`, `C = 1025`, `P = 1024`. Ba mảnh đầu chứa 3072 byte dữ liệu, còn 19 byte cho mảnh cuối.

| Mảnh | Payload (byte) | Total Length (byte) | Offset (đơn vị 8 byte) | ID | MF |
|---:|---:|---:|---:|---:|---:|
| 1 | 1024 | 1044 | 0 | 42 | 1 |
| 2 | 1024 | 1044 | 128 | 42 | 1 |
| 3 | 1024 | 1044 | 256 | 42 | 1 |
| 4 | 19 | 39 | 384 | 42 | 0 |

Nếu `C = 1025` và payload gốc là 2049 byte, đủ hai mảnh có payload 1024 byte và 1025 byte. Lấy cứng `⌈2049/1024⌉` sẽ đếm thừa một mảnh. Với các bài MTU cho `C` chia hết cho 8, số mảnh khi chia theo kích thước tối đa là `⌈D/P⌉`.

**Suy ngược từ offset.** Offset của mảnh 3 là 274 cho biết **tổng** dữ liệu đứng trước mảnh 3 là `274 × 8 = 2192 byte`. Nếu hai mảnh trước có payload bằng nhau, mỗi mảnh có 1096 byte. Nếu header mỗi mảnh là 20 byte và đề nói mảnh đầu dài đúng MTU, MTU là **1116 byte**. Nếu chỉ biết 1096 là payload tối đa sau làm tròn xuống bội 8, thì `1116 ≤ MTU ≤ 1123 byte`. Thiếu điều kiện hai mảnh đầu bằng nhau thì chỉ xác định được tổng payload đứng trước.

## 4.4 Thuật toán định tuyến · Bước 10–13

### 4.4.1 Mô hình đồ thị và chi phí · Bước 10

Mô hình mạng là đồ thị `G = (V, E)`, trong đó router là nút, liên kết là cạnh. `c(x,y)` là chi phí của liên kết từ `x` tới `y`, bằng `∞` khi thiếu liên kết trực tiếp. Chi phí một đường bằng **tổng chi phí các cạnh** trên đường. Chi phí có thể dùng số hop hoặc do quản trị viên đặt theo tiêu chí như băng thông hay độ trễ. Định tuyến tĩnh thay đổi ít. Định tuyến động cập nhật định kỳ hoặc khi mạng thay đổi. (T4 tr. 83–90)

### 4.4.2 Link-State và Dijkstra · Bước 10

Trong **Link-State (LS)**, router quảng bá các liên kết và chi phí mà nó biết trực tiếp (**link-state broadcast**). Sau khi thông tin được flood và đồng bộ trong phạm vi định tuyến, mỗi router có bản đồ topology và chạy **Dijkstra** từ chính nó. Đầu ra là đường chi phí thấp nhất tới các đích, dùng để dựng cây đường đi và bảng chuyển tiếp. (T4 tr. 91–95)

Cho chi phí cạnh không âm và nguồn `s`. `N′` là tập nút đã chốt chi phí ngắn nhất. `D(v)` là chi phí tốt nhất hiện biết từ `s` đến `v`. `p(v)` là nút đứng ngay trước `v` trên đường tương ứng.

1. Khởi tạo `N′ = {s}`, `D(s) = 0`. Với láng giềng `v` của `s`, đặt `D(v) = c(s,v)`, `p(v) = s`. Các nút khác có `D(v) = ∞`.
2. Chọn `w` có `D(w)` nhỏ nhất ngoài `N′`, đưa `w` vào `N′`. Nếu hai nút có cùng chi phí và đề chưa quy định, chọn theo một thứ tự nhất quán, ví dụ theo chữ cái.
3. Với láng giềng `v` của `w` còn ngoài `N′`, tính `D(v) ← min(D(v), D(w) + c(w,v))`. Nếu chi phí giảm, đặt `p(v) = w`. Nếu hai đường cùng chi phí, có thể giữ predecessor cũ.
4. Lặp tới khi đã chốt mọi nút tới được. Truy từ đích ngược theo `p(v)` rồi đảo thứ tự để được đường đi. **Next hop** là nút đầu tiên sau nguồn trên đường đó. Với nút không tới được, chi phí vẫn là `∞` và không có next hop.

**Ví dụ tự soạn.** Các cạnh hai chiều có trọng số `AB=3, AC=2, AD=9, BC=2, BD=3, BE=8, CD=6, DE=2`. Tìm tuyến từ A. Ký hiệu `8,C` là chi phí 8 và predecessor C, dấu “—” là nút đã chốt.

| Vòng | `N′` | B | C | D | E |
|---:|---|---|---|---|---|
| 0 | A | 3,A | 2,A | 9,A | ∞ |
| 1 | A,C | 3,A | — | 8,C | ∞ |
| 2 | A,C,B | — | — | 6,B | 11,B |
| 3 | A,C,B,D | — | — | — | 8,D |
| 4 | A,C,B,D,E | — | — | — | — |

Ở vòng 2, tới D qua B có giá `3 + 3 = 6`, tốt hơn đường qua C giá 8. Ở vòng 3, tới E qua D có giá `6 + 2 = 8`. Cây ngắn nhất từ A gồm `A–B, A–C, B–D, D–E`.

| Đích | Đường chi phí thấp nhất | Chi phí | Next hop từ A |
|---|---|---:|---|
| B | A → B | 3 | B |
| C | A → C | 2 | C |
| D | A → B → D | 6 | B |
| E | A → B → D → E | 8 | B |

Với `n` nút, cách quét tuyến tính để chọn `w` mỗi vòng có độ phức tạp `O(n²)`. Dùng hàng đợi ưu tiên có thể đạt `O(n log n)` trên đồ thị thưa có `O(n)` cạnh. T4 tr. 96 nêu ví dụ chi phí phát thông tin trạng thái liên kết tổng `O(n²)` khi mỗi bản quảng bá được lan qua `O(n)` lần truyền. Nếu chi phí thay đổi theo lưu lượng, việc đồng loạt chọn đường ít tải hơn có thể làm lưu lượng chuyển qua lại và tạo dao động. Bảng tại T4 tr. 94 in lặp đích `x`. Dòng dư ứng với `z` theo cây đường đi trên cùng trang. (T4 tr. 93–97)

### 4.4.3 Distance Vector và Bellman–Ford · Bước 11

Trong **Distance Vector (DV)**, router `x` biết chi phí trực tiếp đến các láng giềng và ước lượng họ gửi về từng đích. Một vector là bảng chi phí từ một router tới tất cả các đích. Dùng thông tin này để tính với từng đích `y`. (T4 tr. 98–101)

```text
Dₓ(y) = min trên v là láng giềng của x { c(x,v) + Dᵥ(y) }
Dₓ(x) = 0
```

`c(x,v)` là chi phí đi **một cạnh** tới hàng xóm `v`. `Dᵥ(y)` là chi phí từ `v` tới đích `y` theo vector vừa biết. Lấy hàng xóm cho giá nhỏ nhất làm next hop. Khi nhận vector mới hoặc khi chi phí một liên kết cục bộ đổi, router tính lại. Nếu vector của nó thay đổi, router có thể báo cho láng giềng. Trong mô hình tổng quát, các cập nhật đến không đồng bộ. Đề bài cho cập nhật đồng bộ thường yêu cầu dùng các bảng ở **vòng trước** để tính vòng hiện tại.

**Ví dụ tự soạn theo vòng đồng bộ.** Mạng có cạnh hai chiều `AB=2, AC=7, BC=1, CD=3`. Vector ban đầu gồm 0 với chính mình, chi phí cạnh trực tiếp với láng giềng và `∞` với đích còn lại.

| Vòng | Vector của A theo thứ tự A,B,C,D | A tính chi phí tới D |
|---:|---|---|
| 0 | `(0, 2, 7, ∞)` | A chưa biết đường tới D từ các vector của láng giềng. |
| 1 | `(0, 2, 3, 10)` | Qua B: `2 + ∞`. Qua C: `7 + 3 = 10`. C là next hop tạm thời. |
| 2 | `(0, 2, 3, 6)` | Vòng 1, B đã học `D_B(D) = 1 + 3 = 4` qua C. A chọn `2 + 4 = 6` qua B. |

Đường sau khi hội tụ trong ví dụ là A → B → C → D với tổng chi phí 6. Con số B báo đã gồm các cạnh B–C và C–D. A chỉ cộng cạnh A–B một lần.

**Chi phí tăng và count-to-infinity.** Giả sử `X—A—B` có mỗi cạnh chi phí 1. Ban đầu A đến X với giá 1, B đến X qua A với giá 2. Khi A mất liên kết tới X và vẫn còn thông tin cũ “B đến X giá 2”, A có thể tưởng đi qua B giá 3. B học giá mới từ A nên tính 4, A có thể tính 5, cứ thế tăng trong khi các gói lặp giữa A và B. Đây là tình huống “tin xấu lan chậm”. **Poison reverse** báo chi phí vô hạn ngược về hàng xóm đang làm next hop tới đích, hữu ích để ngăn vòng lặp hai nút. Các vòng lặp nhiều nút có thể cần cơ chế khác. (T4 tr. 102–118, 128)

| So sánh | Link-State | Distance Vector |
|---|---|---|
| Router dùng thông tin gì? | Topology và chi phí liên kết trong phạm vi LS | Giá cạnh đến láng giềng và các vector họ báo |
| Thông tin trao đổi đến đâu? | Flood trạng thái liên kết trong phạm vi | Gửi vector tới láng giềng, thông tin lan dần qua các vòng |
| Phép tính | Dijkstra từ nguồn tới các đích | Bellman–Ford qua các láng giềng cho từng đích |
| Khi mạng đổi | Flood thay đổi rồi tính lại, có thể dao động nếu metric phụ thuộc tải | Thời gian hội tụ thay đổi, có thể lặp tuyến và đếm đến vô cùng |

Trong ví dụ T4 tr. 99, hình và công thức dùng các láng giềng `v, x, w` của `u`. Chữ `s` trong câu dẫn không có trong đồ thị.

### 4.4.4 AS, RIP, OSPF và nhận diện BGP · Bước 12–13

Internet chia thành các **Autonomous System (AS)**. Mỗi AS do một tổ chức quản lý, nên có thể tính tuyến nội miền theo mục tiêu của mình. Router biên AS vừa biết cách đi trong AS vừa kết nối sang AS khác. Đích ngoài AS cần thông tin về AS hoặc cổng ra có thể tiếp cận đích, rồi dùng định tuyến nội miền để tới cổng ra đó. (T4 tr. 120–124)

| Giao thức | Vai trò | Đặc điểm cần phân biệt |
|---|---|---|
| **RIP** (Routing Information Protocol) | Nội AS | Distance Vector, metric là số hop. |
| **OSPF** (Open Shortest Path First) | Nội AS | Link-State, chạy Dijkstra trên chi phí tích lũy. |
| **BGP** (Border Gateway Protocol) | Giữa các AS | Quảng bá khả năng tiếp cận các prefix. Việc chọn tuyến chịu chính sách giữa các tổ chức. |

- **RIP.** Chi phí thêm 1 cho một hop. T4 tr. 125 dùng 1 hop cho subnet gắn trực tiếp. Router gửi quảng bá định kỳ khoảng **30 giây**, mỗi thông điệp tối đa 25 mục tuyến trong mô hình slide. Sau **180 giây** thiếu cập nhật, tuyến liên quan có thể hết hạn. Giá trị tới được tối đa là **15 hop**, **16** biểu diễn vô hạn. Poison reverse hỗ trợ xử lý vòng lặp hai nút.
- **Tính bảng RIP.** Trong mô hình mỗi chặng giá 1, chi phí đi qua router vừa quảng bá là `min(16, metric quảng bá + 1)`. Router có thể đổi next hop khi nhận được đường tốt hơn. Nếu quảng bá đến từ chính next hop hiện tại, cập nhật chi phí qua next hop đó kể cả khi tăng. Ví dụ T4 tr. 126–127, D biết tới z qua B giá 7, A báo 4 nên đường D → A → z giá `1 + 4 = 5`. D đổi next hop sang A. RIP chạy trên UDP port 520 (bổ sung). [RFC 2453 §3.6](https://datatracker.ietf.org/doc/html/rfc2453#section-3.6) · [RFC 2453 §3.9.2](https://datatracker.ietf.org/doc/html/rfc2453#section-3.9.2)
- **OSPF.** Gói OSPF được mang trực tiếp trong IP. Các chi phí cấu hình trên link có thể phản ánh tiêu chí như băng thông hoặc độ trễ. Router flood quảng bá trạng thái liên kết rồi tự tính đường. OSPF hỗ trợ xác thực. Mô hình phân cấp có **area** và **backbone**, tăng khả năng mở rộng nhờ giới hạn phạm vi flood. Router biên khu vực (ABR) nối area với đường trục và quảng bá thông tin đến các khu vực khác. Router biên AS làm nhiệm vụ kết nối với mạng định tuyến bên ngoài. (T4 tr. 129–130)
- **BGP.** Nhớ tên, vai trò liên miền và chữ **chính sách**. Nội AS, các router cùng một miền quản trị có thể ưu tiên hiệu suất. Giữa các AS, mỗi bên quyết định mạng nào được quảng bá hoặc cho lưu lượng đi qua theo chính sách của mình. (T4 tr. 131–133)

## 4.5 ICMP, ping và traceroute · Bước 9

**ICMP** (Internet Control Message Protocol) mang thông tin điều khiển tầng mạng, ví dụ báo đích không tới được, TTL hết hạn và trao đổi Echo. ICMPv4 là **payload của IP datagram** (IPv4 Protocol = 1). Một thông báo ICMP có Type/Code. Trong khuôn dạng báo lỗi IPv4 cổ điển, thông báo chép header IP gốc và 8 byte đầu của **dữ liệu** gói gây lỗi. Dòng tr. 75 mô tả gọn đoạn trích đó. [RFC 792](https://www.rfc-editor.org/rfc/rfc792.html)

| Type/Code | Ý nghĩa | Tình huống cần nhớ |
|---|---|---|
| **8/0** | Echo Request | Ping yêu cầu phản hồi. |
| **0/0** | Echo Reply | Đích phản hồi ping. |
| **11/0** | Time Exceeded | IPv4 datagram hết TTL tại router đang chuyển tiếp. |
| **3/3** | Destination Unreachable, Port Unreachable | Trong traceroute UDP, gói tới đích nhưng port UDP không mở. |
| 3/0, 3/1, 3/2 | Network, Host, Protocol Unreachable | Phân biệt qua phần Code của Type 3. |
| 3/4 | Fragmentation needed | Gói IPv4 quá MTU cho chặng sau và được đặt DF. |

Các mã bổ sung trong T4 tr. 75 gồm 3/6 và 3/7 (network/host unknown), 9/0 và 10/0 (quảng bá và tìm router), 12/0 (lỗi header). Source Quench (4/0) được ghi là cơ chế cũ không dùng.

- **Ping** gửi Echo Request và đo **RTT** khi nhận Echo Reply. Nếu hết thời gian chờ, nguồn chưa nhận phản hồi Echo cho probe đó.
- **Traceroute kiểu UDP trong T4.** Nguồn gửi probe tới đích với TTL 1, 2, 3… Tại router làm TTL giảm về 0, router bỏ gói và gửi ICMP 11/0. Nguồn ghi địa chỉ trả lời và RTT. Khi probe tới host đích ở một port UDP không mở, đích trả **3/3** và nguồn dừng. Slide minh họa ba probe cho mỗi mức TTL. (T4 tr. 75–76)

**Ví dụ tự soạn.** Trên đường `A → R1 → R2 → R3 → B`, probe TTL 2 hết ở **R2**. TTL 3 hết ở R3. TTL tối thiểu tới B là **4**, vì có ba router chuyển tiếp, mỗi router giảm một đơn vị. RTT quan sát ở mức TTL 2 là thời gian khứ hồi từ A đến nơi phát ICMP và ngược về A.

## Công thức và thao tác tra nhanh

| Dạng bài | Phép tính hoặc quy tắc |
|---|---|
| Prefix `/p`, mask, network | `h = 32 − p`. Mask có `p` bit 1 từ trái. `N = IP AND mask`. |
| Broadcast và host IPv4 | `B = N + 2^h − 1`. Dải host `N+1…B−1`, `2^h − 2` host nếu `h ≥ 2` trong bài subnet thông thường. |
| Bước nhảy thập phân | `q = 256 − m` với `m` là octet mask tại vị trí cắt. Đầu khối ở octet đó là `⌊a/q⌋ × q`. |
| Chia subnet đều | Mượn `s` bit từ khối cha `/p₀` cho `2^s` khối `/(p₀+s)`. Kiểm đồng thời `2^s ≥ S` và `2^(32−p₀−s) − 2 ≥ H` theo LMS. |
| Chọn subnet đủ host, chia VLSM | Chọn `h ≥ 2` nhỏ nhất thỏa `2^h ≥ H+2`, prefix `/(32−h)`. Khi đặt nhiều khối, kiểm biên và phần địa chỉ còn lại. |
| Gộp CIDR và LPM | Khối gộp phải đúng biên, các khối con lấp kín dải nếu đề yêu cầu gộp đúng. Khi tra bảng chọn prefix **dài nhất trong các dòng khớp**. |
| Header và payload IPv4 | Nếu đề cho giá trị IHL, header `H = 4 × IHL` byte. Payload `D = Total Length − H`. |
| Phân mảnh IPv4 | Payload tối đa của mảnh chưa cuối `P = 8⌊(MTU−H)/8⌋` byte. `Lengthᵢ = H + payloadᵢ`. `Offsetᵢ = (tổng payload các mảnh trước)/8`. |
| Suy từ offset | Vị trí dữ liệu bằng `8 × offset` byte. Chỉ lấy `MTU = H + payload` khi giả thiết mảnh đó lấp đầy MTU. |
| Định tuyến LS | `D(v) ← min(D(v), D(w) + c(w,v))`, với `w` vừa chốt. Cập nhật predecessor khi chi phí giảm. |
| Định tuyến DV | `Dₓ(y) ← minᵥ[c(x,v) + Dᵥ(y)]` với `v` là hàng xóm. |
| Traceroute UDP | Qua `k` router thì TTL tối thiểu tới host đích là `k+1` trong mô hình slide. Hết TTL trả 11/0, tới port UDP đóng trả 3/3. |

### Các điểm cần đối chiếu khi giải

| Nếu đề hỏi… | Kiểm trước khi chọn đáp án |
|---|---|
| Đơn vị dữ liệu hoặc tầng | Segment ở Transport, datagram ở Network, frame ở Link. |
| Dải IPv4 và số mạng con | Prefix được cho, classful mặc định, subnet ID và host ID là bốn dữ kiện khác nhau. Tách số subnet, tổng địa chỉ và số địa chỉ gán được cho host. |
| Đếm subnet hoặc liệt kê khối CIDR | Xét cả liên kết router–router được gán mạng riêng. Kết quả phải có đủ `2^s` khối sau khi chia đều và đúng biên. |
| DHCP hoặc NAT | DHCP cấp thông số cho host. Gói NAT đi sửa nguồn, gói về sửa đích, ghi đủ IP và port mỗi phía. |
| IPv4 và IPv6 | So kích thước **địa chỉ** 32/128 bit riêng với kích thước **header** 20–60/40 byte cơ sở. |
| Một dòng trong bảng định tuyến | LPM xét prefix dài nhất đã khớp. Trong Dijkstra kiểm lại cạnh đầu của đường từ nguồn để lấy next hop. |
| LS, DV hay giao thức triển khai | LS flood trạng thái liên kết và chạy Dijkstra. DV trao đổi bảng với láng giềng và dùng Bellman–Ford. OSPF dùng LS, RIP dùng DV. |
| ICMP mang trong gì | IP datagram mang ICMP trực tiếp. Traceroute trong slide phát UDP probe và nhận báo lỗi ICMP. |

## Đọc thêm theo slide · Các bước có dấu *

### Mạch ảo và datagram · Bước 2*

Mạng **virtual circuit (VC)** thiết lập đường đi trước, truyền dữ liệu rồi giải phóng kết nối. Router duy trì trạng thái theo VC. Bảng VC ánh xạ `(cổng vào, số VC vào) → (cổng ra, số VC ra)`. Số hiệu VC có thể đổi ở từng chặng và tài nguyên có thể được cấp cho VC nếu kiến trúc hỗ trợ. Với mạng **datagram** như IP, router căn cứ header và bảng để xử lý từng gói. Các gói cùng nguồn–đích có thể đi khác đường khi thông tin chuyển tiếp đổi. (T4 tr. 13–21)

### Switching fabric, bộ đệm và lập lịch · Bước 4*

- **Memory** chuyển gói qua bộ nhớ, tốc độ chịu băng thông truy cập bộ nhớ. **Bus** dùng đường chia sẻ và chịu tranh chấp bus. **Interconnection network** (crossbar/Clos) cho phép chuyển song song khi đường nội bộ và cổng ra còn khả năng phục vụ. Với `N` cổng vào mỗi cổng tốc độ `R`, mục tiêu lý tưởng của slide là công suất chuyển nội bộ `N × R`. (T4 tr. 31–36)
- **Hàng đợi đầu vào** xuất hiện khi fabric hoặc cổng ra không xử lý kịp. **HOL blocking** xảy ra khi gói ở đầu hàng đợi chiếm chỗ và chặn gói sau dù gói sau cần một cổng ra khác còn rảnh. **Hàng đợi đầu ra** xuất hiện khi gói từ fabric tới nhanh hơn tốc độ của liên kết ra. Hàng đợi tạo trễ và có thể mất gói khi đầy. Tail drop bỏ gói mới đến lúc hết chỗ. (T4 tr. 37–41)
- Hai quy tắc ước lượng buffer trong T4 tr. 40 là `B ≈ RTT × C` và `B ≈ (RTT × C)/√N` cho mô hình nhiều luồng. Dùng RTT theo giây, tốc độ liên kết `C` theo bit/giây, `N` là số luồng, kết quả `B` theo bit. Chẳng hạn RTT `0,25 s`, `C = 10 Gbit/s` cho `2,5 Gbit` theo quy tắc đầu. Đây là các quy tắc ước lượng theo giả thiết của slide.
- **FIFO/FCFS** phục vụ gói theo thứ tự đến. **Priority** chọn hàng đợi có ưu tiên cao nhất còn gói khi cổng sẵn sàng. **Round Robin** phục vụ lần lượt các lớp có gói. **WFQ** phân tỉ phần dịch vụ `wᵢ/Σⱼwⱼ` cho lớp `i` theo trọng số của các lớp có dữ liệu chờ. Nhân tỉ phần với tốc độ liên kết để ra tốc độ phục vụ theo mô hình chia băng thông. (T4 tr. 42–45)

### BGP chi tiết · Phần đọc thêm của bước 13

- **eBGP** trao đổi khả năng tiếp cận giữa các AS, **iBGP** phân phối thông tin BGP trong một AS. Router cổng có thể tham gia cả hai. Việc lựa chọn và quảng bá tuyến giữa các mạng còn phụ thuộc chính sách của nhà quản trị. (T4 tr. 131–133)

### SDN và OpenFlow · Bước 14*

- SDN gồm **thiết bị data plane**, **controller** và **ứng dụng điều khiển**. Controller có thể dùng trạng thái mạng để cài mục **match/action** vào bảng luồng tại thiết bị. T4 phân biệt OpenFlow là giao thức trao đổi với thiết bị và API cấp cao mà ứng dụng điều khiển sử dụng. Controller hỏi tính năng hoặc sửa bảng luồng, dùng `Packet-Out` để yêu cầu phát gói. Thiết bị gửi `Packet-In`, báo đổi trạng thái cổng hoặc báo mục luồng đã bị loại. Slide cũng giới thiệu ODL và ONOS. (T4 tr. 134–155)

### Quản lý mạng · Bước 15*

**Manager** giám sát và cấu hình thiết bị được quản lý thông qua **agent**. **SNMP** có cơ chế hỏi–đáp và thông báo trap chủ động từ agent. **MIB** tổ chức các đối tượng dữ liệu quản lý, SMI mô tả dữ liệu. **NETCONF** truy xuất hoặc chỉnh cấu hình bằng RPC mã hóa XML trong phiên làm việc có phản hồi. **YANG** là ngôn ngữ mô hình hóa cấu trúc và ràng buộc dữ liệu mà thiết bị và công cụ quản lý dùng. (T4 tr. 156–165)

### Định tuyến broadcast và multicast · Bước 16*

**Broadcast routing** chuyển gói tới mọi nút trong phạm vi. Flooding có thể tạo bản sao dư. Controlled flooding theo dõi gói đã xử lý. **RPF** chỉ chuyển tiếp bản sao tới trên cổng theo đường ngược về nguồn mà router dùng. Dùng spanning tree cũng có thể loại đường dư bằng cách chuyển tiếp dọc cây. **Multicast routing** xây cây nối các router có thành viên nhóm. Cây theo nguồn có thể dùng đường ngắn nhất hoặc cây đường ngược. Cây chia sẻ dùng chung cho cả nhóm, với các hướng như cây Steiner hoặc cây dựa vào nút trung tâm trong slide. (T4 tr. 166–170)

## Nguồn tra theo trang

- **T4**. Tổng quan tr. 5–12, router tr. 23–30, IP tr. 47–82, LS/DV tr. 83–118, RIP/OSPF/BGP tr. 119–133. [Slide Chương 4](<../../../Lý thuyết/Chương 4 - Tầng Network.pdf>)
- **LMS4_SUBNET** tr. 4–14. Mask, cấu trúc network/subnet/host, mượn bit và chia tiếp. [Slide chia mạng con](<../../../Lý thuyết/LMS/IT005 - Chương 4 - Chia mạng con (sx).pdf>)
- **LMS4_SUBNET_BT** tr. 4–12. Ví dụ lớp C/B và bài tập mask, địa chỉ mạng, broadcast. [Ví dụ và bài tập chia mạng con](<../../../Lý thuyết/LMS/IT005 - Chương 4 - Ví dụ và bài tập Chia mạng con (sx).pdf>)
- **Phạm vi và điểm cần củng cố**. [Sơ đồ ôn tập Chương 4](<../../../Lý thuyết/LMS/Chương 4 - Sơ đồ ôn tập.png>) · [Hồ sơ cuối kỳ](../../../memory/nguon-va-pham-vi-cuoi-ky.md) · [Nhật ký Chương 4](../../../memory/chuong-4.md)
