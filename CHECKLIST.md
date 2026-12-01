# Checklist

**Mở 08:00 ngày 01/12/2026 · Đóng 12:00 ngày 02/12/2026.**

## Chuẩn bị
- [ ] Xác nhận repo fork là public trên GitHub
- [x] Clone repo và cài đủ thư viện trong `.venv` từ `requirements.txt` (Python 3.13)
- [x] Đọc `SCENARIO.md`

## Phần 1 · CARLA (50 điểm)
- [x] Đủ 30 ảnh, mỗi ảnh có **Hiện trạng**, **Nhận xét nhãn** và **Cần cải thiện kịch bản**
- [x] Nhận xét riêng theo từng ảnh, có đối chiếu với kịch bản S-01
- [x] Tổng kết cả lô: 3 vấn đề lặp lại, tình huống còn thiếu, đề xuất lần chạy sau

## Phần 2 · Ảnh AI (50 điểm)
- [x] 20 ảnh trong `ai_images/`, đủ 5 nhóm, mỗi nhóm 4 ảnh
- [x] Gán 132 box `person`, `car`, `bus`; có `ai_images/boxes.xml`
- [x] `report/ai_images.md`: công cụ (ID model không được trả), prompt, số ảnh sinh và giữ, lỗi thường gặp, so với CARLA
- [x] Rà ảnh có box và chạy `python -X utf8 scripts/validate_submission.py`

## Nộp
- [x] `git push`, mở repo trên GitHub thấy đủ file
- [x] Repo **public**, không có token hay thông tin cá nhân
- [x] Dán link repo lên LMS trước hạn
