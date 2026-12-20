# Short 3D Bủ Tò Mò - skill Claude miễn phí (tiếng Việt)

Cách kênh **Bủ Tò Mò** ([@butomovn](https://www.youtube.com/@butomovn)) dựng Short hoạt hình 3D cùng Claude Code, gói thành một skill:
nhân vật stick man dạng thẻ 2D đứng trong thế giới 3D Blender có ánh sáng thật, kèm câu lệnh mẫu, chỉ số đo được
và các bài kiểm bắt lỗi của Claude trước khi bạn phải xem.

## Có gì bên trong
- `SKILL.md` - quy trình 8 bước Claude làm theo: đo clip mẫu, một bảng phân cảnh, dựng thế giới một lần, nhân vật, diễn và máy quay, bài kiểm, âm thanh và màu, cổng kiểm.
- `PROMPTS.md` - câu lệnh mẫu cho từng bước và các câu sửa lỗi đã dùng được, sẵn để dán.
- `reference/CHI-SO.md` - chỉ số đo được: màu, ánh sáng, cỡ khung, nhịp diễn, máy quay (đã đổi sang 24 fps).
- `reference/CONG-KIEM.md` - cổng kiểm 37 dòng: dòng nào cũng phải có bằng chứng trước khi gửi bạn xem.
- `templates/` - bảng phân cảnh (cỡ cảnh, 6 kỹ thuật chuyển cảnh, SFX), sổ ghi lời dặn đánh số, bảng diễn từng gag.
- `checks/still_frame.py` - đo độ động mỗi 0,5 giây so với clip mẫu.
- `checks/smooth_camera.py` - máy quay: mỗi lần chạy máy một "quả chuông", không rung, không zoom gắt, không chết máy; bỏ qua được các khung chuyển cảnh có chủ ý.
- `checks/allow_from_shots.py` - tự lấy danh sách khung đổi cảnh từ script dựng để đưa vào `--allow`.

Skill nằm ở `plugins/butomo-3d-shorts/skills/butomo-3d-shorts/`.

## Cài đặt
**Cách A - cài như plugin (2 lệnh).** Trong cửa sổ lệnh đã cài Claude Code:
```
claude plugin marketplace add kimbuu/butomo-3d-shorts
claude plugin install butomo-3d-shorts@butomo
```
(Trong phiên Claude Code có thể gõ `/plugin marketplace add ...` và `/plugin install ...`.
Trong app Claude trên máy tính: thẻ Code, bấm dấu + cạnh ô nhập, chọn Add plugins.)

**Cách B - chép tay.** Tải ZIP (nút Code màu xanh), chép thư mục
`plugins/butomo-3d-shorts/skills/butomo-3d-shorts` vào `~/.claude/skills/`
(Windows: `C:\Users\<tên bạn>\.claude\skills\`). Claude nhận ngay, không cần khởi động lại; gõ `/` để kiểm.

## Cần cài
- [Blender](https://www.blender.org/download/) 5.0 trở lên (bản kênh dùng: 5.3), chạy nền, không cần mở cửa sổ.
- Python 3 và hai gói: `pip install numpy opencv-python`
- ffmpeg có trong PATH.

## Dùng thế nào
Nói với Claude:
> Dùng skill butomo-3d-shorts. Đọc SKILL.md, PROMPTS.md, reference/CHI-SO.md và reference/CONG-KIEM.md trước. Truyện của tôi: ...

Chạy bài kiểm trên một bản dựng:
```
python checks/still_frame.py ref "<thư mục clip mẫu>"     # một lần: lấy ngưỡng từ clip mẫu của bạn
python checks/still_frame.py out/clip.mp4                 # FAILS 0 là đạt
python checks/smooth_camera.py out/clip.mp4 --allow "$(python checks/allow_from_shots.py <thư mục truyện>)"   # PASS là đạt
```
Trên Windows dùng `py -3` thay cho `python` nếu lệnh `python` không chạy.

## Đọc trước khi bắt đầu
Skill đưa bạn phương pháp, con số và công cụ đo. Nó KHÔNG bấm một nút là ra Short hoàn chỉnh, và không kèm bộ dựng
Blender (bạn dùng bộ của mình). Chất lượng đến từ vòng lặp: render, đặt khung của mình cạnh khung mẫu cùng cỡ, chạy bài kiểm,
nói rõ cho Claude chỗ sai ("họ làm gì mà mình chưa làm?"), sửa, kiểm lại. Mỗi cảnh thường mất vài vòng.
Học CÁCH làm của clip mẫu; không chép nhân vật, kịch bản hay cảnh của kênh khác.

## Giấy phép
MIT. Phương pháp và hai bài kiểm gốc từ bộ mã mở của WinkLore (MIT), đã viết lại tiếng Việt và chỉnh cho kênh Bủ Tò Mò.
Giữ nguyên file `LICENSE` khi chép hoặc chia sẻ lại.
