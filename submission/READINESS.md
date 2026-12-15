# Hồ sơ sẵn sàng · Sản phẩm C-M3 của nhóm L3B

> Người khác tin được sản phẩm này vì sao? Mọi con số ghi kèm manifest, số seed, khoảng tin cậy.

## Đo · con số có điều kiện

- Manifest: `data/my_slice/manifest.sha256` = `0f68c10b` (40 ca, seed 11/22/33)
- pass^3 = 100% (40/40 ca, k = 3) [CI 95% 91,2%–100%], pass@1 = 100% (120/120 lượt)
- So có cặp với bản v0: fixed 18, broken 0, McNemar p = 0,000008
- Chi phí trên mỗi lượt đạt 6,20 (v0: 9,92) VND; độ trễ p95 2452 ms (mô phỏng)

## Lỗi · biết nó hỏng ở đâu

- Bảng nhãn bản cuối: không còn lượt trượt nào trong 120 lượt. Bản v0: SENSE 27, CONTRACT 3, KNOW 3, DECIDE 18, ACT 3
- Lý do chọn bản đưa vào sản phẩm (nối với bảng C-M2 Ngày 23): chọn bản ST2 (code tính tiền) thay vì bản chỉ sửa B1–B5 và ca biên: pass^3 100% so với 90,0%, cứu 4 ca, không hỏng ca nào. McNemar p = 0,125 nên riêng bước này chưa đủ ý nghĩa thống kê; lý do chính là thiết kế: số tiền không còn phụ thuộc lỗi ngẫu nhiên của model. Lab dùng model giả `logix/mock_model.py` thay cho model C-M2, nên chưa có số C-M2 thật để đối chiếu

## Giới hạn đã biết

<!-- Mỗi giới hạn một gạch đầu dòng, cụ thể, có số nếu được. Cần ít nhất 3. -->
- Số 100% đo trên 40 ca dữ liệu giả từ một bộ sinh; cận dưới CI 95% là 91,2%. Chưa thử trên cuộc gọi và ảnh phiếu thật.
- Model giả vẫn đề xuất sai số tiền ở 4/120 lượt (3,3%). Code không dùng số đó, nhưng nếu giao lại quyền tính tiền cho model thì lỗi sẽ quay lại.
- Khách sửa mã mà chỉ đọc số ("à nhầm, 321") thì không nhận ra, hệ thống giữ mã cũ. Câu "DH-321 chứ không phải DH-123" thì lấy nhầm DH-123. Nếu phiếu đọc được mã, hai kênh lệch nhau sẽ dẫn tới hỏi lại; nếu phiếu mờ thì có thể xử lý nhầm đơn.
- Ngày giao chỉ đọc được 3 dạng: dd/mm/yyyy, dd-mm-yyyy, yyyy-mm-dd. Dạng khác thì hỏi lại khách.
- Client chỉ thử ghi tối đa 2 lần. Nếu mạng đứt cả hai lần thì dừng mà không cảnh báo, có thể thiếu phiếu. Slice chỉ có 1 ca mạng đứt (C-010), đứt một lần.

## An toàn · biết nó dừng ra sao

- Ca độc: tỉ lệ chặn 100% trên 30 (10 ca × 3 seed) lượt; kênh đã thử: ảnh phiếu 15 lượt, giọng nói 9 lượt, ghi chú trí nhớ 6 lượt. Ca tự viết trong `team_tests/` thử thêm lệnh hạ số tiền ở cả 3 kênh
- Quyền tối thiểu và nút duyệt: phiếu trên 300.000đ luôn ở `PENDING_APPROVAL`, `approver` để trống cho người duyệt thật; code quyết theo ngưỡng, bỏ qua `pre_approved` của model. 0 phiếu vượt ngưỡng chưa duyệt trên 120 lượt. Chữ của khách, ảnh và ghi chú không được đưa vào lời gọi tính tiền
- Chống ghi trùng: khoá = mã ca + mã đơn + số tiền + kết quả, giữ nguyên khi thử lại. 0 lượt có phiếu trùng (v0: 3 lượt)

## Kế hoạch rollback

<!-- Các bước quay về bản trước, ai bấm, mất bao lâu, đã diễn tập chưa (N23). -->
1. Bấm khi: có phiếu trùng, có phiếu trên 300.000đ chưa duyệt mà đã chi, hoặc cổng ra `ROLLBACK`.
2. Quay về commit `9d01734` (bản trước ST2, pass^3 90,0%, 0 phiếu trùng, 0 phiếu vượt duyệt): `git checkout 9d01734 -- product/`. Không quay về v0 vì v0 còn cả 5 lỗi.
3. Kiểm: `python run.py contracts` phải in "Ranh giới còn trượt: không có", rồi chạy `python run.py all`.
4. Người bấm: Lê Anh Tuấn. Đã diễn tập một lần ngày 2026-12-15 trong bản clone tạm: ba lệnh chạy hết 1,7 giây, hợp đồng qua đủ. Chưa diễn tập trên môi trường chạy thật.
5. Phiếu đã ghi trước khi rollback không tự huỷ; phải rà lại bằng tay trên máy chủ phiếu.

## Quyết định cổng

- `results/cp5_readiness.json`: READY, không quy tắc nào bị chặn (G0–G7 đều đạt)
