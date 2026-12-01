# Báo cáo ảnh sinh bằng AI

**Họ và tên:** Đinh Tuấn Thành

**Mã sinh viên:** 2A202603231

**Bài thực hành:** Day 17 – Dữ liệu mô phỏng và ảnh AI

## Công cụ và kết quả

Phần này bổ sung các tình huống còn thiếu ở lô CARLA, gồm trẻ em sau xe buýt, đêm mưa, ngõ hẹp, sương mù/ngược sáng và đường đông giờ tan tầm. Ảnh được tạo bằng công cụ `image_gen.imagegen` tích hợp trong Codex. Codex cũng hỗ trợ rà ảnh, đặt box, xuất XML và biên soạn báo cáo.

- Ngày thực hiện: **01/12/2026**, theo múi giờ Asia/Bangkok.
- Có **21 lần yêu cầu tạo ảnh**. Trong đó, 20 lần trả về ảnh và một yêu cầu G1 ban đầu bị hệ thống từ chối, không nhận được ảnh để dùng.
- Số ảnh sinh thành công: **20**; giữ lại: **20**; loại do lỗi nặng sau khi nhận ảnh: **0**.
- Ảnh được lưu PNG ở kích thước gốc **1672×941 px**, gần tỉ lệ 16:9. Mỗi ảnh được sinh riêng, không phải các frame liên tiếp của một video.
- Công cụ không trả về ID model cụ thể và seed, nên báo cáo chỉ ghi tên công cụ thực tế đã dùng.

Ảnh nằm trong [`ai_images/`](../ai_images/), nhãn ở [`boxes.xml`](../ai_images/boxes.xml), còn prompt nguyên văn của 20 ảnh nằm trong [`prompts.json`](../ai_images/prompts.json).

## Phân bố kịch bản và prompt

| Nhóm | Nội dung | File | Số giữ |
|---|---|---|---:|
| G1 | Trẻ em xuất hiện từ sau xe buýt đỗ, có cả pha đã lộ và còn bị che | `g1_01.png`–`g1_04.png` | 4 |
| G2 | Đêm mưa, người băng qua đường, đường ướt phản sáng | `g2_01.png`–`g2_04.png` | 4 |
| G3 | Ngõ hẹp ban ngày, người đi bộ và xe đỗ | `g3_01.png`–`g3_04.png` | 4 |
| G4 | Ba cảnh sương mù và một cảnh ngược sáng | `g4_01.png`–`g4_04.png` | 4 |
| G5 | Giờ tan tầm, nhiều xe nối đuôi và người hai bên đường/qua đường | `g5_01.png`–`g5_04.png` | 4 |
| Tổng | Đủ 5 nhóm, mỗi nhóm ít nhất 4 ảnh | | **20** |

Các prompt dùng tiếng Anh, mô tả rõ góc nhìn dashcam, bối cảnh Việt Nam, ánh sáng và vật thể muốn có. Bảng dưới là ví dụ của mỗi nhóm. Prompt đầy đủ cho từng ảnh được lưu trong [`prompts.json`](../ai_images/prompts.json), gồm cả các yêu cầu về góc máy và chi tiết cần tránh.

| Nhóm | Ví dụ phần mô tả cảnh đã dùng |
|---|---|
| G1 | `A child in a yellow school shirt emerging into view from behind the rear of a parked blue bus on the left, at the edge of a sidewalk on a Vietnamese residential street. A white compact car parked far right. Soft morning light, stationary dashcam.` |
| G2 | `Hanoi street at night in heavy rain. Two adults in raincoats crossing a zebra crossing, one cream bus stopped on the right, a white sedan stopped on the left. Wet asphalt reflections, visible rain streaks, street lamps.` |
| G3 | `A narrow Vietnamese residential alley in bright morning light, three adults walking near two parked cars, one white hatchback on left and one dark sedan on right, potted plants and metal gates.` |
| G4 | `Strong low sun directly ahead on a Vietnamese urban road at golden hour. Cream bus stopped right and two compact cars ahead left. Two adults walking along the right roadside, dark silhouettes with rim lighting, believable windshield glare.` |
| G5 | `Vietnamese city junction during late afternoon rush hour, a yellow city bus ahead left and four compact cars in queues, four adults crossing at zebra crossing in front of the stopped traffic. Dense urban facades and utility wires, realistic partial occlusions, no tiny distant crowd.` |

Trong mỗi nhóm, các ảnh thay đổi màu xe, balo, vị trí xe buýt, ánh sáng hoặc số người. Với G1, có ảnh trẻ còn bị che và có ảnh trẻ đã đi ra trước xe. Mình giữ cả hai dạng để có nhiều pha của tình huống, nhưng nhóm này vẫn cần thêm ảnh người mới ló ra nếu muốn tập trung vào che khuất nặng.

## Nhận xét các ảnh giữ lại

Khi chọn ảnh, mình ưu tiên đúng góc nhìn từ xe, nhận ra được người và phương tiện, không có lỗi hình thể nặng ở vật thể chính. Các ảnh giữ lại vẫn có những điểm chưa tốt như dưới đây.

| Ảnh | Nhận xét |
|---|---|
| [g1_01](../ai_images/g1_01.png) | Xe buýt kem đỗ bên phải, trẻ mang balo đỏ đã bước ra khá rõ; bên trái có xe xanh. Giữ ảnh cho pha người đã lộ toàn thân, chưa phải ca bị che nhiều. |
| [g1_02](../ai_images/g1_02.png) | Trẻ áo vàng ló ra ở đuôi xe buýt xanh, một phần cơ thể còn bị che. Xe buýt bị cắt mép trái và mép trên. Ảnh này bổ sung được ca che khuất và cắt khung. |
| [g1_03](../ai_images/g1_03.png) | Trẻ mang balo xanh đi qua đầu xe ở vạch sang đường, hình thể khá rõ. Chữ trên xe và biển số vẫn là nội dung AI tạo, không nên dùng như chữ thật để huấn luyện OCR. |
| [g1_04](../ai_images/g1_04.png) | Trẻ áo xanh còn khuất một phần sau đuôi xe buýt vàng; cây cũng che xe ở phía phải. Khi gán box chỉ lấy phần nhìn thấy, không đoán vị trí chân đang khuất. |
| [g2_01](../ai_images/g2_01.png) | Hai người mặc áo mưa đi giữa xe trắng và xe buýt kem. Vệt mưa và đường ướt rõ hơn lô CARLA, nhưng đèn xe xa dễ lẫn với vùng phản sáng trên đường. |
| [g2_02](../ai_images/g2_02.png) | Có người cầm ô đỏ, người mặc áo mưa vàng và một số người ở quán bên trái. Ảnh cần rà cả người ở nền, không chỉ hai người chính giữa đường. |
| [g2_03](../ai_images/g2_03.png) | Ba người cầm ô băng qua, xe buýt ở xa và nhiều đèn xe phía sau. Mưa làm các vật nhỏ khó phân biệt, nên những box hậu cảnh phải xem ở ảnh gốc. |
| [g2_04](../ai_images/g2_04.png) | Hai người cầm ô đi giữa hai xe con; xe bên phải che một phần xe buýt. Có hình hành khách qua kính, nhưng nhóm nhãn người trong bài tập trung vào người đi bộ và người lái xe hai bánh. |
| [g3_01](../ai_images/g3_01.png) | Hai người đi giữa xe bạc bên trái và xe đỏ bên phải. Nhà, cây và dây điện tạo được cảm giác ngõ Việt Nam. Bố cục khá sạch và cân đối, chưa có nhiều tình huống bất ngờ. |
| [g3_02](../ai_images/g3_02.png) | Ba người đi giữa hai xe đỗ, có chỗ người và xe chồng hình nhau. Bóng cây khá rõ. Mỗi người được tách thành một box riêng. |
| [g3_03](../ai_images/g3_03.png) | Hai người cầm đồ đi giữa xe sedan và xe van, mặt đường còn ướt. Xe van được gán lớp `car` theo hướng dẫn của bài. |
| [g3_04](../ai_images/g3_04.png) | Người đội nón và người đeo túi đi giữa hai xe nhỏ. Phía xa có người lái xe hai bánh quá nhỏ để gán ổn định. Bố cục vẫn hơi giống các ảnh ngõ còn lại. |
| [g4_01](../ai_images/g4_01.png) | Xe buýt, xe con và hai người bên phải đều giảm tương phản trong sương. Vẫn nhận ra hình dáng các vật thể chính; không đánh dấu bị che chỉ vì ảnh mờ do sương. |
| [g4_02](../ai_images/g4_02.png) | Xe buýt xanh và xe trắng trong sương, hai người ở hai lề đường. Ảnh đáp ứng nhóm sương mù, nhưng đường còn trống nên chưa có thêm yếu tố đông xe. |
| [g4_03](../ai_images/g4_03.png) | Mặt trời thấp gây lóe sáng, hai người cạnh xe buýt gần thành bóng tối. Giữ ảnh cho tình huống ngược sáng; hiệu ứng lóe sáng nhìn đẹp nhưng chưa được kiểm chứng bằng mô hình camera thực. |
| [g4_04](../ai_images/g4_04.png) | Xe buýt vàng, xe xám và hai người bên trái hiện trong sương dày. Các vật chính còn đủ rõ để gán box, nhưng không biết chính xác tầm nhìn bao nhiêu mét. |
| [g5_01](../ai_images/g5_01.png) | Nhiều xe nối đuôi, có xe buýt xanh và người hai bên phố lúc chiều. Một số người và xe chỉ lộ một phần. Biển hiệu nhìn khá thật nhưng vẫn là nội dung tổng hợp. |
| [g5_02](../ai_images/g5_02.png) | Xe buýt trắng và nhiều xe con chiếm phần lớn mặt đường. Có thêm người ở hai bên và người lái xe hai bánh đủ lớn để gán. Những phần cơ thể bị xe che không được vẽ thêm. |
| [g5_03](../ai_images/g5_03.png) | Đường sau mưa có phản sáng từ đèn phanh, người qua đường và xe buýt bị cắt ở mép phải. Không gán lại vật thể trong bóng phản chiếu. |
| [g5_04](../ai_images/g5_04.png) | Bốn người đi qua vạch trước hàng xe và xe buýt vàng. Có nhiều xe bị che cần tách box riêng. Tư thế người và cách xếp xe vẫn hơi có cảm giác được sắp đặt. |

## Gán nhãn và kiểm tra

Bộ ảnh có **132 box: 60 person, 53 car và 19 bus**. Nhãn được đặt theo ảnh RGB, xuất dạng **CVAT for images 1.1**, tên task `Day17-ai-images`. Tọa độ trong XML dùng kích thước ảnh gốc. Số vật thể có thể nhiều hơn số nêu trong prompt vì công cụ tự thêm chi tiết hậu cảnh; các vật đủ rõ và đủ lớn vẫn được gán nhãn.

**Bounding box (box)** là khung chữ nhật bao đối tượng. Hai thuộc tính cần phân biệt là **occluded** (bị vật khác che) và **truncated** (bị cắt ở mép ảnh). Các tên lớp và thuộc tính trong XML được giữ nguyên để khớp với công cụ gán nhãn.

Các quy tắc được áp dụng:

- `person` gồm người đi bộ và người đang lái xe hai bánh. `car` gồm xe con, xe tải, xe van; `bus` gồm xe buýt và xe khách. Không gán box cho xe máy, xe đạp.
- Mỗi vật có một box, bao sát phần còn nhìn thấy. Bỏ qua vật quá nhỏ, khoảng dưới 20×20 px, thay vì cố đoán hình dạng.
- `occluded=1` khi vật bị một vật khác che. Tối, mưa hoặc sương mù làm khó nhìn nhưng không tự động có nghĩa là bị che. `truncated=true` dùng khi vật bị cắt bởi biên ảnh.
- Ô, túi và balo không có lớp riêng. Box người không mở rộng theo cả tán ô; quần áo mưa vẫn thuộc hình thể người. Bóng phản chiếu không được gán thành một vật thể khác.

Box đã được vẽ lại lên cả 20 ảnh để rà, sau đó chỉnh một số nhãn nhỏ ở hậu cảnh. XML cũng đã được đọc lại bằng công cụ của repo để kiểm tra tên ảnh, kích thước, lớp và tọa độ trong biên. Kiểm tra bằng mã giúp phát hiện lỗi định dạng, còn độ sát và đủ của box vẫn phải xem trên ảnh.

Có thể kiểm tra và mở lại nhãn bằng hai lệnh sau, chạy từ thư mục repo:

```powershell
.\.venv\Scripts\python.exe -X utf8 scripts/validate_submission.py
.\.venv\Scripts\python.exe -X utf8 scripts/label_ai.py --resume ai_images/boxes.xml
```

Sau đó mở `out/label_ai.html`. Nếu sửa nhãn, tải XML và lưu lại thành `ai_images/boxes.xml`. Cần giữ nguyên tên và danh sách ảnh, hoặc cập nhật XML tương ứng khi thay ảnh. Tham số `-X utf8` giúp lệnh in tiếng Việt trên Windows không bị lỗi mã hóa.

## Lỗi thường gặp và so sánh với CARLA

Điểm dễ thấy là chữ và biển số có thể trông hợp lý khi nhìn nhanh nhưng không phải dữ liệu thật. Chi tiết người, xe ở xa đôi lúc hòa lẫn, còn ánh đèn và phản xạ dễ bị nhầm với vật thể. Xe buýt và mặt tiền phố cũng có xu hướng lặp giữa các ảnh. Với G1, một số trẻ đã lộ toàn thân, nên bộ ảnh vẫn chưa có nhiều trường hợp chỉ vừa ló ra sau xe.

Ở các vật thể chính, chưa thấy lỗi nặng như thừa chi rõ ràng hoặc thân xe vỡ hình đến mức phải loại ảnh. Tuy nhiên, không thể chỉ dựa vào việc ảnh trông đẹp để cho rằng ảnh đúng về hình học. Số người và xe trả về cũng không luôn đúng như prompt, nên nhãn phải theo ảnh thực tế.

| Nội dung | Ảnh AI trong bài | Lô CARLA đã review |
|---|---|---|
| Bối cảnh | Có ngõ, nhà phố, dây điện và xe đỗ gợi Việt Nam | Cùng mẫu xe buýt và người chính xuất hiện nhiều lần |
| Ánh sáng, thời tiết | G2 có mưa rõ, G4 có sương và ngược sáng | Đường thường bóng nhưng khó thấy mưa; có nhiều cảnh hầm và dưới cầu |
| Hình học | Vật chính dễ nhận ra, nhưng chi tiết xa và hiệu ứng sáng có thể sai | Một số xe có cảm giác nổi hoặc giao với vỉa hè, nhưng có dữ liệu mô phỏng để kiểm tra |
| Nhãn | Box đặt theo ảnh, không có mask chuẩn hay visibility từ hình học | Có instance mask, class mask, số pixel nhìn thấy và visibility |
| Khả năng làm lại | Điều khiển tương đối bằng prompt, không có seed và ID model được trả về | Có thể đặt camera, thời tiết, seed và đối tượng khi chạy lại mô phỏng |

Theo mình, ảnh AI giúp bổ sung nhanh bối cảnh và điều kiện nhìn còn thiếu, còn CARLA có lợi thế về nhãn và khả năng kiểm soát cảnh. Hai nguồn có thể bổ sung cho nhau, nhưng cần kiểm tra riêng chất lượng từng nguồn. Bài này chưa huấn luyện mô hình hay đo độ chính xác, nên chưa có cơ sở nói thêm ảnh AI sẽ cải thiện kết quả. Nếu dùng tiếp, cần đánh giá trên ảnh thật và tránh chia các cảnh quá giống nhau vào cả tập huấn luyện lẫn kiểm tra.
