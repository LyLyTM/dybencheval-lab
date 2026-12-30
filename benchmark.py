"""In 6 bảng kiểm chứng abstract arXiv:2612.47046."""
from fractions import Fraction

import dybencheval_lab as d


def pct(fr):
    return f"{float(fr) * 100:.2f}%"


print("== 1. Lưới đánh giá (đọc giao đầy đủ) ==")
g = d.grid()
print(f"4 domain x 7 task = {g['cells_full_cross']} ô; "
      f"x 11 model = {g['model_cells']} ô model; "
      f"x 3 metric = {g['score_cells']} ô điểm; "
      f"x 3 khía cạnh Q/A/quan hệ = {g['subscore_cells']} ô con")
print(f"Đọc phân hoạch: {g['tasks_per_domain_if_partition']} task/domain, "
      f"kiểu phân hoạch {d.partition_types()}")

print("\n== 2. So sánh cặp ẩn sau xếp hạng ==")
p = d.pairwise_verdicts()
print(f"C(11,2) = {p['pairs']} cặp; mỗi metric {p['per_metric']} "
      f"phán quyết cặp trên 28 ô; 3 metric {p['all_metrics']}; "
      f"số thứ hạng khả dĩ 11! = {p['possible_rankings']:,}")

print("\n== 3. 'Deficiencies' tương thích với bao nhiêu ô hỏng ==")
r = d.deficiency_range()
print(f"từ {r['min_deficient_model_cells']} ô ({pct(r['min_share'])}) "
      f"tới {r['max_deficient_model_cells']} ô ({pct(r['max_share'])}) "
      f"của 308 ô model-domain-task")

print("\n== 4. Phân bổ đóng/mở không in ==")
for closed, open_, minority in d.closed_open_splits():
    print(f"đóng {closed:2d} / mở {open_:2d}: nhóm thiểu số {pct(minority)}")

print("\n== 5. So sánh bội và biên sai số theo cỡ seed (không in) ==")
m = d.multiple_comparisons()
print(f"924 ô kiểm định ở alpha 5%: kỳ vọng "
      f"{float(m['expected_false_positives']):.1f} dương tính giả; "
      f"Bonferroni alpha = {float(m['bonferroni_alpha']):.2e}")
for n in (50, 100, 500, 1000):
    print(f"n={n:5d}/ô: biên 95% xấu nhất "
          f"+/-{d.margin_of_error_pp(n):.2f} điểm")

print("\n== 6. Cross-filling: mẫu hiệu dụng và trần mới lạ (minh họa) ==")
for copies, rho in ((2, Fraction(1, 2)), (5, Fraction(1, 2)),
                    (5, Fraction(4, 5))):
    eff = d.effective_sample_size(300, copies, rho)
    print(f"300 mẫu x {copies} bản sao rho={float(rho):.1f}: "
          f"n hiệu dụng {float(eff):.1f}")
for fill in (Fraction(1, 4), Fraction(1, 2), Fraction(3, 4)):
    print(f"lấp chéo {pct(fill)} dữ liệu: trần mẫu mới "
          f"{pct(d.novelty_cap(fill))}")
