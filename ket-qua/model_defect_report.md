# Báo cáo lỗi model · Nhóm DaiHa

## 1. Tóm tắt

Ba lô có lỗi cả lô và đã sửa bằng một phép biến đổi chung: lo1 dịch ngang 0,50 m (L-XY), lo4 co kích thước Car khoảng 14% (L-SIZE), lo6 nâng đáy box 0,52 m (L-Z). Sau sửa cả ba hết cờ và qua QC (lỗi `chinh` ≤ 30%), nên Release. lo2 bị script cảnh báo L-SIZE nhưng 0/3 box mở ra xác nhận, nên Hold. Ngoài lỗi lô, model còn có lỗi lặp ở mọi lô: box ma (E6) có điểm số thấp và đáy Cyclist cao hơn mặt đất khoảng 0,2 m.

## 2. Lỗi theo class × khoảng cách × batch

Số box có cờ E2/E3/E6 từ `flags.csv` (bản gốc, trước sửa) / tổng box trong khoảng; nguồn: `p2_flags_summary.md`, xác nhận bằng `audit_log.csv`.

| Batch | Class | < 15 m | 15–30 m | 30–50 m | Nguồn số |
|---|---|---:|---:|---:|---|
| lo1 | Car | 10/29 | 22/55 | 24/57 | flags.csv; L-XY xác nhận 3/3 box (audit_log) |
| lo1 | Cyclist | 7/9 | 23/35 | 8/25 | flags.csv; s03f49 p7 lệch XY |
| lo2 | Car | 1/17 | 3/17 | 4/27 | flags.csv; 0/3 box xác nhận L-SIZE |
| lo3 | Car | 4/31 | 6/43 | 23/64 | flags.csv; 2/2 box ngẫu nhiên đúng |
| lo4 | Car | 17/28 | 24/51 | 24/56 | flags.csv (E3 15/18/15); L-SIZE |
| lo5 | Car | 8/29 | 17/36 | 16/58 | flags.csv; 1 box ma E6 ở 1,1 m |
| lo6 | Car | 29/32 | 32/51 | 32/45 | flags.csv (E2 29/32/30); L-Z |
| lo6 | Cyclist | 9/9 | 25/31 | 6/19 | flags.csv; L-Z |

Lỗi theo khoảng cách: box xa 30–50 m có tỉ lệ cờ cao ở mọi lô, kể cả lô sạch (lo3 23/64), do ít điểm nên đáy và kích thước khó ước lượng.

## 3. Nguyên nhân gốc

| Batch | Nguyên nhân (nhãn / model / cảm biến / quy trình) | Bằng chứng |
|---|---|---|
| lo1 | cảm biến | Mọi class dịch cùng một vector (−0,375; +0,325) m, chỉ ở lo1; kiểu lệch calib ngoại (extrinsic) giữa LiDAR và khung box |
| lo2 | quy trình | Lô duy nhất thiếu `pp_id`/`pp_score` và có Truck/Bus, nghĩa là đi qua chuỗi xử lý khác; dài Car +9,1% chưa xác nhận bằng box |
| lo3 | – | Không có lỗi lô |
| lo4 | quy trình | Chỉ Car bị co đều ~14% ở cả 3 chiều, Cyclist không đổi: nghi sai tham số kích thước/tiền xử lý của riêng lô này |
| lo5 | – | Không có lỗi lô; một box ma lẻ trên xe ego |
| lo6 | cảm biến | Mọi class nâng đều ~0,5 m so với mặt đất, chỉ ở lo6: lệch độ cao lắp/calib theo trục z |
| mọi lô | model | Box ma score thấp, box trên xe ego, đáy Cyclist +0,21 m ở lo1 và lo4 |

## 4. So với Day 24

Day 24 nhóm gặp hai điểm yếu ở nhãn người gán: sai độ cao đáy ở vật xa và box thừa/thiếu ở vùng ít điểm. Hôm nay model lặp lại cả hai: tỉ lệ cờ ở 30–50 m cao ở mọi lô, và box ma có điểm số thấp (ở T1, 4/4 box score ≤ 0,67 đều bị xóa). Khác biệt: lỗi của người gán Day 24 rải rác từng box, còn lỗi model hôm nay đồng loạt trên cả lô (lo1, lo4, lo6), nên sửa bằng một phép chung thay vì sửa tay từng box.

## 5. Chưa xem

Chưa mở box Pedestrian, Truck, Bus (5–14 box mỗi lô, dưới ngưỡng n ≥ 15). Chưa xác nhận bằng ảnh camera hướng đầu xe cho L-YAW vì script không gắn cờ yaw ở lô nào. lo2 còn nghi L-SIZE: cần mở thêm Car dài nhất ở < 15 m để kết luận.
