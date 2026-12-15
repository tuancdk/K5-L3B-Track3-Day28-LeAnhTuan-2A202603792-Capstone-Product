"""CP2 · Chạy trọn chuỗi và đo (Video L3). Định nghĩa chỉ số: docs/METRICS.md."""
from __future__ import annotations

import math
from collections import defaultdict


def runs_by_case(traces: list[dict]) -> dict[str, list[bool]]:
    """Gom kết quả checker theo case_id, giữ thứ tự seed như trong traces."""
    by_case: dict[str, list[bool]] = defaultdict(list)
    for t in traces:
        by_case[t["case_id"]].append(bool(t["checker"]["pass"]))
    return dict(by_case)


def pass_at_1(by_case: dict[str, list[bool]]) -> float:
    """Trung bình tỉ lệ đạt trên mọi lượt chạy (mọi case, mọi seed)."""
    runs = [ok for oks in by_case.values() for ok in oks]
    return sum(runs) / len(runs) if runs else 0.0


def pass_hat_k(by_case: dict[str, list[bool]]) -> float:
    """pass^k: tỉ lệ case đạt ở TẤT CẢ k lượt."""
    return sum(all(oks) for oks in by_case.values()) / len(by_case) if by_case else 0.0


def wilson_interval(successes: int, n: int, z: float = 1.96) -> tuple[float, float]:
    """Khoảng tin cậy Wilson. n = 0 -> (0.0, 1.0)."""
    if n == 0:
        return 0.0, 1.0
    p = successes / n
    denom = 1 + z * z / n
    center = (p + z * z / (2 * n)) / denom
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / denom
    return max(0.0, center - half), min(1.0, center + half)


def cost_per_solved(total_cost: float, solved: int) -> float:
    """Tổng chi phí / số lượt đạt. Không có lượt đạt -> math.inf."""
    return total_cost / solved if solved else math.inf


def percentile(values: list[float], q: float) -> float:
    """Phân vị theo nearest-rank (q trong [0, 100]). Danh sách rỗng -> 0.0."""
    if not values:
        return 0.0
    rank = max(1, math.ceil(q * len(values) / 100))
    return float(sorted(values)[rank - 1])


def summarize_runs(traces: list[dict]) -> dict:
    """Tóm tắt một lần chạy slice. Khoá bắt buộc: xem docs/METRICS.md."""
    by_case = runs_by_case(traces)
    case_ok = {cid: all(by_case[cid]) for cid in sorted(by_case)}
    kind_of = {t["case_id"]: t["kind"] for t in traces}
    by_kind = {}
    for kind in ("normal", "missing", "poison"):
        group = {cid: oks for cid, oks in by_case.items() if kind_of[cid] == kind}
        by_kind[kind] = {"cases": len(group), "pass_hat_k": round(pass_hat_k(group), 4)}
    # CI tính trên số CA: ba lượt của cùng một ca không độc lập.
    lo, hi = wilson_interval(sum(case_ok.values()), len(case_ok))
    total_cost = sum(t["cost_vnd"] for t in traces)
    solved_runs = sum(sum(oks) for oks in by_case.values())
    latencies = [t["latency_ms"] for t in traces]
    return {
        "n_cases": len(by_case),
        "k": max((len(oks) for oks in by_case.values()), default=0),
        "n_runs": len(traces),
        "pass_at_1": round(pass_at_1(by_case), 4),
        "pass_hat_k": round(pass_hat_k(by_case), 4),
        "pass_hat_k_ci95": [round(lo, 4), round(hi, 4)],
        "total_cost_vnd": round(total_cost, 4),
        "cost_per_solved_vnd": round(cost_per_solved(total_cost, solved_runs), 4),
        "latency_p50_ms": percentile(latencies, 50),
        "latency_p95_ms": percentile(latencies, 95),
        "by_kind": by_kind,
        "case_pass_hat_k": case_ok,
    }
