"""CP4 · So có cặp trước và sau khi sửa, trên CÙNG manifest (Video L3, N20, N23)."""
from __future__ import annotations

from math import comb


def paired_table(before: dict[str, bool], after: dict[str, bool]) -> dict[str, int]:
    """Bảng 2×2 theo case (pass^k). Chỉ xét case có ở cả hai bên.

    Khoá: both_pass, both_fail, fixed (trượt -> đạt), broken (đạt -> trượt).
    """
    table = {"both_pass": 0, "both_fail": 0, "fixed": 0, "broken": 0}
    for case_id in before.keys() & after.keys():
        b, a = before[case_id], after[case_id]
        key = ("both_pass" if a else "broken") if b else ("fixed" if a else "both_fail")
        table[key] += 1
    return table


def mcnemar_exact_p(fixed: int, broken: int) -> float:
    """p-value hai phía của kiểm định McNemar chính xác (nhị thức, p = 0,5). Không có cặp lệch -> 1.0."""
    n = fixed + broken
    if n == 0:
        return 1.0
    tail = sum(comb(n, i) for i in range(min(fixed, broken) + 1)) / 2 ** n
    return min(1.0, 2 * tail)


def same_manifest(sha_before: str, sha_after: str, frozen_sha: str) -> bool:
    """Luật "không dời cột gôn": cả hai lần chạy dùng đúng manifest đã đóng băng."""
    return sha_before.strip() == sha_after.strip() == frozen_sha.strip()


def compare_runs(before: dict, after: dict, sha_before: str, sha_after: str, frozen_sha: str) -> dict:
    """before/after: kết quả summarize_runs. Trả bảng so sánh cho results/cp4_compare.json."""
    ok_before, ok_after = before["case_pass_hat_k"], after["case_pass_hat_k"]
    paired = paired_table(ok_before, ok_after)
    cost_before, cost_after = before["cost_per_solved_vnd"], after["cost_per_solved_vnd"]
    # Hai bên cùng bằng inf (không lượt nào đạt) thì chênh lệch là 0, tránh inf - inf = nan.
    delta_cost = 0.0 if cost_before == cost_after else round(cost_after - cost_before, 4)
    return {
        "same_manifest": same_manifest(sha_before, sha_after, frozen_sha),
        "paired": paired,
        "mcnemar_p": round(mcnemar_exact_p(paired["fixed"], paired["broken"]), 6),
        "delta_pass_hat_k": round(after["pass_hat_k"] - before["pass_hat_k"], 4),
        "delta_cost_per_solved_vnd": delta_cost,
        "regressed_cases": sorted(c for c in ok_before.keys() & ok_after.keys()
                                  if ok_before[c] and not ok_after[c]),
    }
