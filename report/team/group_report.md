# Báo cáo nhóm · Day 25 · DaiHa

- Mã nhóm: DaiHa · lớp K5-L2 · nhóm 4 người
- Phân công trong [TEAM.md](../../TEAM.md)
- Bằng chứng trong [thư mục bài nộp](../../ket-qua/)

## Bảng 6 lô

| Lô | Chẩn đoán | Phép sửa giữ lại | QC (lỗi `chinh` / mẫu) | Quyết định | Nguyên nhân gốc |
|---|---|---|---|---|---|
| lo1 | L-XY (Car, Cyclist): dịch chung 0,50 m, điểm/box ×1,45; 3/3 box mở xác nhận | `--dx -0.375 --dy 0.325` mọi class → `lo1_fixed.json` | 2/10 | Release | cảm biến |
| lo2 | L-NONE: script cảnh báo L-SIZE (dài +9,1%) nhưng 0/3 box xác nhận | không sửa | 1/9 | Hold | quy trình |
| lo3 | L-NONE | không sửa | 0/11 | Release | – |
| lo4 | L-SIZE (Car nhỏ hơn 12–15%, 0% trong Bảng 4.3) | `--scale-l/w/h 1.16 --keep-base` cho Car → `lo4_fixed.json` | 3/10 | Release | quy trình |
| lo5 | L-NONE (1 box ma lẻ) | không sửa | 3/11 | Release | – |
| lo6 | L-Z (đáy Car +0,52 m so với mặt đất, E2 71%) | `--dz -0.45` mọi class → `lo6_fixed.json` | 1/9 | Release | cảm biến |

## Đường dẫn bằng chứng

| Nội dung | Tệp |
|---|---|
| Kế hoạch, giả thuyết, ngân sách, các dòng "thay đổi" | [`audit_plan.md`](../../ket-qua/audit_plan.md) |
| Đo mốc công sửa pre-label (T1) | [`prelabel_report.md`](../../ket-qua/prelabel_report.md) |
| Script và kết quả đo cả lô | [`batch_report.json`](../../ket-qua/batch_report.json), [`flags.csv`](../../ket-qua/flags.csv), [`script_note.md`](../../ket-qua/script_note.md) |
| Mở box (22/40 lượt) và phép sửa | [`audit_log.csv`](../../ket-qua/audit_log.csv), [`fix_log.csv`](../../ket-qua/fix_log.csv), [`batch_report_sau_sua.json`](../../ket-qua/batch_report_sau_sua.json) |
| Lỗi model và phiếu lỗi | [`model_defect_report.md`](../../ket-qua/model_defect_report.md), [`tickets/`](../../ket-qua/tickets/) |
| QC và quyết định | [`qc.csv`](../../ket-qua/qc.csv), [`decision.md`](../../ket-qua/decision.md), [`diagnosis.json`](../../ket-qua/diagnosis.json) |

## Việc đã làm theo vai

| Vai | Việc chính | Số liệu |
|---|---|---|
| P1 | Kế hoạch và giả thuyết (push trước 15:00), luật `batch_rule_xy_shift` phát hiện lo1, gộp nhật ký, luật quyết định | lo1: dịch (−0,375; +0,325) m, ×1,45 |
| P2 | Các luật `batch_rule_*`, `batch_report.json`, `script_note.md`, thử sửa lo4 và lo6, mở 9 box vòng 2 | lo4 ×1,16; lo6 dz −0,45; 516 cặp box–mã |
| P3 | Nhật ký và phiếu lỗi | 22/40 lượt; 3 phiếu TK |
| P4 | T1, mở 13 box vòng 2–3 trên M4, chốt `lo1_fixed.json`, QC 60 box | T1 tiết kiệm 83%; QC lỗi `chinh` cao nhất 30% (lo4) |

## Thay đổi so với kế hoạch

Các lượt mở box còn lại và QC 60 box làm trên máy M4 thay vì chia theo M1–M4, vì máy giữ task gốc bận; ghi trong mục "thay đổi" của `audit_plan.md`. QC chấm bằng số liệu point cloud (số điểm trong box, đáy − mặt đất), một số box xem thêm trên CVAT.

## Kết luận sau phản biện và điều nhóm bỏ sót

(Điền sau T7–T8: lỗi thật coach công bố, lô nào nhóm chẩn đoán sai, quyết định giữ hay đổi và số liệu dùng để giải thích.)
