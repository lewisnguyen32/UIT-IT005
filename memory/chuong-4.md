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
