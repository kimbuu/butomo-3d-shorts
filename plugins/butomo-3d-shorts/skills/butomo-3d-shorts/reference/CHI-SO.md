# Chỉ số phong cách (mục tiêu đo được)

Số gốc đo từng khung trên clip mẫu ở 30 fps; số khung dưới đây đã đổi sang **24 fps** (×0,8, làm tròn).
Đo lại trên thư mục clip mẫu của bạn khi có thể (bước 1). Màu là CIELAB (L 0–100), đo trên bản thu nhỏ 320×180.

## Màu và ánh sáng
| Mục | Mục tiêu |
|---|---|
| Độ sáng chung | L50 (trung vị) ≥ 52; L5 (5 % tối nhất) 3–18; L95 ≥ 88 |
| Độ rực màu | chroma p90 ≥ 52 (bản grade tốt nhất: 68) |
| Điểm sáng | 2–5 % điểm ảnh có L > 90 (bóng loáng trên kim loại, kính, sơn mài, ánh sáng cố định trên nhân vật) |
| Bóng | tím chàm, đậm màu, không xám, không xanh đen (b* của bóng ~ −2, không bao giờ < −10) |
| Đèn | lõi L ≥ 85, có quầng, vũng sáng ấm trên sàn (b* cao hơn xung quanh +15 đến +25) |
| Chiều sâu | tiền cảnh tối làm khung (chỉ khi thật có vật ở đó), nhân vật sáng, hậu cảnh sáng hơn và lạnh hơn; sương CHỈ theo khoảng cách |
| Bão hoà | ~0,65 ngoài trời, ~0,38 trong nhà (HSV trung bình vùng có màu) |
| Chi tiết | 6–10 chi tiết nhỏ mỗi khung; chất liệu 3–5 tông; mối nối, gờ, cạnh vát |
| Mặt | trắng, sáng; tối đa 3 tông da trên một mặt; má hồng; một vệt sáng cố định |

**Xung đột ấm/lạnh — luật kênh thắng.** Clip mẫu gốc grade ấm (b* trung bình ~+16 trong nhà). Người dùng đã chê
ám vàng (16/12/2026) và chốt tông của `reference clip/9.mp4`: sáng TB ~0,44, cháy trắng < 6 %, bão hoà ≥ 0,35,
độ ấm (R−B) −0,20…−0,04, đo bằng công cụ đo màu của dự án. Giữ vũng sáng đèn ấm ở chỗ có đèn, nhưng tổng thể theo luật kênh.
Không fit LUT theo một khung (hỏng màu lá); dùng grade toàn cục: điểm đen, gain, gamma, bão hoà, bóng không xanh.

Đo nhanh (Python): `cv2.cvtColor(img, cv2.COLOR_BGR2LAB)`, rồi L×100/255, a−128, b−128, lấy phân vị.

## Khung hình
| Mục | Mục tiêu |
|---|---|
| Cảnh truyện | người đủ thân cao 25–50 % khung, thấy sàn và xung quanh, máy gần tầm mắt |
| Thoại | người 34–44 % chiều cao; đầu 15–28 % chiều ngang |
| Mở đầu | nhân vật chính đủ lớn ở khung 0 (25–60 % chiều cao); một thứ để nhìn |
| Phụ đề | dải phụ đề không đè mặt (Bủ Tò Mò: y ≈ 0,58, cỡ 84) |
| Tỉ lệ cỡ cảnh (luật kênh) | toàn ~30 %, trung ~30 %, cận 15–20 %, đặc tả 20–25 %; ~2 giây một khung |

## Diễn (24 fps)
| Mục | Đo được |
|---|---|
| Động tác nhanh (vung rìu) | lấy đà 3–5 kh → đỉnh 1 kh → cung có vệt nhoè 1 kh → chạm → giữ 3–6 kh; mảnh vụn ~8 kh |
| Việc lặp lại ở mở đầu | một nhát rìu mỗi ~14 kh, một xẻng mỗi 6–8 kh |
| Cử chỉ | mở mắt trước 1 kh; động tác ~5 kh, chậm dần; vượt quá rồi dừng trong 6–8 kh; đổi nét mặt lúc chớp mắt |
| Phản ứng | người khác trễ 0,2–0,3 giây (5–7 kh); phản ứng dây chuyền ở +2, +4–6 và +21 kh phía sau |
| Mặt | đổi trong 1 kh rồi giữ; nhân vật chính ở mở đầu đổi mặt mỗi 5–8 kh và nhìn ống kính |
| Đồ bay | cung chữ U vượt quá 25–30 %; mũ bay lâu gấp 3–4 lần lúc rơi |
| Nhịp | thứ mới mỗi ~14 kh (0,5–0,6 giây); mọi hành động chính trong ±1–2 kh của chữ nhấn |
| Miệng | chỉ mấp máy khi nhân vật nói thoại, sớm hơn tiếng 1 kh; dưới lời Bủ dẫn chuyện thì giữ nét mặt |
| Va chạm | 3 bậc: bụi + nét gạch; 1 kh hình sao + 4 kh rung của VẬT; một khung trắng mỗi video ở cao trào |
| Đi bộ | chu kỳ 0,53 giây; pha = quãng đường / 0,6 m; gối cong, nhún |
| Sống | không lặp thở, không run; tư thế bật-rồi-dừng (1 kh bật, 5–6 kh nảy) |

## Máy quay (đo bằng optical flow trên nền, px ở bề ngang 1080)
| Mục | Đo được |
|---|---|
| Cắt cứng 8 giây đầu | 0–1; chuyển cảnh đi XUYÊN thế giới (qua cửa sổ, dưới sàn) hoặc hoà 2–3 kh. Kênh: thêm 6 kỹ thuật chuyển cảnh |
| Chạy máy | "quả chuông" 18–59 kh: tăng tốc, MỘT đỉnh, giảm tốc (13/15 lần chạy chỉ một đỉnh) |
| Khung đứng yên (< 1,9 px/kh ở 24 fps) | 9–17 % |
| Nghỉ | không bao giờ chết máy: khi diễn là trọng tâm, đẩy chậm +0,09 đến +0,16 % zoom mỗi khung; nghỉ chết dài nhất 10 kh |
| Nhấn | tối đa 1 khung +1,7 đến +2,7 % zoom ở va chạm thật |
| Hướng | xa → gần (người 15 % → 45 % chiều cao trong 18 kh, hoặc 25 % → 60 % trong 38 kh), rồi lùi ra lộ hậu quả |
| Cú chạy lớn | CHÍNH LÀ cú lộ, rơi đúng danh từ khoá của câu |
| Góc | cao để kể tình huống ở một nơi; thấp cho việc dùng sức; tầm mắt cho phản ứng |

## Độ động (checks/still_frame.py, 29 đoạn mở đầu của clip mẫu)
| Cửa sổ | p10 | trung vị |
|---|---|---|
| 1 giây | 5,27 | 12,23 |
| 0,5 giây | 4,17 | 12,04 |
Luật: mọi cửa sổ ≥ p10; 3 giây đầu mọi cửa sổ ≥ trung vị. Thế giới ít chi tiết cho điểm thấp hơn với cùng chuyển động:
thêm chất liệu và diễn, không bao giờ thêm rung.
