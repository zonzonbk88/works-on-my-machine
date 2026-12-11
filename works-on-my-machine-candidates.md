# works-on-my-machine — candidates (THUẬT TOÁN VIẾT BÀI V2.1)

Bounty: "It Works on My Machine: One Line Excuse"
Slug: u-jackxyz72-it-works-on-my-machine-one-line-excuse-8b04a016
Pot $2 top 3, free, hạn 05:45 +07 13/12/2026, R1 cutoff 00:27 +07 12/12/2026.
Gate: ONE line, tối đa 200 ký tự — câu excuse ngay sau "it works on my machine"
khi nó rõ ràng không chạy ở nơi khác.
Tiêu chí giám khảo (đấu cặp): humour, specificity, relatability.
Brief nhấn: specific confession thắng generic — nêu đúng thứ khác biệt, đúng
giờ nó hỏng, đúng người đang xem. Playbook đã đọc trước khi viết
(~/workspace/makefun/winners-playbook.md).

## Bước 1 — 10 phương án, mỗi phương án một chiêu khác nhau

- **A1** (số đo cụ thể lạ — đúng 1 user, chưa từng click 2 lần):
  "It works on my machine, where the database has exactly one user, me, and he has never clicked Submit twice." (107 ký tự)
- **A2** (tự tham chiếu — error message cũng hardcode localhost):
  "It works on my machine — I hardcoded localhost into the error message too, so even the crash insists it is home." (112 ký tự)
- **A3** (đảo ngược ở cụm cuối — bê cả máy tới văn phòng khách):
  "It works on my machine, which is why I carried my machine to the client's office and plugged it into their projector." (117 ký tự)
- **A4** (deadpan nghĩa đen — hai laptop khác nhau):
  "It works on my machine. The machine is this laptop. The demo is on that laptop. These are different laptops." (108 ký tự)
- **A5** (thú tội góc thứ nhất — comment test lúc 2:14 a.m., commit "final fix"):
  "It works on my machine because I commented out the failing test at 2:14 a.m. and named the commit 'final fix'." (110 ký tự)
- **A6** (mảnh đối thoại — nói với CEO đang xem nó hỏng trên máy bà):
  "'It works on my machine,' I told the CEO, who was watching it not work on hers." (79 ký tự)
- **A7** (phóng đại vô lý nhưng chi tiết thật — một khách trả tiền duy nhất):
  "It works on my machine, provided it is never restarted, updated, moved, or looked at by our one paying customer." (112 ký tự)
- **A8** (format lạ — dòng log, hỏng đúng giây demo bắt đầu):
  "[09:41:07] INFO works on my machine; [09:41:08] ERROR demo started, investors present" (85 ký tự)
- **A9** (env var không ai document — DEMO_MODE=please-dont-crash):
  "It works on my machine, where TZ=UTC, LANG=C, and DEMO_MODE=please-dont-crash live in a file only I have." (105 ký tự)
- **A10** (timezone cụ thể lạ — chỉ hỏng Chủ nhật thứ hai của tháng 3, ngày DST):
  "It works on my machine every day except the second Sunday in March, which is when the investors booked the demo." (112 ký tự)

## Bước 2 — Đấu cặp pairwise (humour / specificity / relatability)

Bảng W/L: hàng = phương án, cột = đối thủ, W = hàng thắng cột.

|     | A1 | A2 | A3 | A4 | A5 | A6 | A7 | A8 | A9 | A10 | Thắng |
|-----|----|----|----|----|----|----|----|----|----|-----|-------|
| A1  | —  | W  | W  | L  | L  | L  | L  | W  | W  | L   | 4     |
| A2  | L  | —  | L  | L  | L  | L  | L  | L  | L  | L   | 0     |
| A3  | L  | W  | —  | L  | L  | L  | L  | L  | L  | L   | 1     |
| A4  | W  | W  | W  | —  | L  | L  | W  | W  | W  | W   | 7     |
| A5  | W  | W  | W  | W  | —  | W  | W  | W  | W  | W   | 9     |
| A6  | W  | W  | W  | W  | L  | —  | W  | W  | W  | W   | 8     |
| A7  | W  | W  | W  | L  | L  | L  | —  | W  | W  | W   | 6     |
| A8  | L  | W  | W  | L  | L  | L  | L  | —  | L  | L   | 2     |
| A9  | L  | W  | W  | L  | L  | L  | L  | W  | —  | L   | 3     |
| A10 | W  | W  | W  | L  | L  | L  | L  | W  | W  | —   | 5     |

Lý do các cặp quyết định:
- A5 thắng tất cả: đúng mẫu brief "specific confession" — thú tội cụ thể
  (comment test), giờ cụ thể (2:14 a.m.), twist cuối ("final fix" — ai cũng
  từng commit vậy). Relatability cao nhất, specificity cao nhất.
- A6 hạng 2: ngắn, đúng "người đang xem" (CEO), twist ở từ cuối "hers";
  thua A5 vì cảnh CEO-hỏng-máy gần motif phổ thông hơn lời thú tội.
- A4 hạng 3: deadpan nhịp 4 câu ngắn rất sắc, nhưng specificity thấp hơn
  (không giờ, không người, không thứ khác biệt cụ thể).
- A10 thắng A1 (bất ngờ): "second Sunday in March" là chi tiết timezone lạ
  đúng brief, hơn chi tiết click-2-lần đã hơi quen.
- A8 thắng A3 (bất ngờ): format log + hỏng sau đúng 1 giây gọn hơn câu bê
  máy dài 117 ký tự, twist loãng.
- A2 thua hết: tự tham chiếu localhost thông minh nhưng khô, ít relatability.

Top 2 vào polish: **A5 (9 thắng)** và **A6 (8 thắng)**.

## Bước 3 — Polish top 2 (mỗi bài 3 biến thể rút gọn, twist dồn về cuối)

A5:
- P5a: "It works on my machine because at 2:14 a.m. I commented out the failing test and named the commit \"final fix\"." (110 ký tự)
- P5b: "It works on my machine; at 2:14 a.m. I commented out the only failing test and committed it as \"final fix\"." (107 ký tự)
- P5c: "It works on my machine — I commented out the failing test at 2:14 a.m. and called that commit \"final fix\"." (106 ký tự)

A6:
- P6a: "\"It works on my machine,\" I told the CEO, who was watching it crash on hers." (76 ký tự)
- P6b: "It works on my machine, I assured the CEO, as it crashed on hers." (65 ký tự)
- P6c: "\"Works on my machine,\" I said, while the CEO watched it fail on hers." (69 ký tự)

Đấu cặp lại 6 biến thể (15 cặp, cùng tiêu chí):
- Trong nhà A5: P5b > P5c > P5a. P5b thêm "only" (tăng thú tội: chỉ một
  test hỏng và vẫn comment), "committed it as" gọn hơn "named the commit";
  dấu chấm phẩy giữ nhịp excuse → confession. P5a dài nhất, "because" giải
  thích quá sớm. P5c ổn nhưng "called that commit" thừa một nhịp.
- Trong nhà A6: P6b > P6a > P6c. P6b ngắn nhất, "assured" tự tin sai chỗ,
  twist "hers" ở từ cuối. P6c bỏ "It" làm yếu câu mở đầu kinh điển.
- Chung kết P5b vs P6b: P5b thắng. Brief nói thẳng specific confession
  thắng generic; P5b có đủ ba lớp cụ thể (giờ 2:14 a.m. + hành động comment
  test duy nhất hỏng + tên commit "final fix") so với một lớp của P6b (CEO).
  P6b hài và gọn nhưng cảnh "sếp xem demo hỏng" là motif nhiều bài khác sẽ
  dùng; lời thú tội 2:14 a.m. khó trùng và relatability sâu hơn với dev.
- Thứ hạng biến thể: P5b (5 thắng) > P6b (4) > P5c (3) > P6a (2) > P5a (1)
  > P6c (0).

## Bước 4 — Stress test vòng 1 (3 baseline "khá ổn" theo motif phổ thông)

- B1: "It works on my machine; production must have a different environment." (69 ký tự)
- B2: "It works on my machine, so the problem is probably your cache." (62 ký tự)
- B3: "It works on my machine — have you tried turning it off and on again?" (68 ký tự)

Đấu cặp mô phỏng câu chốt P5b vs từng baseline:
- P5b vs B1: THẮNG. B1 là excuse generic nguyên mẫu brief cảnh báo
  ("different environment" không nêu thứ gì khác); P5b thú tội cụ thể.
- P5b vs B2: THẮNG. "probably your cache" đổ lỗi mơ hồ, không giờ/không
  người/không chi tiết; P5b có twist cuối "final fix" B2 không có.
- P5b vs B3: THẮNG. B3 mượn câu IT Crowd đã mòn, humour vay mượn;
  P5b humour từ hành động thật ai cũng từng làm.
Kết quả: thắng 3/3 — qua stress test, không cần polish lại.

## Bước 5 — Gate + câu chốt

Câu chốt:

> It works on my machine; at 2:14 a.m. I commented out the only failing test and committed it as "final fix".

- 1 dòng, không newline trong câu: ĐẠT.
- Số ký tự: 107 / 200 (đếm bằng Python len(), kiểm lại khi chạy main.py).
- Mở đầu đúng "It works on my machine", excuse/confession ngay sau: ĐẠT.

## Editor round (rà độc lập, không đổi câu)

Editor đọc lại toàn bộ 10 phương án, bảng đấu cặp, 6 biến thể polish và
3 baseline, rồi kết luận GIỮ NGUYÊN câu chốt P5b — không biến thể nào
rõ ràng mạnh hơn:

- So với P6b (CEO, 65 ký tự): P6b gọn hơn và twist "hers" ở từ cuối,
  nhưng chỉ có một lớp cụ thể (người xem) và motif sếp-xem-demo-hỏng
  dễ trùng với nhiều bài khác. P5b có ba lớp cụ thể chồng nhau
  (giờ 2:14 a.m. + comment test duy nhất đang hỏng + tên commit
  "final fix"), đúng mẫu "specific confession" brief nhấn mạnh.
- So với A4 (deadpan hai laptop): nhịp sắc nhưng specificity thấp
  hơn — không giờ, không hành động thú tội, không chi tiết khó trùng.
- Rà từng từ của P5b: không từ nào thừa. "only" gánh việc (chỉ một
  test hỏng mà vẫn comment — tăng độ tội), dấu chấm phẩy giữ nhịp
  excuse → confession, "committed it as" gọn hơn "named the commit",
  và twist "final fix" nằm ở hai từ cuối, không gì loãng sau nó.
  Thử rút gọn thêm (bỏ "only", bỏ "at 2:14 a.m.") đều làm mất một
  lớp cụ thể; thử kéo dài twist ("final fix v2", "final fix for real")
  đều loãng nhịp chốt — không biến thể nào thắng rõ ràng, nên không đổi.

Gate check của editor (chạy `python3 main.py` rồi kiểm `/output/entry.txt`):
- Nội dung đúng câu chốt, 107 ký tự / 200, 107 byte.
- Đúng 1 dòng: 0 ký tự newline, không newline cuối file.
- README: grep `{owner}` = 0, `{repo}` = 0, đủ 3 badge make.fun
  (bounty / rank / reward, đều trỏ zonzonbk88/works-on-my-machine).
