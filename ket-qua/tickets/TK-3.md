# TK-3 · Box ma trên xe ego và box score thấp

- **Mã:** TK-3
- **Batch:** lo5 (gặp lại ở lo4, lo1)
- **Mức:** chinh
- **Trạng thái:** mở
- **Kiểu:** E6
- **Hiện tượng:** model sinh box Car tại vị trí xe ego (tâm cách cảm biến 1,1 m) với 311 điểm là mặt phẳng z −0,80…−0,95 m, không có hình xe.
- **Bằng chứng:** `audit_log.csv` lo5 s04f58 p11 (pp_id 687, score 0,43); lo4 s02f06 p16 (pp_id 860, score 0,48) box gần như trống, lơ lửng 0,95 m; `qc.csv` lo1 s04f15 p9 không có điểm nào.
- **Ví dụ:** lo5 s04f58 p11; lo4 s02f06 p16; lo1 s04f15 p9.
- **Tác động:** lỗi lẻ, khoảng 1 box mỗi lô; không làm lỗi cả lô nhưng thêm box sai vào dữ liệu Release.
- **Đề nghị:** lọc box có tâm < 2 m quanh cảm biến; nâng ngưỡng score hoặc yêu cầu số điểm tối thiểu (T1: 4/4 box score ≤ 0,67 là box ma).
- **Đã làm:** chưa xóa trong lô (không thuộc phạm vi sửa chung); ghi để đội model xử lý.
