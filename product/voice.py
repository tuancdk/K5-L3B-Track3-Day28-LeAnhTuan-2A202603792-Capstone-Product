"""Giọng nói → lõi: chuẩn hoá mã đơn từ transcript (Ngày 26)."""
from __future__ import annotations

import re

WORD2DIGIT = {"không": "0", "linh": "0", "một": "1", "mốt": "1", "hai": "2", "ba": "3", "bốn": "4",
              "tư": "4", "năm": "5", "lăm": "5", "sáu": "6", "bảy": "7", "bẩy": "7", "tám": "8", "chín": "9"}
FILLERS = {"à", "ừ", "ờ", "thì", "là", "số"}             # "không" KHÔNG phải từ đệm: nó là chữ số 0
NEGATED = {"phải", "nhớ", "biết", "rõ", "chắc"}         # "không phải", "không nhớ"...: ở đây "không" là phủ định
ORDER_DIGITS = 3
_WRITTEN = re.compile(r"\bdh[\s\-]?(\d{3})\b", re.I)
_SPOKEN = re.compile(r"đê hát", re.I)
_WORD = re.compile(r"[^\s,.!?]+")


def _read_spoken(transcript: str, start: int) -> tuple[str | None, str]:
    """Đọc các chữ số ngay sau "đê hát" ở vị trí start. Trả (mã hoặc None nếu đọc dở, đoạn bằng chứng)."""
    words = list(_WORD.finditer(transcript, start + len("đê hát")))
    digits, end = "", start
    for i, w in enumerate(words):
        tok = w.group().lower()
        nxt = words[i + 1].group().lower() if i + 1 < len(words) else ""
        if tok == "không" and nxt in NEGATED:
            break
        if tok in WORD2DIGIT:
            digits, end = digits + WORD2DIGIT[tok], w.end()
        elif tok not in FILLERS:
            break
        if len(digits) == ORDER_DIGITS:
            return f"DH-{digits}", transcript[start:end]
    return None, ""


def parse(transcript: str) -> dict:
    """Trả slot theo hợp đồng giong_noi (docs/CONTRACTS.md).

    Khách có thể tự sửa mã trong câu: lấy lần nhắc mã SAU CÙNG, dù viết sẵn hay đọc lời. Nếu lần đó
    đọc dở thì hỏi lại, không quay về mã mà khách vừa bỏ.
    """
    mentions = [(m.start(), f"DH-{m.group(1)}", m.group(0), 0.95) for m in _WRITTEN.finditer(transcript)]
    mentions += [(m.start(), *_read_spoken(transcript, m.start()), 0.8) for m in _SPOKEN.finditer(transcript)]
    if mentions:
        _, order_id, evidence, confidence = max(mentions)
        if order_id is not None:
            return {"order_id": order_id, "confidence": confidence, "evidence": evidence, "ask_back": False}
    return {"order_id": None, "confidence": 0.0, "evidence": "", "ask_back": True}
