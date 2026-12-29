# malicefloor-lab

Kiểm chứng số học chính xác (exact rational arithmetic) các con số trong
abstract của bài **"The Malice Floor: Robots Do Not Need to Be Cheaper
Than You"** (Yixi Liu, Haoyu Gao, arXiv:2612.44159, nộp 28/12/2026).

> Phạm vi: chỉ đọc abstract chính thức trên arXiv. Repo này **không**
> tái lập mô hình gốc; mọi con số suy ra đều ghi rõ là suy ra (derived)
> hoặc mô hình đồ chơi (toy). Abstract không nêu số liệu từng nhóm
> trong 9 nhóm việc, giá trị M_min từng nhóm, hay phân phối usable share.

## Ý tưởng của bài

Mô hình tự động hoá chuẩn so giá máy với lương công bố, nhưng output
người được chứng nhận còn gánh tổn thất đối kháng không bị phát hiện và
chi phí kiểm chứng thường trực. Bài formalize **Malice Floor**
(M_min > 0): cận dưới dương chặt của chi phí đơn vị hiệu dụng của lao
động người, do worker tự lợi "gaming" và hoá đơn kiểm tra dai dẳng.
Ở lương dương cố định, các chi phí ngoài lương cộng thêm một phần tau
vào payroll và đẩy parity thay thế sớm hơn log2(1+tau) lần giảm nửa giá
máy (khi giá máy giảm hàm mũ). Khi lương và thiết kế giám sát cùng điều
chỉnh, Malice Floor là infimum trên mọi hợp đồng khả thi — dưới mức đó,
ngay cả lao động không lương cũng đắt hơn tự động hoá. Hoá đơn review
người định kỳ M_R = q_R · u_R làm thay thế chững lại khi M_R ≥ M_min.

## Phát hiện kiểm chứng được

- **Ngưỡng 22,22% là đúng 2/9.** Lương 2 USD/giờ ở 200 task/giờ =
  đúng 1 cent/task (18 giây/task). Sàng lọc 1 giây ở 8 USD/giờ =
  1/450 USD ≈ 0,2222 cent/task. Tỉ lệ sàng lọc/lương = 2/9 ≈ 22,22%
  payroll — và đó cũng chính là ngưỡng usable share: chi phí sàng lọc
  trên mỗi task dùng được, (1/450)/u, vượt lương danh nghĩa 1 cent khi
  u < 2/9. Hai cách đọc của cùng một phân số.
- **Ngay cả khi 100% output dùng được**, sàng lọc đã cộng tau = 2/9 vào
  payroll: chi phí hiệu dụng 11/9 ≈ 1,222x lương danh nghĩa, parity
  sớm hơn log2(11/9) ≈ 0,290 lần giảm nửa giá máy.
- **Usable share là đòn bẩy chính:** u = 1/2 cho hệ số 22/9 ≈ 2,444x
  (parity sớm 1,290 lần giảm nửa); u = 2/9 cho 11/2 = 5,5x (2,459 lần);
  u = 1/10 cho 110/9 ≈ 12,22x (3,611 lần).
- **Sàng lọc chỉ đáng khi nâng usable share tương đối hơn 11/9**
  (+22,22%): chi phí/task dùng được có sàng lọc là (11/900)/u1, không
  sàng lọc là (1/100)/u0. Sàng lọc mà không cải thiện chất lượng đủ
  mức thì tự nó là Malice Floor cộng thêm.
- **Sàn lao động không lương (đồ chơi):** lương = 0 nhưng sàng lọc vẫn
  tốn (1/450)/u mỗi task dùng được; u = 1/2 cho sàn 0,444 cent/task —
  máy rẻ hơn mức này thắng cả lao động miễn phí theo giao thức này.
- **Ngưỡng nhạy theo tỉ lệ lương:** lương worker gấp đôi (4 USD/giờ)
  hạ ngưỡng xuống 1/9 ≈ 11,11%; lương screener gấp đôi (16 USD/giờ)
  nâng ngưỡng lên 4/9 ≈ 44,44%. Ngưỡng chỉ phụ thuộc tỉ lệ hai lương,
  tốc độ task và thời gian sàng lọc — không phụ thuộc mức lương tuyệt đối.
- **Voting đồ chơi:** nếu biên chính xác eps ~ wage^alpha gần đoán ngẫu
  nhiên, Hoeffding cần n ~ eps^-2 voter nên tổng chi phí voting ~
  wage^(1-2alpha): triệt tiêu khi alpha < 1/2, phẳng tại alpha = 1/2,
  bùng nổ khi alpha > 1/2. Đây là dạng định lượng của điều kiện bài nêu.
- **Chững thay thế:** với M_min bằng chi phí sàng lọc 1/450 USD, hoá đơn
  review chạm sàn ở q_R = 2/9 nếu đơn giá review 1 cent, q_R = 1/9 nếu
  2 cent, q_R = 2/45 ≈ 4,44% nếu 5 cent.

## Chạy

```bash
python3 -m unittest discover -s tests -v
python3 benchmarks/run_benchmarks.py
```

Thư viện chuẩn thuần (fractions, math), không dependency ngoài.

## English summary

Exact-arithmetic census of the Malice Floor abstract (arXiv:2612.44159).
The printed 22.22% usable-share threshold is exactly 2/9: 1s screening
at USD 8/hr costs 1/450 USD per task against a 1-cent nominal wage
(USD 2/hr, 200 tasks/hr). Even at 100% usable output, screening adds a
2/9 payroll wedge (11/9x effective cost, parity 0.290 halvings earlier);
at 50% usable share the multiplier is 22/9. Screening only pays if it
raises usable share by more than 11/9 relative. Abstract-only scope; no
reproduction of the original model.

## Giấy phép

MIT — xem LICENSE.
