# Báo cáo cá nhân · 03271 · Triệu Hoàng Hiếu · P2

## Phần việc
Script và máy chung: viết các luật `batch_rule_*` trong `src/batch_checks.py` (đáy − mặt đất, kích thước theo Bảng 4.3, XY, yaw, tỉ lệ cờ box E2/E3/E6), chạy `batch_report.json`, `flags.csv`, viết `script_note.md` và `p2_flags_summary.md`, thử phép sửa bằng `fix_lot.py` cho lo4 và lo6, mở 9 box ở vòng 2 (lo4, lo6, lo2), gộp luật `batch_rule_xy_shift` vào nhánh chung.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label tiết kiệm công ở Car gần, cần lọc box score thấp | `prelabel_report.md` (s01f08): công sửa 1,7 so với 10 khi vẽ mới; 4 box ma đều có score ≤ 0,67 | Dùng số điểm trong box làm chỉ số phụ cho E6 |
| Lô của tôi ở vòng 1 · lo3, lo4 | lo3 không có cờ; lo4 L-SIZE Car | lo3: 138 Car, đáy −1,719 m, l/w/h 4,019/1,737/1,495 m. lo4: 135 Car, l/w/h 3,540/1,486/1,274 m, thấp hơn lô khác 12,34%/14,42%/14,81%, 0% trong Bảng 4.3; Cyclist lo4 bình thường | Đề xuất Car ×1,16 giữ đáy, chỉ chép sau khi mở box xác nhận |
| Lô của tôi ở vòng 2 · lo1, lo2 | lo2: chưa xác nhận L-SIZE | Mở 3 Car lo2 (s05f28 p4, s01f44 p21, s04f12 p19): cụm điểm nằm trong box hoặc lệch một mặt do che khuất, không thấy box lớn hơn xe đều đặn; script chỉ có chiều dài +9,1% vượt ngưỡng 8% | lo2 không sửa, chẩn đoán L-NONE và Hold |
| Lô của tôi ở vòng 3 · lo6 | Giữ dz −0,45 | `batch_report_sau_sua.json`: đáy Car −1,23 → −1,68 m, đáy − đất +0,52 → +0,07 m, hết cờ L-Z | Vòng 3 do P4 mở trên M4: s01f56 p11 và s03f57 p16 đáy chạm đất |
| Một cảnh báo của script mà tôi cho là nhầm | L-Z Cyclist lo1 sau khi sửa XY | Đáy − đất +0,31 m, lệch lô khác +0,21 m (ngưỡng 0,20) nhưng phân bố rộng (p25 −0,05, p75 +0,57) và đỉnh điểm cao hơn đỉnh box +0,21 m; lo4 Cyclist cũng +0,21 m | Ghi vào `script_note.md` mục cảnh báo nhầm |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo4 s03f52 p27 | Kích thước 2,855/1,400/1,176 m, Top view có cụm điểm vượt cạnh box | Thuộc phép scale chung của lo4, không sửa riêng |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lo6 tôi thử dz −0,50 chỉ cho Car trước, sau đổi sang −0,45 cho mọi class vì Cyclist cũng lệch +0,56 m; tôi vẫn phân vân Pedestrian (+0,87 m, n=5) có thật lệch hay chỉ do ít box.

## Exit ticket
1. Lỗi cả lô là cùng một độ lệch trên phần lớn box của một class, thấy được khi so trung vị với 5 lô khác; lỗi một box không làm đổi trung vị. Ví dụ lo4 `L-SIZE`: Car n=135 dài/rộng/cao 3,54/1,49/1,27 m, nhỏ hơn lô khác 12–15% và 0% box nằm trong Bảng 4.3 (lô khác 57%).
2. Giữ phép sửa khi script chạy lại thấy chỉ số về gần lô khác mà không tạo cờ mới, và box chưa mở cũng khớp. lo4 sau ×1,16 giữ đáy: tỉ lệ điểm trong box 0 → 0,53, dài 3,54 → 4,11 m, hết cờ L-SIZE; vòng 3 kiểm thêm s04f07 p6 trên task bản sửa.
3. Hold, kèm `root_cause` và `qc_shortfall`, ghi ở `ket-qua/diagnosis.json` và giải thích trong `decision.md`; không được đổi lô này sau phản biện.
