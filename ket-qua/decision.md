# Quyết định cho 6 batch · Nhóm DaiHa

Seed QC: `random.seed("DaiHa")` · lệnh: `python scripts/qc_sample.py draw data --group DaiHa --fixed ket-qua --out ket-qua/qc.csv` · số box: 60 (rút sau khi chốt `lo1_fixed.json`, `lo4_fixed.json`, `lo6_fixed.json`)

| Batch | Quyết định | Lỗi hàng loạt | Số lỗi `chinh` trong mẫu | Số lỗi `nang` | Nguyên nhân gốc | Số liệu |
|---|---|---|---|---:|---|---|
| lo1 | Release | L-XY (đã sửa dx −0,375, dy +0,325) | 2/10 (E2 1, E6 1) | 0 | cảm biến | Điểm/box Car 178 → 258 khi dịch; 3/3 box mở thấy lệch cùng chiều; sau sửa hết L-XY. Còn cờ L-Z Cyclist +0,21 m nhưng lo4 cũng +0,21 m nên ghi vào báo cáo lỗi model |
| lo2 | Hold | nghi L-SIZE, chưa đủ bằng chứng | 1/9 (E3 Bus) | 0 | quy trình | Script: dài Car +9,1% (ngưỡng 8%), rộng +5,7%, cao +4,3%; mở 3 box: 0/3 xác nhận. Lô duy nhất thiếu `pp_id`/`pp_score` và có Truck/Bus |
| lo3 | Release | không | 0/11 | 0 | – | Không chỉ số vượt ngưỡng; 2/2 box ngẫu nhiên đúng |
| lo4 | Release | L-SIZE (đã sửa Car ×1,16, giữ đáy) | 3/10 (E2) | 0 | quy trình | l/w/h Car 3,54/1,49/1,27 → 4,11/1,72/1,48 m; tỉ lệ điểm trong box 0 → 0,53; sau sửa hết cờ; QC 30% không vượt ngưỡng > 30% |
| lo5 | Release | không | 3/11 (E2) | 0 | – | Không chỉ số vượt ngưỡng; 1 box ma lẻ (s04f58 p11, trùng xe ego) |
| lo6 | Release | L-Z (đã sửa dz −0,45 mọi class) | 1/9 (E2) | 0 | cảm biến | Đáy Car −1,23 → −1,68 m; đáy − mặt đất +0,52 → +0,07 m; E2 71% → 27% (bằng lô khác) |

Luật quyết định nhóm dùng: giữ đúng bảng luật trong `audit_plan.md`, xét theo thứ tự: sửa làm tệ hơn thì hoàn tác → bằng chứng chỉ vài box thì Hold → lô khác cùng model lệch y như vậy thì Release và ghi báo cáo lỗi model → `batch_report_sau_sua.json` còn cờ (n ≥ 15) hoặc QC một mã > 30% thì Rework → còn lại Release. Không lô nào đủ điều kiện Rework: lo1 còn cờ L-Z Cyclist nhưng lo4 lệch y như vậy; lo4 có E2 `chinh` đúng 30%, chưa vượt ngưỡng.

Cách chấm QC: 60 box chấm trên máy M4 bằng số liệu point cloud của tệp cuối (số điểm trong box, đáy box − mặt đất quanh box, Bảng 4.3); `chinh` khi đáy lệch > 0,6 m hoặc box không có điểm, `nhe` khi lệch 0,3–0,6 m. Một số box đã xem thêm trên CVAT (ghi trong cột `note`). Luật E2 này có nhiễu: ở lô sạch vẫn có khoảng 27% box bị gắn cờ, nên nhóm chỉ tính mức `chinh` khi xét ngưỡng 30%.
