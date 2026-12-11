# TK-2 · lo6 đáy box nổi 0,5 m

- **Mã:** TK-2
- **Batch:** lo6
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** L-Z
- **Hiện tượng:** trung vị đáy Car −1,23 m so với mốc −1,74 m; đáy − mặt đất +0,52 m (Car), +0,55 m (Cyclist); E2 71% so với 27% ở lô khác.
- **Bằng chứng:** `batch_report.json` (batch_rule_base, batch_rule_ground, n_car=128); `audit_log.csv` vòng 2 lo6 (s01f43 p33, s05f41 p5, s03f57 p5): điểm nằm dưới đáy box.
- **Ví dụ:** s01f43 p33 (đáy − đất +1,15 m), s05f41 p5 (+1,52 m).
- **Tác động:** 192 box mọi class bị nổi; sai độ cao và thể tích.
- **Đề nghị:** kiểm độ cao lắp cảm biến / calib trục z của lô này.
- **Đã làm:** `lo6_fixed.json` dz −0,45 mọi class; đáy − đất còn +0,07 m, hết cờ; vòng 3 2/2 box đáy chạm đất.
