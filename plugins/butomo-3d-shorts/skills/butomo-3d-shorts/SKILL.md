---
name: butomo-3d-shorts
description: Quy trình 8 bước dựng Short hoạt hình 3D theo cách kênh Bủ Tò Mò (@butomovn) làm - nhân vật stick man dạng thẻ 2D trong thế giới 3D Blender có ánh sáng thật - kèm bộ chỉ số phong cách đo từ clip mẫu, cổng kiểm 37 dòng, mẫu bảng phân cảnh và các bài kiểm tự động (độ động từng nửa giây, máy quay mượt). Dùng khi người dùng nhờ "dựng Short 3D", "làm clip hoạt hình 3D kiểu Bủ Tò Mò", "soát clip trước khi gửi", "đo clip so với clip mẫu", "kiểm máy quay/độ động".
---

# Short 3D Bủ Tò Mò

Mỗi khung hình là code: thế giới, nhân vật, diễn xuất, máy quay. Trả lời người dùng bằng tiếng Việt.

**Ý chính:** mỗi lỗi người dùng đã bắt phải thành một bài kiểm chạy TRƯỚC khi người dùng xem video.
Một con số đạt KHÔNG phải là duyệt: luôn ghép khung hình cạnh khung clip mẫu cùng cỡ rồi tự nhìn.

Phương pháp gốc lấy từ bộ mã mở MIT (xem `LICENSE`), đã viết lại bằng tiếng Việt theo cách kênh Bủ Tò Mò làm:
24 fps, dựng bằng Blender, và các luật kênh bên dưới. Kênh của bạn có luật riêng thì sửa thẳng vào file này.
Học CÁCH làm (đếm, ánh sáng, nhịp) của clip mẫu; không chép nhân vật, kịch bản, cảnh hay gag của kênh khác.

## Trong thư mục này
| Đường dẫn | Là gì |
|---|---|
| `PROMPTS.md` | Câu lệnh mẫu cho từng bước và các câu sửa lỗi đã dùng được. |
| `reference/CHI-SO.md` | Chỉ số đo được: màu, sáng, cỡ khung, nhịp diễn, máy quay (đã đổi sang 24 fps). |
| `reference/CONG-KIEM.md` | Cổng kiểm duy nhất: mọi dòng phải có bằng chứng trước khi gửi người dùng. |
| `templates/` | `BANG-PHAN-CANH.md` (một bảng cho cả clip), `GHI-CHU.md` (mọi lời dặn, đánh số), `DIEN-GAG.md` (viết diễn trước khi dựng). |
| `checks/still_frame.py` | Đo độ động mỗi 0,5 giây so với clip mẫu. |
| `checks/smooth_camera.py` | Máy quay: mỗi lần chạy máy một "quả chuông", không rung, không zoom giật, không chết máy. |

| `checks/allow_from_shots.py` | Tự lấy các khung đổi cảnh từ script dựng (dòng `E.shot(f0, f1, ...)`) để đưa vào `--allow`. Dùng script dựng khác thì sửa biểu thức tìm trong file. |

Những thứ skill giả định bạn đã có trong dự án (tự làm hoặc thay bằng công cụ của bạn):
- Một bộ dựng Blender chạy nền (`blender -b -P script.py`) render từng khung ra PNG, rồi ghép thành MP4.
- Thư mục clip mẫu bạn tự tải về để so (không xem trực tuyến); một ảnh ghép đặt khung của mình cạnh khung mẫu.
- Mẫu 3D CC0 (ví dụ Poly Haven) và tiếng động thật (ví dụ Freesound; loại CC BY phải ghi công trong mô tả video).
- Một công cụ đo màu theo grade bạn đã chốt.

Cần: Python 3 (`py -3` trên Windows, `python3` nơi khác) có `numpy opencv-python`, ffmpeg trên PATH, Blender 5.3.

## Quy trình 8 bước. Làm theo thứ tự; không bỏ bài kiểm.

### 1. Đo clip mẫu
- Để clip mẫu trong một thư mục (ví dụ `reference clip`). Lấy khung NGUYÊN (không cắt) cho mọi loại cảnh truyện cần: mặt cận, nơi chính, đêm, cây, đám đông.
- Đo sáng, màu, độ tối bóng (cách đo trong `reference/CHI-SO.md`). Chạy một lần `py -3 -I checks/still_frame.py ref "<thư mục clip mẫu>"` để có ngưỡng độ động của chính clip mẫu.
- Từ đây mọi khung mình làm được xét CẠNH khung mẫu cùng cỡ. Không đứng nổi ở đó thì người dùng không thấy.
- Cảnh "triều đình 40 người hầu" trong clip mẫu thực ra là 3 nhân vật và một bộ đồng phục chép lại. Đếm trước khi dựng.

### 2. Một bảng cho cả clip (bắt buộc kèm khi trình kịch bản)
- Kịch bản dạng câu chuyện, kiểm chứng nguồn, kết vòng lặp, Bủ nhận một vai + 2–3 phương án trang phục mới (không mặc lại đồ tập trước).
- Chuyển thành MỘT bảng `templates/BANG-PHAN-CANH.md`: mốc giây, cỡ cảnh (toàn ~30 %, trung ~30 %, cận 15–20 %, đặc tả 20–25 %), khoảng 2 giây một khung, chữ mà mỗi gag rơi vào, kỹ thuật chuyển cảnh, SFX.
- Đánh dấu đủ **6 kỹ thuật chuyển cảnh**: match-cut 1 mỏ neo, match-cut 2 mỏ neo/biến hình, whip-pan mỗi lần đổi thế giới, speed-ramp, dolly-zoom ở cú twist, chuyển động nền.
- Gag gắn vào CHỮ, không gắn vào giây: khi có giọng thật chỉ file mốc chữ đổi, gag tự trượt theo.
- Một giọng đọc cố định của kênh (Bủ Tò Mò dùng giọng chủ kênh tự clone), không thẻ biểu cảm, đọc theo đoạn (`groups.json`), không tăng tốc quá 2–3 %.
- Mở `GHI-CHU.md` cho clip: chép mọi lời dặn của người dùng, đánh số, không xoá. Mọi khung được soát với toàn bộ danh sách trước khi gửi.

### 3. Dựng thế giới một lần
- Không nặn tay từng món: mỗi cột, đèn, bàn là một hàm nhỏ trong `*lib.py` dùng lại cho clip sau.
- **Đạo cụ: mẫu có sẵn trước** (Poly Haven CC0). Render thử từng mẫu trước khi đặt, vì tên mẫu hay đánh lừa (`wooden_barrels_01` là đống thùng vỡ, `Barrel_01` là thùng phuy sắt đỏ).
- Đúng thời đại: chuyện lịch sử không có sắt sơn, nhựa, đèn điện, chai có nhãn. Không để đồ vỡ hay đồ vô nghĩa nếu kịch bản không cần.
- Đặt đồ trên dốc theo điểm CAO nhất dưới đáy (không lún nửa thân).
- Màu trước: tone mapping trung tính, không phủ một màu lên cả cảnh. Đèn phải là đèn THẬT (vũng sáng ấm + bóng đổ thật). Bóng ngả tím, không xám, không xanh đen.
- Thấy phẳng thì đừng xin chỉnh lặt vặt; hỏi "clip mẫu làm gì mà mình chưa làm?" rồi đo.
- Một lượt hoàn thiện chung: sương chỉ theo khoảng cách, bụi bay trong vệt sáng, chất liệu 3–5 tông, cạnh mòn, bẩn ở góc.
- Vật chính của câu chuyện được so với ảnh thật. Không giống thì không đưa vào.
- Bối cảnh kín: không bức tường nào hết giữa đường máy quay.

### 4. Nhân vật
- Giữ một tạo hình cố định cho kênh. Bủ Tò Mò: stick man thân áo ngắn, CHÂN TAY QUE DÀI, nét mảnh, đầu tròn trắng.
- Thẻ 2D: đầu LUÔN quay về máy; thân chỉ xoay như cánh cửa. Mặt nhận bóng từ đèn thật của cảnh.
- Đổi nét mặt trong 1 khung rồi giữ; không có khung chuyển tiếp giữa hai mặt. Hai người đứng cạnh nhau không bao giờ giống hệt.
- Ngồi ghế: không thò chân xuyên ghế; cho ngồi băng ghế phía xa, bàn che đùi.
- Thấy động tác sai thì soát TƯ THẾ trước (tay trái/phải đảo, khuỷu gập ngược) rồi mới chỉnh chuyển động.

### 5. Diễn và máy quay
- Mỗi cử chỉ, mỗi lần xoay người cần một lý do trong cảnh. Không có lý do thì bỏ.
- Động tác nhanh (24 fps): lấy đà 3–5 khung, ra đòn 1–2 khung, vượt quá, dừng 5–8 khung, rồi có thứ lắc hay phản ứng.
- Người khác phản ứng trễ 5–7 khung. Mỗi giây ít nhất 2 nhân vật đổi tư thế; không ai đứng như tượng, không ai run.
- Mở đầu: khung 0 đã giữa hành động, đọc được trên điện thoại; MỘT nhân vật chính làm việc tay chân lặp lại; nhìn vào ống kính.
- Máy: mỗi lần chạy là một quả chuông (tăng tốc, một đỉnh, giảm tốc), từ xa vào gần, lộ hậu quả đúng chữ khoá. Trong một khung máy trôi chậm, không bao giờ chết máy.
- Chuyển cảnh theo luật Bủ Tò Mò (6 kỹ thuật ở bước 2); đó là chỗ DUY NHẤT được whip/zoom mạnh, và phải ghi khung vào `--allow` của `smooth_camera.py`.
- Viết diễn của mỗi gag trước khi dựng (`templates/DIEN-GAG.md`).

### 6. Biến mỗi lỗi thành bài kiểm
Chạy trước khi cho ai xem:
```
py -3 -I checks/smooth_camera.py out/<clip>.mp4 --allow "$(py -3 -I checks/allow_from_shots.py <thư mục truyện>)"  -> PASS
py -3 -I checks/still_frame.py out/<clip>.mp4                         -> FAILS 0
```
- **Không bao giờ lấp con số bằng chuyển động giả.** `still_frame` thấp thì thêm DIỄN (hành động to hơn của nhân vật chính, phản ứng), không thêm rung máy hay zoom gắt; `smooth_camera` sẽ đánh trượt.
- Mỗi lỗi mới người dùng bắt được: thêm vào `GHI-CHU.md`, đo được thì thành bài kiểm, và (hỏi người dùng trước) ghi vào skill này.

### 7. Âm thanh và màu
- Mỗi tiếng động ghim vào một khung, khoảng 3 tiếng/giây, tiếng thật Freesound. Nhạc theo chủ đề kịch bản, dưới giọng ~20 LU. Tổng ~−13 LUFS.
- Phụ đề Be Vietnam Pro cỡ 84, hiện theo chữ, không đè mặt; tên kênh "Bủ Tò Mò" góc trên trái . Soát dấu tiếng Việt.
- Màu: tương phản cao, bão hoà ~×1,3, bóng không xanh. Màu kênh đo theo grade người dùng đã chọn (xem `reference/CHI-SO.md`, mục xung đột ấm/lạnh).

### 8. Cổng kiểm rồi mới gửi
- Điền `reference/CONG-KIEM.md` có bằng chứng từng dòng, và tự NHÌN dải chuyển động (1 khung mỗi 0,5 giây) cạnh clip mẫu. Một dòng trượt = chưa gửi.
- Nói thẳng chỗ nào vẫn thua clip mẫu, ghi thành lời dặn đầu tiên cho clip sau. Rồi giao bản cuối.
- Bản điện thoại < 30 MB. Không đăng, không hẹn giờ khi người dùng chưa đồng ý rõ.
- Được người dùng cho phép trau chuốt tự động: tự lặp render → so mẫu → sửa, chỉ gửi bản cuối.

## Luật không đổi
- 1080×1920, 24 fps, dưới 60 giây. Cảnh truyện: người đủ thân cao 25–50 % khung; thoại 34–44 %.
- Mặt về máy; không ai bị cắt hay che; chừa vùng phụ đề.
- Mỗi 1–1,5 giây có thứ mới để nhìn. Mọi hành động chính rơi trong ±2 khung của chữ.
- Không gì lơ lửng hay xuyên qua nhau; chân chạm đất; tay cầm thì cầm thật.
- Khung xác định: không dùng số ngẫu nhiên không seed; mọi thứ là hàm của số khung.
- Báo tiến độ bằng ảnh ghép nhỏ (~800 px) có ghi tên lỗi, không chỉ gửi video cuối.
