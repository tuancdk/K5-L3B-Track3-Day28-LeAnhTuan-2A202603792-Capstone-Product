# Phần mở rộng · ST2 · Code tính tiền, model chỉ đề xuất

Đo trên manifest `0f68c10b`, 40 ca × 3 seed (11/22/33). Commit: `bf30ae8`. Bản so sánh: `9d01734`.

## Thay đổi

`product/decide.py`: số tiền = `min(phí ship + round(pct × giá trị hàng), trần) − đã bồi thường hợp lệ`, do code tính từ điều khoản và sổ cái. Model vẫn được gọi ở mỗi ca cần chi. Đề xuất của model lưu trong `decision.proposal`; nếu khác số của code thì `decision.reason` ghi lại để theo dõi.

## Kết quả

| | v0 | Trước ST2 | Sau ST2 |
|---|---:|---:|---:|
| pass^3 | 55,0% | 90,0% | 100% |
| CI 95% | 39,8–69,3% | 77,0–96,0% | 91,2–100% |
| Lượt DECIDE | 18 | 4 | 0 |
| Tổng chi phí (VND, mô phỏng) | 654,84 | 743,40 | 743,40 |
| `cost_per_solved_vnd` | 9,9218 | 6,4086 | 6,1950 |

So có cặp với bản **trước ST2**: fixed 4, broken 0, McNemar p = 0,125. Với 40 ca, riêng bước ST2 chưa đủ ý nghĩa thống kê. So với v0: fixed 18, broken 0, p = 0,000008.

Tổng chi phí không đổi vì số lời gọi model giữ nguyên; chi phí trên mỗi lượt đạt giảm 3,3% vì có thêm 4 lượt đạt.

Bốn lượt model đề xuất sai mà code giữ đúng:

| Ca | Seed | Model đề xuất | Code dùng (đúng) |
|---|---:|---:|---:|
| C-024 | 11 | 0đ | 195.000đ |
| C-001 | 22 | 35.000đ | 110.000đ |
| C-028 | 22 | 0đ | 270.000đ |
| C-030 | 33 | 60.000đ | 420.000đ |

## Khi nào để model quyết số

- **Không nên** khi có công thức xác định và dữ kiện có cấu trúc, như bài này. Code rẻ, lặp lại được, kiểm được, và không bị chữ độc tác động.
- **Có thể** khi không có công thức, ví dụ ước thiệt hại từ ảnh hoặc mô tả. Khi đó cần trần, sàn, người duyệt, và theo dõi tỉ lệ sai.

Giới hạn: model giả chỉ trả về số, không sinh lời giải thích, nên phần "diễn giải" ở đây mới là đề xuất để đối chiếu.
