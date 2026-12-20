# Câu lệnh mẫu (chép, dán, sửa chỗ trong [ngoặc])

Mở đầu mỗi phiên:
> Dùng skill butomo-3d-shorts. Đọc SKILL.md, PROMPTS.md, reference/CHI-SO.md và reference/CONG-KIEM.md trước. Truyện của tôi: [một đoạn].

## Bước 1 - Đo clip mẫu
> Clip mẫu ở [thư mục]. Lấy khung nguyên, không cắt, cho mọi loại cảnh truyện cần: mặt cận, [nơi chính], đêm, cây, đám đông. Đo sáng, độ rực, độ tối bóng, so với reference/CHI-SO.md. Rồi chạy checks/still_frame.py ref trên thư mục đó.

> Từ giờ xét mọi khung mình làm ngay cạnh khung mẫu tương ứng, cùng cỡ. Không đứng nổi ở đó thì đừng cho tôi xem.

> Trước khi dựng [đám đông / triều đình / chợ], đếm xem clip mẫu thật ra dùng mấy nhân vật và lặp lại họ thế nào.

## Bước 2 - Một bảng cho cả clip
> Chuyển kịch bản thành một bảng (templates/BANG-PHAN-CANH.md): mỗi khung, cỡ cảnh, thấy gì, chữ mà mỗi gag rơi vào, chuyển cảnh, SFX. Gắn gag vào chữ, không vào giây. Đánh dấu đủ 6 kỹ thuật chuyển cảnh.

> Khớp kịch bản theo giọng Bủ, không ngược lại. Cắt chữ cho vừa [59] giây mà không tăng tốc quá 3 %.

> Mở GHI-CHU.md: danh sách đánh số mọi lời tôi dặn. Soát mọi khung với cả danh sách trước khi cho tôi xem.

## Bước 3 - Dựng thế giới một lần
> Dựng [nơi] thành các hàm nhỏ dùng lại được trong *lib.py: sàn, tường, cột, đèn, đạo cụ. Đạo cụ lấy mẫu có sẵn Poly Haven trước, render thử từng mẫu, loại đồ sai thời đại và đồ vỡ. Bối cảnh kín.

> Ánh sáng phẳng. Đừng chỉnh lặt vặt. So với khung mẫu và nói bằng số họ đang làm gì mà mình chưa làm, rồi làm đúng cái đó.

> Màu xám hay cả cảnh bị một màu phủ: tone mapping trung tính, nắng và đèn phụ trắng ấm sạch, không phủ preset màu. Đo lại màu.

> Mỗi đèn là đèn thật, có vũng sáng ấm và bóng thật. Bóng ngả tím, không xám.

> Thêm một lượt hoàn thiện chung cho mọi bối cảnh: sương chỉ theo khoảng cách, bụi bay trong vệt sáng.

> So [vật chính] với ảnh thật. Không giống thì không đưa vào.

## Bước 4 - Nhân vật
> Nhân vật dạng thẻ: đầu luôn quay về máy, thân xoay như cánh cửa, mặt nhận bóng từ đèn thật, vệt sáng cố định ở mọi khung. Giữ stick man chân tay que dài.

> [Đám lính] cùng một mặt. Cùng đồng phục, [8] mặt khác nhau. Hai người cạnh nhau không bao giờ giống hệt.

> Động tác của [nhân vật] trông sai. Trước khi đụng tới chuyển động, soát tư thế: có gì bị đảo, chéo hay gập ngược không?

## Bước 5 - Diễn và máy quay
> Viết diễn cho gag này trước khi dựng (templates/DIEN-GAG.md): ai làm gì, từng khung, có lấy đà, ra đòn, vượt quá, dừng, và ai phản ứng trễ mấy khung.

> Luật: không xoay người chỉ để trông có khối. Mỗi lần xoay cần lý do trong cảnh. Không có thì bỏ.

> Mở đầu: khung 0 đã giữa hành động, một nhân vật chính làm việc tay chân lặp lại, nhìn ống kính. Máy đẩy một lần mượt từ xa vào gần và lộ [cái bị đe doạ] đúng chữ "[chữ]".

## Bước 6 - Bài kiểm (và kiểu ăn gian cần canh)
> Chạy checks/still_frame.py và checks/smooth_camera.py (ghi --allow cho các khung chuyển cảnh có chủ ý) trên [clip]. Cho tôi xem số và dải 1 khung mỗi 0,5 giây cạnh clip mẫu.

> still_frame thấp. Đừng thêm rung máy hay zoom. Máy của họ không bao giờ rung: mỗi lần chạy tăng tốc, đỉnh một lần, rồi chậm lại. Lấy chuyển động từ diễn: hành động to hơn của nhân vật chính và phản ứng của người khác.

> [Mô tả lỗi]. Sửa, rồi biến nó thành luật trong GHI-CHU.md và, nếu đo được, thành bài kiểm chạy trên mọi clip.

Câu sửa lỗi đã giải quyết vấn đề thật:
> Thùng gỗ trong cảnh tuyết hiện màu đen như thùng sắt. Tìm vì sao (vật liệu ảnh vân gỗ ra đen trong cảnh này) và đổi sang vật liệu gỗ trơn, render thử lại.

> Đạo cụ [tên mẫu] hoá ra là [đồ vỡ / đồ hiện đại]. Render ảnh soát của mọi mẫu đã dùng, thay hết mẫu sai thời đại.

> Đồ trên dốc bị lún nửa thân. Đặt theo điểm cao nhất dưới đáy vật.

## Bước 7 - Âm thanh và màu
> Ghim mỗi tiếng động vào một khung, khoảng 3 tiếng/giây, tiếng thật Freesound. Nhạc theo chủ đề, dưới giọng ~20 LU. Phụ đề theo chữ, cỡ 84, luôn bật.

> Tôi tự chỉnh màu khung này và thích hơn. Đo bản của tôi (tương phản, bão hoà, độ ấm, màu bóng) và lưu thành grade mà mọi clip sau bắt đầu từ đó.

## Bước 8 - Cổng kiểm
> Điền reference/CONG-KIEM.md cho [clip], có bằng chứng từng dòng. Tự nhìn dải chuyển động. Trượt dòng nào thì sửa trước khi gửi tôi. Rồi nói thẳng chỗ nào clip mẫu vẫn hơn.
