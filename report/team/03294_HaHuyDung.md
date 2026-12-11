# Báo cáo cá nhân · 03294 · Hà Huy Dũng · P3

## Phần việc
Nhật ký: `audit_log.csv`, `fix_log.csv`, theo dõi ngân sách 40 lượt, báo cáo lỗi model `model_defect_report.md` và phiếu lỗi `tickets/TK-1…3`.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | `checks.py` Day 24 bắt được box ma nhưng bỏ sót lỗi độ cao ở vật xa | Trên `t1_pre.csv` (s01f08): bắt 4 box ma p11–p14 (E6/E2) và lỗi đáy p10; bỏ sót p8 ở 39,5 m (v1 nâng tâm 0,24 m); gắn nhầm E1 + E6 cho p9 | Không dùng `checks.py` để kết luận E5 (thiếu box) |
| Lô của tôi ở vòng 1 · lo5 | lo5 không có cờ | 123 Car, đáy −1,620 m, l/w/h 4,116/1,741/1,504 m, không có cờ XY | Vòng 2 mở 2 Car ngẫu nhiên seed DaiHa để kiểm chéo |
| Lô của tôi ở vòng 2 · lo3, lo4 | lo3 sạch; lo4 L-SIZE xác nhận | Theo nhật ký (box do P4 mở trên M4): lo3 s04f59 p12 và s03f14 p19 đều đúng (3191 và 5125 điểm trong box). lo4: 2/3 box nghi E3 (s04f07 p22, s03f52 p27) | lo4 sửa Car ×1,16 giữ đáy |
| Lô của tôi ở vòng 3 · lo1, lo2 | Giữ phép dịch lo1 | Theo nhật ký (box do P4 mở trên M4): lo1 bản sửa s04f15 p22 điểm nằm gọn trong box (929 điểm); s01f59 p25 Cyclist XY khớp nhưng đáy cao ~0,55 m (lỗi lẻ). lo2 không có bản sửa | Ghi `rechecked` cho lo1 trong `fix_log.csv` |
| Một cảnh báo của script mà tôi cho là nhầm | lo2 L-SIZE | Chỉ chiều dài vượt ngưỡng (+9,1% so với 8%); 0/3 box mở ra xác nhận | lo2 Hold, không sửa |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo5 s04f58 p11 | Theo nhật ký vòng 2 của P4: lô sạch, box chọn ngẫu nhiên, nhưng trùng xe ego (cách cảm biến 1,1 m), điểm chỉ là một mặt phẳng | Ghi vào TK-3 |

Ngân sách: tổng `opened=Y` là 22/40 (lo1 5, lo2 3, lo3 2, lo4 5, lo5 2, lo6 5); không vượt nên không bị trừ.

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: tôi còn phân vân với quyết định Release lo4. QC lo4 có E2 `chinh` 3/10 (s02f06 p28, s03f52 p4, s03f52 p25, đáy lơ lửng 0,80–0,88 m), đúng bằng ngưỡng 30% chứ không vượt; chỉ thêm một box `chinh` là lô chuyển sang Rework. Phép ×1,16 có `keep_base` nên không chữa được đáy nổi, còn luật E2 thì nhiễu (khoảng 27% box bị gắn cờ ngay ở lô sạch). Nếu làm lại, tôi sẽ rút thêm box QC cho lo4 trước khi chốt. Về nhật ký: `fix_log.csv` vẫn giữ hai dòng bản thử đã bị thay (lo4 ×1,15; lo6 dz −0,50 chỉ Car) với cột `rechecked` để trống. Đáng lẽ tôi phải ghi rõ "đã thay bằng dòng sau" ở các dòng đó; vì tệp đã khóa ở `lock-d25` nên tôi ghi chú tại đây: bản cuối là lo4 ×1,16 và lo6 dz −0,45 cho mọi class.

## Exit ticket
1. Lỗi cả lô làm lệch trung vị của cả class so với lô khác; lỗi một box chỉ là ngoại lệ. Ví dụ lo6 `L-Z`: đáy Car −1,23 m so với mốc −1,74 m (n=128), E2 71% so với 27% ở lô khác; còn box ma ở lo5 chỉ là một box, lô vẫn không có cờ.
2. Giữ phép sửa khi `batch_report_sau_sua.json` hết cờ và box chưa mở ở vòng 2 khớp khi mở ở vòng 3. lo1 sau dịch (−0,375; +0,325): điểm/box Car 178 → 258, hết L-XY; vòng 3 s04f15 p22 khớp. Ghi cột `rechecked` trong `fix_log.csv`; tệ hơn thì hoàn tác.
3. Hold, có `root_cause` và `qc_shortfall`, ghi ở `ket-qua/diagnosis.json` và `decision.md`.
