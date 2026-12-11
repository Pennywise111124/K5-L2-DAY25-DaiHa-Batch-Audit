# Báo cáo cá nhân · 04070 · Nguyễn Văn Đại · P1

## Phần việc
Hướng dẫn và nhắc giờ: kế hoạch, luật quyết định, nguyên nhân gốc, decision.md, diagnosis.json, slide, báo cáo nhóm, khóa và nộp bài.

## Phiếu cá nhân

| Phần | Kết luận của tôi | Dấu hiệu tôi nhìn thấy | Cần xem thêm gì, làm gì tiếp |
| --- | --- | --- | --- |
| T1 · Frame đo mốc đối chiếu | Pre-label đáng dùng cho Car gần, không đáng tin ở box score thấp | Theo `prelabel_report.md` của P4 (frame s01f08): pre-label → Day 24 v1 giữ 9, sửa 1, xóa 4, công sửa 1,7 so với 10 khi vẽ mới (tiết kiệm 83%); 4/4 box score ≤ 0,67 đều là box ma | Đưa ngưỡng score/số điểm tối thiểu vào phiếu lỗi TK-3 |
| Lô của tôi ở vòng 1 · lo1 | Nghi L-XY trên mọi class | Dịch box (−0,375; +0,325) m thì điểm/box Car 178 → 258 (×1,45), Cyclist ×1,73; các lô khác ×1,00–1,08 | Vòng 2 mở 3 box (pp_id 64, 823, 650), xem từ trên: box có trượt cùng một phía ~0,5 m không |
| Lô của tôi ở vòng 1 · lo2 | Nghi cảnh báo nhầm L-SIZE | Chỉ chiều dài Car lệch +9,1% (ngưỡng 8%), rộng +5,7%, cao +4,3%; trung vị vẫn trong Bảng 4.3; lô duy nhất không có pp_id/pp_score và có Truck/Bus | Vòng 2 mở 3 Car dài nhất, xem box có dài hơn cụm điểm không; không rõ thì Hold, không sửa |
| Lô của tôi ở vòng 2 · lo6 | Xác nhận L-Z, sửa dz −0,45 mọi class | 3 box mở ở vòng 2 (s01f43 p33, s05f41 p5, s03f57 p5) đều có cụm điểm dưới đáy box, đáy − đất +1,1 đến +1,5 m; trung vị cả lô: đáy − đất Car +0,52 m, Cyclist +0,55 m | Lấy tham số từ trung vị lệch so với lô khác (+0,47/+0,44/+0,44 → 0,45), không lấy từ một box; vòng 3 kiểm 2 box khác |
| Lô của tôi ở vòng 3 · lo5 | Không sửa, Release | lo5 không có cờ; vòng 2 mở 2 box seed DaiHa: 1 đúng, 1 box ma lẻ trên xe ego (s04f58 p11); không có `lo5_fixed.json` nên vòng 3 không có bản sửa để xác minh | Ghi box ma vào TK-3; QC lo5: lỗi `chinh` 3/11 (27%), dưới ngưỡng |
| Một cảnh báo của script mà tôi cho là nhầm | lo2 L-SIZE (chờ xác nhận) | Xem dòng lo2 ở trên | Mở 3 Car: 0/3 xác nhận box lớn hơn cụm điểm, nên chẩn đoán L-NONE và Hold, không sửa |
| Một box tôi định giữ nguyên nhưng xem kỹ lại phải sửa | lo1 s03f49 p7 (Cyclist) | Script chỉ thấy lệch ở mức cả lô; mở box thấy đám điểm nằm hẳn ngoài cạnh box, dịch chung làm số điểm 158 → 450 | Sửa bằng phép dịch chung của lô, không chỉnh riêng box |

Một điều tôi đổi hoặc vẫn còn phân vân sau khi tự đối chiếu: lo1 sau khi dịch vẫn còn cờ L-Z Cyclist (+0,21 m). Tôi xếp Release vì lo4 lệch y như vậy (lỗi chung của model), nhưng nếu đáp án coi đây là lỗi riêng lo1 thì quyết định này sai.

## Exit ticket
1. Lỗi cả lô là một độ lệch lặp đều trên một class trong cả lô, đo bằng trung vị và so với 5 lô còn lại; lỗi một box chỉ có ở box đó. Ví dụ lo1 `L-XY`: phép dịch chung (−0,375; +0,325) m làm điểm/box Car tăng 178 → 258 (×1,45), trong khi 5 lô khác chỉ ×1,00–1,08; mở 3 box đều thấy lệch cùng chiều.
2. Giữ phép sửa khi chỉ số cả lô về gần lô khác và 2 box chưa mở ở vòng 2 cũng khớp. lo6 sau dz −0,45: đáy − mặt đất Car +0,52 → +0,07 m, E2 71% → 27%; vòng 3 mở s01f56 p11 và s03f57 p16 thấy đáy chạm đất. Nếu box mới tệ hơn thì xóa `lo6_fixed.json` và xét lại.
3. Hold, ghi `root_cause` và `qc_shortfall` ở dòng lô đó trong `ket-qua/diagnosis.json` và giải thích trong `decision.md`. Lô Hold vì thiếu box QC không được đổi quyết định ở `verdict_revised.json`.