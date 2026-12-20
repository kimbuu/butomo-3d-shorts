# Cổng kiểm (điền cho mỗi clip trước khi ai xem)

Một dòng không có bằng chứng, hoặc một dòng trượt, nghĩa là chưa gửi. Bằng chứng = con số, ảnh cắt hay dải khung,
không bao giờ là "trông ổn". Chép bảng này vào thư mục clip và điền cột cuối.

| # | Mục | Chứng minh bằng | Bằng chứng |
|---|---|---|---|
| **Nhân vật** | | | |
| 1 | Vệt sáng cố định trên mọi nhân vật (đầu, mũ, áo) ở mọi khung | ảnh cắt đầu 1:1 cạnh đầu clip mẫu | |
| 2 | Ánh sáng và bóng của cảnh ăn vào nhân vật, đổi khi đi qua đèn | hai khung cùng nhân vật ở hai chỗ | |
| 3 | Tạo hình kênh: stick man thân ngắn, chân tay que dài, nét mảnh; Bủ mặc đồ MỚI đúng vai đã chốt | ảnh cast sheet | |
| 4 | Viền mực đều; mặt đa dạng, hai người cạnh nhau không giống hệt | ảnh cắt viền 1:1; hàng mặt | |
| 5 | Bóng đổ đúng hình + bóng tiếp xúc; chân chạm đất; không lơ lửng, không xuyên; tay cầm thì cầm thật; ngồi không thò chân xuyên ghế | ảnh cắt chân, tay | |
| 6 | Mặt về máy, không ai bị cắt hay che, chừa vùng phụ đề, cỡ người đúng loại cảnh | đo trên khung | |
| **Diễn** | | | |
| 7 | Khung xương hợp lý: không chéo tay nhầm, khuỷu không gập ngược, tay không chui vào thân, chân không trượt | dải khung | |
| 8 | Cử chỉ chính có lấy đà / ra đòn / dừng, khớp một cử chỉ của clip mẫu | dải của mình trên dải mẫu | |
| 9 | ≥ 2 nhân vật đổi tư thế mỗi giây; không quãng nào > 10 kh không có cử chỉ chủ ý | đếm theo giây | |
| 10 | Nghỉ mềm, khác nhau theo nhân vật; không run; không tượng | đường đầu của 3 nhân vật | |
| 11 | Cười và sống như clip mẫu (tư thế + nhún) | dải khung | |
| 12 | Gag đọc được; thế giới phản ứng với hiệu ứng | khung gag | |
| **Máy quay** | | | |
| 13 | Mượt, xa → gần, một quỹ đạo mỗi đoạn, không chết máy, không rung, không zoom gắt (trừ khung chuyển cảnh có chủ ý) | `smooth_camera.py --allow ...` PASS | |
| 13a | Góc có chủ ý (thấp khi đe doạ, qua vai khi nhìn nhau); nhân vật di chuyển có lý do | một dòng lý do mỗi lần chạy máy | |
| 13b | Vật và người có trọng lượng: lấy đà, cung, vượt quá, dừng; đồ cầm không che mặt | dải khung | |
| 14 | Độ động mỗi cửa sổ ≥ p10 mẫu; 3 giây đầu ≥ trung vị; khung 0 đã chuyển động và dùng làm ảnh bìa được | `still_frame.py` FAILS 0 | |
| 15 | Mỗi 1–1,5 giây có thứ mới để nhìn | bảng từng giây | |
| 15a | Tỉ lệ cỡ cảnh toàn/trung/cận/đặc tả đúng luật kênh; ~2 giây một khung | đếm trên bảng phân cảnh | |
| 15b | Đủ 6 kỹ thuật chuyển cảnh ở đúng chỗ đã ghi trong bảng | khung trước/giữa/sau mỗi chỗ | |
| **Bối cảnh, màu, ánh sáng** | | | |
| 16 | Màu từng chất liệu (đá, gỗ, vàng, da khi sáng và trong bóng) theo luật màu kênh; không tím, không hồng bẩn | Lab 3 mẫu mỗi chất liệu + công cụ đo màu | |
| 17 | Chiều sâu: tiền cảnh tối (chỉ khi có thật), người sáng, hậu cảnh sáng hơn lạnh hơn; sương theo khoảng cách | L50 ba lớp so với mẫu | |
| 18 | Bóng có cạnh, tiếp xúc, tối ở góc, mái hiên, xà, chân tường | ảnh cắt 1:1 | |
| 19 | Đèn ấm nổi (lõi L ≥ 85, quầng, vũng sáng); ánh sáng đổi theo cảnh | đo + ảnh cắt cạnh mẫu | |
| 20 | Kết cấu và chất liệu vẽ: mối nối, ván, gờ, cạnh; không trơn, không nhựa | ảnh cắt tường cạnh mẫu | |
| 21 | 6–10 chi tiết nhỏ mỗi khung; không trống; xà, bụi, khói khi mẫu có | danh sách mỗi khung | |
| 22 | Ngoài trời: trời, cỏ, cây, mặt nhà, sương, tia nắng ngang mẫu | đặt cạnh nhau | |
| 23 | Vật chính của truyện đúng và nhận ra được dù nhỏ | cạnh ảnh thật | |
| 23a | Mọi đạo cụ đúng thời đại, nguyên vẹn (trừ khi kịch bản cần vỡ), đặt trên dốc không lún; mẫu CC0 đã render thử | ảnh soát mẫu + khung | |
| **Giọng và truyện** | | | |
| 24 | Mỗi nhịp đúng chữ (±2 kh); thấy gì nghe nấy; manh mối thấy trước khi giải thích | độ lệch từng nhịp | |
| 24a | Tắt tiếng vẫn hiểu: 1 giây biết chuyện gì và cái gì bị đe doạ; một thứ để nhìn mỗi đoạn | thử tắt tiếng 1 giây | |
| 24b | Mỗi lần xoay, cử chỉ, zoom, hiệu ứng có lý do; không gì thêm vào cho đủ hàng | một dòng lý do mỗi nhịp | |
| 24c | Giọng cố định của kênh, không thẻ biểu cảm, không câu nào > ~5 âm tiết/giây; tổng < 59 giây | faster-whisper + bảng âm tiết | |
| 25 | Vòng lặp: câu cuối quay về câu đầu, khung cuối khớp khung 0 | cặp khung | |
| 25a | Phụ đề Be Vietnam Pro cỡ 84, đúng dấu tiếng Việt; tên kênh "Bủ Tò Mò" góc trên trái; ảnh bìa đúng dấu | ảnh cắt | |
| 25b | Âm thanh ~−13 LUFS, nhạc dưới giọng ~20 LU, tiếng động ~3/giây; ghi công CC BY trong `seo.md` | đo ebur128 | |
| **Phán xét** | | | |
| 26 | Nguyên khung cạnh khung mẫu cùng cỡ: "có thể là của họ"; tự gọi tên chỗ hỏng | ảnh ghép cạnh khung mẫu | |
| 27 | Chuyển động đã được NHÌN (dải mỗi 0,5 giây) cạnh mẫu trước khi gửi | ghi trong nhật ký tiến độ | |
