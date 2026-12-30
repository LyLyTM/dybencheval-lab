# dybencheval-lab

Kiểm chứng số học chính xác (phân số `Fraction`, thư viện chuẩn thuần)
abstract arXiv:2612.47046 — *DyBenchEval: A Comprehensive Evaluation
Suite for Measuring LLM-as-Dynamic-Benchmarker* (Pei Ke và cộng sự;
nộp 29/12/2026). Chỉ đọc abstract chính thức, không chạy hệ thống gốc.

## Abstract nói gì

Dynamic benchmarking nhằm tránh nhiễm dữ liệu (data contamination),
nhưng chưa có khung thống nhất để so sánh các LLM làm benchmarker.
DyBenchEval gồm seed dataset trên 4 domain và 7 task, cùng metric
nhiều khía cạnh. Cross data filling tăng dữ liệu theo độ tương tự
domain/task để khắc phục khan hiếm dữ liệu. Metric tự động gồm
coherence, correctness, diversity, đo đồng thời chất lượng câu hỏi,
câu trả lời và quan hệ giữa chúng. Thực nghiệm trên 11 LLM đóng và
mở nguồn "mainstream" cho thấy chúng có "deficiencies" khi làm
dynamic benchmarking trên các domain/task khác nhau. Abstract không
in cỡ seed, cỡ sau tăng dữ liệu, tên hay phân bổ đóng/mở của 11
model, bất kỳ điểm số nào, baseline, CI, hay kiểm chứng người cho
metric tự động.

## Phát hiện

- **Bốn số nguyên thiết kế, không một điểm số**: 4 domain, 7 task,
  3 metric, 11 model — và 0 con số hiệu năng. Mọi kết luận định
  lượng của bài ("deficiencies") đều không kiểm chứng được từ
  abstract; người đọc chỉ biết quy mô lưới, không biết ai thắng ai,
  thắng bao nhiêu, ở ô nào.
- **Lưới ẩn rất lớn so với thông tin in ra**: nếu 4×7 là giao đầy
  đủ thì có 28 ô domain–task, 308 ô model, 924 ô điểm (11×28×3),
  và 2.772 ô con nếu tách câu hỏi/câu trả lời/quan hệ. Xếp hạng đầy
  đủ ẩn 55 cặp model × 28 ô × 3 metric = 4.620 phán quyết cặp, trên
  11! = 39.916.800 thứ hạng khả dĩ — abstract tóm tất cả thành một
  chữ "deficiencies". Cách đọc còn lại (7 task phân hoạch cho 4
  domain, trung bình 1,75 task/domain, kiểu 1-1-1-4 / 1-1-2-3 /
  1-2-2-2) cũng không bị abstract loại trừ, nên ngay cả hình dạng
  lưới cũng chưa cố định.
- **"Deficiencies in 11 LLMs" tương thích với gần như mọi thứ**:
  đọc chặt nhất, mỗi model hỏng một ô thì chỉ 11/308 = 3,57% ô
  model–domain–task hỏng; đọc lỏng nhất là 100%. Không ngưỡng
  "deficient", không baseline (người viết benchmark? benchmark
  tĩnh?) thì dải tương thích rộng 96,43 điểm phần trăm.
- **Phân bổ đóng/mở không in làm mọi so sánh nhóm vô nghĩa**: 11
  model chia đóng/mở có 10 khả năng, nhóm thiểu số từ 1/11 = 9,09%
  tới 5/11 = 45,45%. Nếu chỉ một model mở nguồn, mọi câu kiểu
  "model mở kém hơn" thực chất là câu về một model; tiêu chí
  "mainstream" chọn 11 model này cũng không nêu.
- **Không cỡ seed thì không biết chênh lệch có vượt nhiễu không**:
  biên 95% xấu nhất cho một tỉ lệ là ±13,86 điểm ở n=50/ô, ±9,80
  ở n=100, ±4,38 ở n=500, ±3,10 ở n=1.000. Và 924 ô điểm, nếu đều
  được kiểm định ở alpha 5%, kỳ vọng 46,2 dương tính giả
  (Bonferroni alpha ≈ 5,41×10⁻⁵) — abstract không nhắc hiệu chỉnh
  so sánh bội hay CI nào.
- **Cross-filling tự mâu thuẫn với diversity nếu không báo tỉ lệ
  lấp**: lấp chéo theo độ tương tự domain/task khắc phục khan hiếm
  bằng dữ liệu vay từ ô khác; nếu một nửa dữ liệu là lấp thì trần
  mẫu thật sự mới là 50%, và bản sao tương quan làm n hiệu dụng
  co lại (minh họa: 300 mẫu × 5 bản sao rho=0,5 chỉ còn n hiệu
  dụng 100). Abstract không in tỉ lệ lấp, ngưỡng tương tự, hay
  kiểm tra rò rỉ giữa ô nguồn và ô đích — trong khi mục đích của
  dynamic benchmarking là chống nhiễm dữ liệu. Metric tự động
  coherence/correctness/diversity cũng không nêu ai/cái gì chấm,
  hay tương quan với đánh giá người: nếu LLM chấm LLM-generated
  benchmark thì vòng tròn khép kín ngay ở khâu đo.

## Chạy

```bash
python3 -m unittest -v   # 10 test
python3 benchmark.py     # 6 bảng kiểm chứng
```

## English summary

Exact-arithmetic audit of the arXiv:2612.47046 abstract (DyBenchEval:
seed data across 4 domains and 7 tasks, cross data filling by
domain/task similarity, coherence/correctness/diversity automatic
metrics, 11 mainstream closed- and open-source LLMs). The abstract
prints four design integers and zero performance numbers. A full
4×7 cross implies 28 domain-task cells, 308 model cells, 924 score
cells (2,772 with question/answer/relation subscores) and 4,620
pairwise model verdicts, all summarized as "deficiencies" — a claim
compatible with anywhere from 11/308 = 3.57% to 100% of model cells
being deficient, with no threshold or baseline. The closed/open
split of the 11 models is unprinted (minority share 9.09–45.45%
across 10 possibilities), seed size is unprinted (worst-case 95%
margin ±13.86 points at n=50/cell vs ±3.10 at n=1,000), 924 cells
tested at alpha 5% would expect 46.2 false positives, and the
cross-filling rate that caps genuine novelty and effective sample
size is unreported — awkward for an anti-contamination suite whose
automatic metrics also lack any stated human validation.
