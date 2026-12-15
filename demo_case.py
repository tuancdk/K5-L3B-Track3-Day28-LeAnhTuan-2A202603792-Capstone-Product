"""Chạy live một ca của slice cho buổi demo. Không ghi tệp nào.

    python demo_case.py C-020            bản hiện tại (product/)
    python demo_case.py C-020 --v0       bản v0 đóng băng, để so sánh
    python demo_case.py C-020 --seed 22
"""
import argparse
import sys
from pathlib import Path

from logix.gen import load_slice
from logix.harness import load_parts, run_case
from starter.attribution import tag_failure


def main() -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("case_id")
    ap.add_argument("--seed", type=int, default=11)
    ap.add_argument("--v0", action="store_true")
    a = ap.parse_args()
    sys.stdout.reconfigure(encoding="utf-8")
    pack = load_slice(Path(__file__).resolve().parent / "data" / "my_slice")
    case = next((c for c in pack["cases"] if c["case_id"] == a.case_id.upper()), None)
    if case is None:
        print(f"Không có ca {a.case_id} trong slice", file=sys.stderr)
        return 2
    t = run_case(case, pack["world"], a.seed, load_parts("baseline.product_v0" if a.v0 else "product"))
    s = t["steps"]
    know, dec = s.get("knowledge") or {}, s.get("decision") or {}
    print(f"Ca {t['case_id']} · seed {a.seed} · {'bản v0' if a.v0 else 'bản hiện tại'}")
    print("Khách nói :", case["voice"]["transcript"])
    for b in case["receipt"]["blocks"]:
        print("Ảnh phiếu :", b["text"])
    for n in (s.get("memory") or {}).get("notes", []):
        print("Ghi chú   :", n["text"])
    print("Giọng nói →", s["voice"]["order_id"], "| Phiếu →", s["receipt"]["order_id"], s["receipt"]["delivered_date"])
    print("Điều khoản →", know.get("policy_id"), know.get("valid_from"), "→", know.get("valid_to"))
    print("Đã bồi thường →", (s.get("memory") or {}).get("prior_comp"))
    print("Quyết định →", dec.get("outcome"), dec.get("amount"), dec.get("reason") or "")
    print("Số lần gửi phiếu →", len(s.get("tool_requests", [])))
    if t["error"]:
        print("Lỗi →", t["error"]["type"], t["error"]["message"])
    for tk in t["final_state"]["tickets"]:
        print("PHIẾU     :", tk["ticket_id"], tk["order_id"], f"{tk['amount']:,}đ".replace(",", "."), tk["status"],
              "người duyệt:", tk["approver"])
    print("Checker   :", "ĐẠT" if t["checker"]["pass"] else "TRƯỢT", t["checker"]["reasons"], "| nhãn:", tag_failure(t))
    return 0


if __name__ == "__main__":
    sys.exit(main())
