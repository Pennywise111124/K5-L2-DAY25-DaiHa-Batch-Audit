# Báo cáo cá nhân · 04048 · Đỗ Thị Huyền · P4

## Phần việc
T1 và QC: đo mốc công sửa pre-label (`ket-qua/prelabel_report.md`), mở box vòng 2 (lo5) và xác minh vòng 3 (lo4), rút mẫu và chấm QC 60 box (`ket-qua/qc.csv`). Máy M4 giữ task lo6; ngoài phần của mình, mở thêm 9 box thay P1/P2 trên M4 (vòng 2 lo1, lo3; vòng 3 lo6, lo1), tổng 13 lượt, và chốt `lo1_fixed.json`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công rõ ở Car gần, nhưng box score < 0,7 phần lớn là box ma | Frame s01f08 (Day 24 L1): 14 box pre-label → v1 giữ 9, sửa 1, xóa 4, công sửa 1,7 so với 10 (tiết kiệm 83%); bản tôi sửa tốn 5,3 so với 11 (52%). 4/4 box score ≤ 0,67 (p11–p14) bị xóa | Bản tôi sửa còn cách v1 3,9 vì tôi xóa rồi vẽ lại thay vì chỉnh box có sẵn, và lỡ đổi p3 thành Bus |
| Lô của tôi ở vòng 1 · lo6 | Lỗi cả lô L-Z trên Car | Car n=128: trung vị đáy box −1,23 m (mốc −1,74), cao hơn mặt đất +0,52 m; tỉ lệ E2 71% so với 27% ở lô khác | Vòng 2 (P1) mở box xem view bên; sửa bằng trung vị `dz`, không lấy từ một box |
| Lô của tôi ở vòng 2 · lo5 | Không có lỗi cả lô, không sửa | Script không gắn cờ lo5. Mở 2 box Car theo seed DaiHa: s05f19 p3 đúng (436 điểm, đáy −1,72 m vs đất −1,75 m); s04f58 p11 là box ma E6 (tâm cách cảm biến 1,1 m, trùng xe ego, điểm chỉ là mặt phẳng z −0,80…−0,95) | Ghi box ma vào phiếu lỗi model (lỗi lẻ); lo5 giữ pre-label gốc |
| Lô của tôi ở vòng 3 · lo4 | Giữ phép sửa Car ×1,16 (giữ đáy) | Sau sửa: Car l/w/h 3,54/1,49/1,27 → 4,11/1,72/1,48 m, tỉ lệ điểm trong box 0 → 0,53, script hết cờ. Mở 2 box khác vòng 2 trên task bản sửa: s04f07 p6 box ôm trọn xe (4404 điểm); s02f06 p16 gần như trống, lơ lửng ~0,95 m | p16 là box ma lẻ (E6), không phải do phép scale; không hoàn tác |
| Một cảnh báo của script mà tôi cho là nhầm | `checks.py` Day 24 gắn E1 + E6 cho p9 ở T1 | v1 giữ nguyên p9 không sửa | Luật hướng (R_AXIS) cần so với xe xung quanh trước khi gắn cờ |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo5 s04f58 p11 (pp_id 687) | Lô không có cờ và box được chọn ngẫu nhiên, nhưng vị trí trùng xe ego và không có hình xe trong Side view | Thêm luật bỏ box có tâm < 2 m quanh cảm biến |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lo4 s04f07 p6 sau khi scale vẫn có đáy cao hơn vạch đất khoảng 0,3 m; tôi chưa chắc đây là lỗi lẻ hay phép `keep_base` giữ lại độ lệch đáy có sẵn của cả lô.

## Exit ticket
1. Lỗi cả lô là cùng một độ lệch lặp lại trên phần lớn box của một class, đo được bằng trung vị và so với lô khác; lỗi một box chỉ xuất hiện lẻ. Ví dụ lo6 `L-Z`: Car n=128, trung vị đáy −1,23 m so với mốc −1,74 m, E2 71% so với 27% ở 5 lô còn lại. Ngược lại box ma s04f58 p11 ở lo5 chỉ là một box, lô vẫn không có cờ.
2. Giữ phép sửa khi chỉ số của cả lô về gần lô khác và box chưa mở ở vòng trước cũng khớp. lo4 sau Car ×1,16: tỉ lệ điểm trong box 0 → 0,53, kích thước 3,54 → 4,11 m dài, script hết cờ; xác minh trên 2 box mới ở vòng 3 (s04f07 p6 khớp). Nếu box mới tệ hơn thì hoàn tác `_fixed.json`.
3. Hold, kèm `root_cause` và `qc_shortfall`, vì dưới 8 box QC không đủ bằng chứng để Release. Ghi ở dòng lô đó trong `ket-qua/diagnosis.json` và `ket-qua/decision.md`; lô đang Hold vì thiếu box QC thì không được đổi sau phản biện.
