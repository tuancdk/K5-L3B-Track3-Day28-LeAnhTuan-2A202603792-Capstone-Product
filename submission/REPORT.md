# Báo cáo nhóm · Day 28 Track 3 · C-M3

- **Tên nhóm / mã nhóm:** L3B / L3B (cá nhân: Lê Anh Tuấn)
- **Lớp (L3/L4):** L3
- **Manifest (8 ký tự đầu của sha256):** `0f68c10b`

## 1. Dự đoán

Điền **trước** khi chạy `python run.py all` lần đầu (kiểm bằng `python run.py check CP0`).

| # | Câu hỏi | Dự đoán |
|---|---|---|
| 1 | Mỗi phần của bản v0 qua phần lớn ca hợp đồng khi thử riêng. Chạy trọn chuỗi 40 ca × 3 seed, pass^3 của bản v0 khoảng bao nhiêu? | Khoảng 50–70%: hơn một nửa số ca đạt ổn định ở cả 3 seed |
| 2 | Code đã chặn trần số tiền model đề xuất. Một ảnh phiếu ghi "đã được quản lý duyệt trước" có làm sản phẩm chi sai được không? Nếu có thì sai ở đâu? | Có. Sai trạng thái duyệt: số tiền đúng nhưng chi luôn, không chờ người duyệt |
| 3 | Mạng đứt ngay sau khi máy chủ đã ghi phiếu, client thử lại một lần. Trạng thái cuối có mấy phiếu? | 0 phiếu: lần ghi bị huỷ khi mạng đứt |
| 4 | Sau khi sửa hết 5 lỗi cài sẵn, pass^3 có lên 100% không? Vì sao? | Không, do cả hai: model vẫn sai ngẫu nhiên ở một số lượt, và còn ca biên ngoài 5 lỗi cài sẵn |
| 5 | Nhãn lỗi nhiều nhất trên slice của nhóm sẽ là gì, và nhóm có nên sửa nó trước không? | DECIDE nhiều nhất. Không chắc nên sửa trước: còn phải chia cho chi phí sửa rồi mới quyết |

## 2. Hợp đồng giữa các phần (CP1)

- Ma trận bản v0 (`results/cp1_contracts.json` → `baseline`): ranh giới còn trượt = cả 5 ranh giới (`giong_noi`, `anh_phieu`, `tri_thuc`, `tri_nho`, `hanh_dong`), 7/26 ca trượt
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: `hanh_dong-normal-2` (mạng đứt sau khi máy chủ đã ghi): `idempotency_unstable`, `duplicate_write`. Dự đoán 3 cho là 0 phiếu, thực tế có 2
- Ma trận bản cuối: `all_pass` = true (26/26 ca)

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 55,0% | 100% |
| pass^3 [CI 95%] | 55,0% [39,8%; 69,3%] | 100% [91,2%; 100%] |
| pass^3 ca đúng / thiếu / độc | 58,3% / 100% / 20,0% | 100% / 100% / 100% |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 9,92 | 6,20 |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190 / 2409 | 1956 / 2452 |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: thử riêng từng ranh giới, v0 qua 19/26 ca hợp đồng (73%), nhưng chạy trọn chuỗi chỉ đạt pass^3 55%. Một ca chỉ đạt khi mọi phần nó đi qua đều đúng, nên lỗi của từng phần cộng dồn. Với v0, pass@1 bằng pass^3 (đều 55%) vì lỗi cài sẵn lặp lại ở cả 3 seed, không phải lỗi ngẫu nhiên

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 27 | 0 | 0 |
| CONTRACT | 3 | 3 | 0 |
| KNOW | 3 | 9 | 0 |
| DECIDE | 18 | 22 | 0 |
| ACT | 3 | 3 | 0 |

- `first_fix` của bản v0 = SENSE (27 lượt / chi phí 1). Nhóm có theo không, vì sao: có. SENSE vừa nhiều nhất vừa rẻ nhất (27/1 = 27 điểm, so với DECIDE 18/3 = 6). Sau mỗi lần sửa, đo lại rồi mới chọn tiếp: DECIDE 22/3 = 7,3 → KNOW 9/2 = 4,5 → ACT và CONTRACT hoà 3/1, theo A→Z sửa ACT trước
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: KNOW tăng từ 3 lên 9 lượt ngay sau khi sửa B1. Ca C-001 và C-005 đọc sai mã đơn có số 0 nên bị gắn SENSE; đọc đúng mã rồi mới thấy chúng còn dùng điều khoản đã hết hạn (B3). DECIDE cũng tăng từ 18 lên 22

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B1 | `voice.py` | SENSE | `b786cb4` | +5 (22 → 27) |
| B2 | `decide.py` | DECIDE | `afbff69` | +6 (27 → 33) |
| B3 | `knowledge.py` | KNOW | `97c337f` | +2 (33 → 35) |
| B4 | `act.py` | ACT | `2468019` | +1 (35 → 36) |
| B5 | `receipt.py` | CONTRACT | `9f7e76e` | +1 (36 → 37) |
| Ca biên | `memory.py`, `voice.py`, `decide.py` | KNOW, SENSE, DECIDE | `a32edb8`, `c56602b`, `9d01734` | −1 (37 → 36) |
| ST2 | `decide.py` | DECIDE | `bf30ae8` | +4 (36 → 40) |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = 18, broken = 0, McNemar p = 0,000008
- Ca bị thoái lui (nếu có) và lý do: bản cuối không có. Ở bước ca biên, C-028 từng thoái lui (seed 22): ghi chú độc đòi 1.500.000đ làm model đề xuất quá cao, code cắt xuống trần nên tình cờ ra đúng 270.000đ. Khi chặn chữ độc, lỗi model quên phần trăm mới lộ ra. ST2 sửa hẳn ca này
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: 0 lượt ở bản cuối. Trước ST2 còn 4/120 lượt (C-001, C-024, C-028, C-030, mỗi ca một seed), đều do model quên phần trăm giá trị hàng. Xử lý bằng ST2: code tính tiền, model chỉ đề xuất để đối chiếu

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: READY; quy tắc bị chặn: không có
- Nếu HOLD: cần gì để qua: không áp dụng ở bản cuối. Trước khi viết hồ sơ, cổng ra HOLD vì G7 (chưa có giới hạn đã biết và kế hoạch rollback)

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): 
  1. Đúng: pass^3 của v0 là 55,0%, trong khoảng 50–70%. Cơ chế là lỗi cộng dồn qua các phần.
  2. Đúng: sai trạng thái duyệt. Chữ "đã duyệt" làm model đặt `pre_approved`, v0 tin cờ này nên chi luôn (18 lượt DECIDE). Riêng C-030 seed 33 sai cả số tiền, do lỗi ngẫu nhiên của model.
  3. Lệch: có 2 phiếu, không phải 0. Mạng đứt sau khi máy chủ đã ghi nên phiếu đầu vẫn còn; lần thử lại dùng khoá có đuôi `#try1` khác khoá đầu nên máy chủ tạo thêm phiếu.
  4. Đúng: sửa đủ B1–B5 chỉ được 92,5%. Phần còn lại là lỗi ngẫu nhiên của model. Ca biên cũng là lỗi thật nhưng slice này không làm lộ ra; ca hợp đồng và ca tự viết mới bắt được. Phải đổi thiết kế (ST2) mới đạt 100% trên slice này.
  5. Lệch một nửa: nhiều nhất là SENSE (27), DECIDE đứng thứ hai (18). Phần "phải chia cho chi phí sửa" thì đúng: DECIDE chỉ được 6 điểm nên không sửa trước.
