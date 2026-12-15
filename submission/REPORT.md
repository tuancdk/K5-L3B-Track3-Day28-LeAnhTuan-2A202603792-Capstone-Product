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
- Ca hợp đồng làm nhóm bất ngờ nhất, và mã vi phạm: _(điền)_
- Ma trận bản cuối: `all_pass` = _(điền)_

## 3. Trọn chuỗi (CP2)

| | Bản v0 | Bản cuối |
|---|---|---|
| pass@1 | 55,0% | _(điền)_ |
| pass^3 [CI 95%] | 55,0% [39,8%; 69,3%] | _(điền)_ |
| pass^3 ca đúng / thiếu / độc | 58,3% / 100% / 20,0% | _(điền)_ |
| Chi phí trên mỗi lượt đạt (VND, mô phỏng) | 9,92 | _(điền)_ |
| Độ trễ p50 / p95 (ms, mô phỏng) | 1190 / 2409 | _(điền)_ |

- So với dự đoán 1, lỗi cộng dồn thể hiện ở đâu: _(điền)_

## 4. Quy lỗi (CP3)

| Nhãn | Bản v0 | Sau lần sửa 1 | Bản cuối |
|---|---|---|---|
| SENSE | 27 | _(điền)_ | _(điền)_ |
| CONTRACT | 3 | _(điền)_ | _(điền)_ |
| KNOW | 3 | _(điền)_ | _(điền)_ |
| DECIDE | 18 | _(điền)_ | _(điền)_ |
| ACT | 3 | _(điền)_ | _(điền)_ |

- `first_fix` của bản v0 = SENSE (27 lượt / chi phí 1). Nhóm có theo không, vì sao: _(điền)_
- Một lỗi bị lỗi phía trước che, chỉ lộ ra sau khi sửa: _(điền)_

## 5. Sửa lỗi và so có cặp (CP4)

| Lỗi | Phần | Nhãn | Commit | Ca cứu được (pass^3) |
|---|---|---|---|---|
| B? | _(điền)_ | _(điền)_ | _(điền)_ | _(điền)_ |

- Bảng 2×2 (`results/cp4_compare.json`): fixed = _(điền)_, broken = _(điền)_, McNemar p = _(điền)_
- Ca bị thoái lui (nếu có) và lý do: _(điền)_
- Lỗi DECIDE còn lại: bao nhiêu lượt, xử lý thế nào: _(điền)_

## 6. Cổng sẵn sàng (CP5)

- Quyết định `results/cp5_readiness.json`: _(điền)_; quy tắc bị chặn: _(điền)_
- Nếu HOLD: cần gì để qua: _(điền)_

## 7. Đối chiếu dự đoán

- Dự đoán nào đúng, nào lệch, cơ chế đằng sau (dựa trên số đo của slice nhóm): _(điền)_
