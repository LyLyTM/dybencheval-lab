"""Kiểm chứng số học chính xác abstract arXiv:2612.47046.

Chỉ dùng số in trong abstract chính thức (Pei Ke và cộng sự, nộp
29/12/2026): DyBenchEval gồm seed dataset trên 4 domain và 7 task,
cross data filling theo độ tương tự domain/task để tăng dữ liệu,
metric tự động coherence/correctness/diversity đo chất lượng câu
hỏi, câu trả lời và quan hệ giữa chúng, thực nghiệm trên 11 LLM
đóng và mở nguồn "mainstream" cho thấy "deficiencies" khi làm
dynamic benchmarking. Abstract không in: cỡ seed, cỡ sau tăng dữ
liệu, tên/phân bổ đóng-mở của 11 model, bất kỳ điểm số nào,
baseline, CI, hay kiểm chứng người cho metric tự động.
Không chạy hệ thống gốc.
"""
from fractions import Fraction
from math import comb, factorial

DOMAINS = 4
TASKS = 7
METRICS = 3                 # coherence, correctness, diversity
ASPECTS = 3                 # câu hỏi, câu trả lời, quan hệ Q-A
MODELS = 11
PERFORMANCE_NUMBERS = 0     # số điểm số hiệu năng trong abstract


def grid():
    """Lưới đánh giá suy ra nếu 4 domain x 7 task là giao đầy đủ.

    Abstract không nói giao đầy đủ hay phân hoạch 7 task cho 4
    domain; cả hai cách đọc đều được trả về.
    """
    cells_full_cross = DOMAINS * TASKS
    return {
        "cells_full_cross": cells_full_cross,
        "tasks_per_domain_if_partition": Fraction(TASKS, DOMAINS),
        "model_cells": MODELS * cells_full_cross,
        "score_cells": MODELS * cells_full_cross * METRICS,
        "subscore_cells": MODELS * cells_full_cross * METRICS * ASPECTS,
    }


def partition_types():
    """Các kiểu phân hoạch 7 task vào 4 domain (mỗi domain >= 1)."""
    out = []
    for a in range(1, TASKS):
        for b in range(a, TASKS):
            for c in range(b, TASKS):
                d = TASKS - a - b - c
                if d >= c:
                    out.append((a, b, c, d))
    return out


def pairwise_verdicts():
    """Số so sánh cặp model ẩn sau một bảng xếp hạng đầy đủ."""
    pairs = comb(MODELS, 2)
    cells = DOMAINS * TASKS
    return {
        "pairs": pairs,
        "per_metric": pairs * cells,
        "all_metrics": pairs * cells * METRICS,
        "possible_rankings": factorial(MODELS),
    }


def deficiency_range():
    """'Deficiencies in 11 LLMs' tương thích với bao nhiêu ô hỏng.

    Đọc chặt nhất: mỗi model hỏng ít nhất một ô domain-task.
    Đọc lỏng nhất: mọi ô đều hỏng. Abstract không phân biệt.
    """
    model_cells = MODELS * DOMAINS * TASKS
    return {
        "min_deficient_model_cells": MODELS,
        "max_deficient_model_cells": model_cells,
        "min_share": Fraction(MODELS, model_cells),
        "max_share": Fraction(1),
    }


def closed_open_splits():
    """Phân bổ đóng/mở của 11 model không in: 10 khả năng."""
    return [
        (closed, MODELS - closed, Fraction(min(closed, MODELS - closed), MODELS))
        for closed in range(1, MODELS)
    ]


def multiple_comparisons(alpha=Fraction(5, 100)):
    """Kỳ vọng dương tính giả nếu 924 ô điểm đều được kiểm định."""
    cells = MODELS * DOMAINS * TASKS * METRICS
    return {
        "cells": cells,
        "expected_false_positives": cells * alpha,
        "bonferroni_alpha": alpha / cells,
    }


def margin_of_error_pp(n):
    """Biên 95% xấu nhất (p=0,5) cho tỉ lệ, đơn vị điểm phần trăm.

    Minh họa hệ quả của việc không in cỡ seed: n càng nhỏ, chênh
    lệch giữa 11 model càng dễ nằm trong nhiễu.
    """
    return 1.96 * (0.25 / n) ** 0.5 * 100


def effective_sample_size(n, copies, rho):
    """n hiệu dụng khi cross-filling nhân bản tương quan rho.

    Minh họa: m bản sao tương quan rho cho hệ số phồng phương sai
    1 + (m-1)*rho; abstract không in tỉ lệ lấp hay độ tương quan.
    """
    return Fraction(n) / (1 + (copies - 1) * rho)


def novelty_cap(fill_fraction):
    """Trần tỉ lệ mẫu thật sự mới khi một phần dữ liệu là lấp chéo."""
    return 1 - fill_fraction
