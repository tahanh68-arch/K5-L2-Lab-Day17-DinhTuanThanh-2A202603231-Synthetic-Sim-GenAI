# Báo cáo review lô ảnh CARLA

**Họ và tên:** Đinh Tuấn Thành

**Mã sinh viên:** 2A202603231

**Bài thực hành:** Day 17 – Dữ liệu mô phỏng và ảnh AI

Báo cáo này đối chiếu 30 ảnh được chọn với [kịch bản S-01](../SCENARIO.md). Nhận xét dựa trên ảnh gốc, ảnh vẽ nhãn và số liệu trong `labels_carla/objects.json`. Có sử dụng Codex hỗ trợ đọc dữ liệu, kiểm tra nhãn và biên soạn báo cáo.

Trong báo cáo, **bounding box (box)** là khung chữ nhật bao đối tượng; **mask** là vùng pixel thuộc đối tượng trong ảnh segmentation. **Visibility** là tỉ lệ pixel nhìn thấy so với diện tích chiếu khi đối tượng không bị che. Khi đề xuất cấu hình, **seed** dùng để khởi tạo ngẫu nhiên và **FOV** là góc nhìn của camera.

Khi xem ảnh, mình tập trung vào ba việc: cảnh có giống tình huống đêm mưa trước xe buýt không, nhãn có khớp phần nhìn thấy không, và nên thay gì ở lần sinh sau. Box quá nhỏ, khoảng dưới 20×20 px, được đề xuất lọc; đối tượng lớn nhưng bị che có thể giữ làm ca khó. Nếu `bbox_xywh=null` và visibility bằng 0 thì đối tượng không có pixel nhìn thấy, không phải nhãn bị thiếu. Những đề xuất lọc trong báo cáo chưa làm thay đổi nhãn CARLA gốc.

## 01. 0043cbf5.png

![0043cbf5.png](../data/class_pack/road/qc/rgb/0043cbf5.png)

![nhãn 0043cbf5.png](../labels_carla/overlay/0043cbf5.png)

- Hiện trạng: Xe buýt chắn gần hết đường, còn người mặc đồ nâu đi ngang trước nửa phải thân xe. Trời tối nhưng người và mặt đường vẫn khá sáng. Mình chưa thấy rõ hạt mưa; bánh xe nhìn hơi giống đang nổi nên cảnh chưa tự nhiên.
- Nhận xét nhãn: Box người bao đủ đầu và chân, mask tách được người khỏi thân xe. Người có visibility 1, tức là đã lộ toàn thân. Vì vậy ảnh đúng bố cục người trước xe buýt của S-01, nhưng chưa thể hiện được lúc người còn bị che.
- Cần cải thiện kịch bản: Kiểm tra lại độ cao đặt xe và cho xe ổn định trước khi chụp. Có thể thử thêm mưa ở mức 65–80, rồi so với mức 42 của kịch bản để xem dấu hiệu mưa có rõ hơn không.

## 02. 097fbf54.png

![097fbf54.png](../data/class_pack/road/qc/rgb/097fbf54.png)

![nhãn 097fbf54.png](../labels_carla/overlay/097fbf54.png)

- Hiện trạng: Cây bên trái che một phần mái và cửa sổ sau của xe buýt. Người đã đi gần tới đầu xe bên phải, cạnh tường đá. Đèn đường và mặt đường bóng tạo cảm giác đêm ẩm, nhưng mưa chưa rõ; vị trí xe sát cây và vỉa hè cũng hơi gượng.
- Nhận xét nhãn: Mask xe buýt chừa đúng phần cây che. Visibility của xe là 0.938, còn người là 1. Người đứng chồng lên hình xe buýt nhưng vẫn thấy toàn thân, nên không cần đánh dấu người bị che trong ảnh này.
- Cần cải thiện kịch bản: Dịch xe ra khỏi vị trí gốc cây, kiểm tra va chạm với vỉa hè. Nên lấy thêm vài frame sớm hơn, lúc người còn bị đầu xe che khoảng 30–60%.

## 03. 1351ff43.png

![1351ff43.png](../data/class_pack/road/qc/rgb/1351ff43.png)

![nhãn 1351ff43.png](../labels_carla/overlay/1351ff43.png)

- Hiện trạng: Đây là giao lộ khá rộng, có hai cột đèn và dãy nhà trắng bên phải. Người đi trước nửa trái xe buýt, thấy rõ toàn thân. Đường vắng, dấu hiệu mưa ít và xe vẫn có cảm giác chưa chạm hẳn mặt đường.
- Nhận xét nhãn: Box người 40×120 px bao đủ cơ thể, visibility 0.999. Khoảng nền giữa hai chân nằm trong box là bình thường; phần mask mới cần bám sát người. Hai đối tượng chính đều có nhãn.
- Cần cải thiện kịch bản: Cho thêm xe chạy qua vùng camera nhìn thấy, thay vì chỉ tăng số xe trên bản đồ. Bổ sung các frame người vừa ló ra ở đầu xe để sát tình huống bị che khuất hơn.

## 04. 1ec8b76a.png

![1ec8b76a.png](../data/class_pack/road/qc/rgb/1ec8b76a.png)

![nhãn 1ec8b76a.png](../labels_carla/overlay/1ec8b76a.png)

- Hiện trạng: Cây lớn bên trái che một phần đuôi xe buýt. Người đi gần bánh sau, còn một xe con đỏ xuất hiện bên phải. Ảnh có thêm giao thông so với nhiều ảnh khác, nhưng vẫn khó thấy mưa rõ.
- Nhận xét nhãn: Mask xe buýt không tô vào thân cây. Xe đỏ có box 129×39 px và visibility 1 nên giữ lại. Người cũng có nhãn riêng và chưa bị cây che trong frame này.
- Cần cải thiện kịch bản: Thử cho người đi qua vùng mép cây và đuôi xe để có nhiều mức che khuất. Đổi vị trí camera vài mét cũng giúp tránh lặp cùng một bố cục.

## 05. 2b359456.png

![2b359456.png](../data/class_pack/road/qc/rgb/2b359456.png)

![nhãn 2b359456.png](../labels_carla/overlay/2b359456.png)

- Hiện trạng: Xe buýt rất lớn, gần sát mép trái; người đứng trước giữa thân xe. Bên phải có vỉa hè và nhiều chậu hoa. Bố cục người trước xe đúng S-01, nhưng xe chiếm quá nhiều khung hình và bánh xe nhìn chưa tự nhiên.
- Nhận xét nhãn: Xe con id 4 chỉ còn một dải 77×5 px, visibility 0.012. Với mẩu nhỏ như vậy, mình đề xuất lọc khỏi tập nhận diện thông thường hoặc để riêng làm ca khó. Box người và xe buýt vẫn đủ lớn để giữ.
- Cần cải thiện kịch bản: Thử lùi camera hoặc tăng khoảng cách tới xe buýt lên 14–16 m. Bố trí xe nền lộ rõ hơn, ít nhất khoảng 20 px theo cả hai chiều.

## 06. 316d1bd3.png

![316d1bd3.png](../data/class_pack/road/qc/rgb/316d1bd3.png)

![nhãn 316d1bd3.png](../labels_carla/overlay/316d1bd3.png)

- Hiện trạng: Đường hơi cong, bên phải có lan can và nhà trắng mái đỏ. Người đi trước nửa phải xe buýt, xung quanh khá vắng. Trời tối và đường hơi bóng, nhưng chưa thấy rõ mưa hay người mới ló ra sau xe.
- Nhận xét nhãn: Mask người và xe buýt tách nhau được ở vùng chồng hình. Người có visibility 1 và box 44×138 px, đủ rõ để giữ. Chưa thấy vật thể rõ ràng nào ngoài xe buýt bị bỏ nhãn.
- Cần cải thiện kịch bản: Thêm người đi ra từ cả đầu và đuôi xe trong các lượt khác nhau. Dịch vị trí xe buýt để còn khoảng hở cho xe nền xuất hiện.

## 07. 3c3a5540.png

![3c3a5540.png](../data/class_pack/road/qc/rgb/3c3a5540.png)

![nhãn 3c3a5540.png](../labels_carla/overlay/3c3a5540.png)

- Hiện trạng: Xe buýt nằm giữa giao lộ, có xe mui trần ở mép trái và tòa nhà đỏ bên phải. Người đi trước thân xe, mặt đường có phản sáng. Cảnh đa dạng hơn nhờ xe con, dù mưa vẫn chưa rõ.
- Nhận xét nhãn: Xe id 12 chạm mép trái nhưng còn box 207×71 px, visibility 0.935 nên giữ và ghi nhận bị cắt khung. Xe id 7 chỉ cao 18 px, visibility 0.183, nên cân nhắc lọc. Mask người cần tách khỏi mask xe buýt ở phần giao nhau.
- Cần cải thiện kịch bản: Lấy thêm frame khi xe mui trần vào trọn khung. Có thể giữ một số ảnh cắt mép làm ca khó, nhưng cần thêm ảnh xe con nhìn rõ hơn.

## 08. 40394169.png

![40394169.png](../data/class_pack/road/qc/rgb/40394169.png)

![nhãn 40394169.png](../labels_carla/overlay/40394169.png)

- Hiện trạng: Xe buýt và người đang ở trong hầm, bên trái có cột lớn, bên phải là tường gạch trắng. Đèn hầm phản chiếu khá rõ trên đường. Ảnh có người trước xe buýt, nhưng không thể hiện rõ phần mưa ngoài trời của S-01.
- Nhận xét nhãn: Xe con id 2 chỉ có box 38×9 px và visibility 0.031, nên bỏ khỏi tập thông thường hoặc đánh dấu bỏ qua. Người và xe buýt có box riêng. Box xe có thể chứa nền ở giữa, còn mask phải tránh phần cột.
- Cần cải thiện kịch bản: Giữ ảnh này cho tình huống trong hầm. Chụp thêm ở cửa hầm và ngoài trời để bổ sung dấu hiệu mưa, đồng thời có thay đổi ánh sáng.

## 09. 4cdef839.png

![4cdef839.png](../data/class_pack/road/qc/rgb/4cdef839.png)

![nhãn 4cdef839.png](../labels_carla/overlay/4cdef839.png)

- Hiện trạng: Xe buýt chắn ngang trước dãy nhà trắng nhiều cửa sổ, người ở nửa phải thân xe. Đường rất vắng và ánh sáng khá đều dù trời tối. Hai vật thể chính rõ, nhưng cảm giác đêm mưa và mật độ giao thông còn yếu.
- Nhận xét nhãn: Mask người tách được khỏi nền xe màu trắng. Box xe buýt bao cả gương và bánh xe; không thấy xe con nào lộ rõ để kết luận là thiếu nhãn.
- Cần cải thiện kịch bản: Cho xe nền xuất hiện từ nhánh giao lộ bên phải. Tăng dấu hiệu nước đọng và thử lượng mưa khác nhau, rồi kiểm tra lại ở đúng độ phân giải 960×540.

## 10. 506e3c94.png

![506e3c94.png](../data/class_pack/road/qc/rgb/506e3c94.png)

![nhãn 506e3c94.png](../labels_carla/overlay/506e3c94.png)

- Hiện trạng: Đây là đoạn đường cong trong khu dân cư, có cây tối bên phải. Người đi trước phía bánh sau của xe buýt và đã lộ toàn thân. Xe chắn ngang chỗ đường cong nên nhìn hơi gượng; mưa cũng chưa rõ.
- Nhận xét nhãn: Box người 45×129 px, visibility 1, đủ để giữ. Overlay bám tương đối sát hai vật thể. Ảnh này nên được tính là mẫu người nhìn rõ, không phải mẫu người còn khuất sau xe.
- Cần cải thiện kịch bản: Đặt xe phù hợp hơn với độ cong của đường và kiểm tra bánh xe bám mặt đường. Thêm frame người đi ra từ mép xe thay vì luôn ở trước thân xe.

## 11. 5b7d2bfe.png

![5b7d2bfe.png](../data/class_pack/road/qc/rgb/5b7d2bfe.png)

![nhãn 5b7d2bfe.png](../labels_carla/overlay/5b7d2bfe.png)

- Hiện trạng: Xe buýt nhỏ hơn tương đối so với một số ảnh trước, người ở nửa phải. Nền là tường gạch và hàng cây, đường còn nhiều khoảng trống. Có mảng phản sáng nhưng chưa thấy rõ hạt mưa, xe vẫn hơi giống đang nổi.
- Nhận xét nhãn: Hai box chính đều rõ. Người có box 38×115 px và visibility 1, phù hợp làm mẫu cơ bản. Không cần bỏ nhãn chỉ vì người ở vùng hơi tối nếu vẫn nhận ra toàn thân.
- Cần cải thiện kịch bản: Thử các khoảng cách xe buýt 8, 12 và 16 m để thay đổi kích thước vật thể. Bổ sung xe nền vào khung và kiểm tra lại tiếp xúc của bánh xe với mặt đường.

## 12. 6274601d.png

![6274601d.png](../data/class_pack/road/qc/rgb/6274601d.png)

![nhãn 6274601d.png](../labels_carla/overlay/6274601d.png)

- Hiện trạng: Xe buýt lớn, lệch trái; người đi gần bánh sau. Bên phải là dãy nhà cao, mặt đường chỉ có ít vùng phản chiếu. Trời tối nhưng chưa thấy rõ mưa, còn người thì đã lộ toàn thân.
- Nhận xét nhãn: Box người 52×146 px đủ lớn. Xe buýt bắt đầu ở x=46, vẫn nằm trong ảnh nên chưa cần đánh dấu bị cắt mép chỉ vì ở gần biên. Giữ cả hai nhãn.
- Cần cải thiện kịch bản: Đưa xe về giữa đường hơn và lấy thêm các pha trước khi người lộ hoàn toàn. Cân bằng ảnh xe buýt lớn với các ảnh chụp xa hơn.

## 13. 659549ba.png

![659549ba.png](../data/class_pack/road/qc/rgb/659549ba.png)

![nhãn 659549ba.png](../labels_carla/overlay/659549ba.png)

- Hiện trạng: Xe buýt ở cạnh tường đá, đèn đường tạo quầng sáng và phản chiếu xuống đường. Người đứng trước nửa phải xe. Phía trái và dưới gầm còn lộ vài mẩu xe con rất khó nhận ra; mưa vẫn chưa rõ.
- Nhận xét nhãn: Xe id 2 chỉ còn 80×6 px, visibility 0.028 nên lọc. Xe id 17 có box 23×29 px, visibility 0.265: đủ kích thước tối thiểu nhưng bị che nhiều, có thể giữ riêng làm ca khó. Hai trường hợp này không nên xử lý giống nhau.
- Cần cải thiện kịch bản: Dịch xe nền ra khỏi vùng che của xe buýt. Lấy thêm các mức lộ khoảng 25%, 50% và 75% để dễ so sánh ảnh hưởng của che khuất.

## 14. 6b3f55f3.png

![6b3f55f3.png](../data/class_pack/road/qc/rgb/6b3f55f3.png)

![nhãn 6b3f55f3.png](../labels_carla/overlay/6b3f55f3.png)

- Hiện trạng: Người đi trước nửa trái xe buýt, một xe đỏ nằm bên phải và bị cắt bởi mép ảnh. Đường bóng dưới đèn, phía sau có cây và tường đá. Có thêm xe con rõ, nhưng chưa thấy mưa nổi bật.
- Nhận xét nhãn: Xe id 14 chạm mép phải, visibility 0.968, còn box 181×59 px nên giữ và ghi nhận cắt khung. Người và xe buýt cũng có mask riêng; không kéo box xe đỏ ra ngoài ảnh.
- Cần cải thiện kịch bản: Lấy thêm frame xe đỏ còn nằm trọn trong ảnh. Điều chỉnh thời điểm để cả ba lớp cùng xuất hiện ở nhiều khoảng cách khác nhau.

## 15. 72f550e0.png

![72f550e0.png](../data/class_pack/road/qc/rgb/72f550e0.png)

![nhãn 72f550e0.png](../labels_carla/overlay/72f550e0.png)

- Hiện trạng: Xe buýt chắn ngang đoạn đường sát tường đá. Người đã đi tới gần đầu xe bên phải và gần vỉa hè. Đường tối, có phản sáng nhẹ nhưng chưa rõ mưa; cảnh này gần với pha kết thúc băng qua hơn.
- Nhận xét nhãn: Người có box 38×122 px và visibility 0.999, tức là gần như lộ hoàn toàn. Xe buýt cũng nhìn thấy phần lớn. Những đối tượng có box null trong dữ liệu không có nghĩa là bị bỏ sót nhãn trong ảnh.
- Cần cải thiện kịch bản: Lấy thêm vài frame sớm hơn lúc người còn khuất sau đầu xe. Giữ cả pha bắt đầu lẫn kết thúc để lô ảnh không chỉ có một đoạn của sự kiện.

## 16. 8a6f0943.png

![8a6f0943.png](../data/class_pack/road/qc/rgb/8a6f0943.png)

![nhãn 8a6f0943.png](../labels_carla/overlay/8a6f0943.png)

- Hiện trạng: Ảnh này có hai người: người đồ nâu trước đầu xe và người áo xanh đứng trên vỉa hè phải. Xe buýt gần ghế và hàng cây, vẫn chắn ngang đường. Cảnh đa dạng hơn về người, nhưng chưa thấy rõ mưa.
- Nhận xét nhãn: Cả người id 3 và id 7 đều được gán nhãn. Người thứ hai có box 53×187 px, visibility 1, nên giữ riêng, không gộp với người đứng trước xe buýt.
- Cần cải thiện kịch bản: Cho người thứ hai đi từ phía sau xe ra thay vì chỉ đứng ở vỉa hè. Thay thêm trang phục và chiều cao để giảm lặp người chính đồ nâu.

## 17. 8ebd5b5d.png

![8ebd5b5d.png](../data/class_pack/road/qc/rgb/8ebd5b5d.png)

![nhãn 8ebd5b5d.png](../labels_carla/overlay/8ebd5b5d.png)

- Hiện trạng: Xe buýt lớn trước tường gạch, người đi bên trái gần bánh sau. Không thấy xe khác trong khung, mặt đường khá đều sáng và mưa không rõ. Xe nằm ngang đúng bố cục S-01 nhưng chưa có pha người bị che.
- Nhận xét nhãn: Visibility của xe là 0.984, của người là 1. Overlay bám được hai vật thể chính. Có thể giữ ảnh như một ca dễ, nhưng không dùng nó để đại diện cho người chỉ mới ló ra sau xe.
- Cần cải thiện kịch bản: Chụp sớm hơn khi người còn khuất sau đuôi xe. Đổi vị trí xe buýt để không luôn che hết các phương tiện phía sau.

## 18. 96ed17c4.png

![96ed17c4.png](../data/class_pack/road/qc/rgb/96ed17c4.png)

![nhãn 96ed17c4.png](../labels_carla/overlay/96ed17c4.png)

- Hiện trạng: Xe buýt chiếm phần lớn bề ngang, người ở giữa lệch phải; bên phải có hàng rào trắng. Mặt đường phản chiếu mạnh nhưng chưa thấy rõ hạt mưa. Bánh xe có cảm giác cách mặt đường nên tính tự nhiên còn hạn chế.
- Nhận xét nhãn: Người có box 52×163 px, xe buýt 726×292 px, đều đủ lớn. Mask giúp phân biệt chân người và bánh xe. Nhãn có thể khớp hình nhưng bản thân cảnh vẫn cần sửa vị trí đặt xe.
- Cần cải thiện kịch bản: Kiểm tra độ cao xe và chờ mô phỏng ổn định trước khi ghi hình. Thêm ảnh chụp xa hơn để giảm số mẫu xe buýt quá lớn trong khung.

## 19. 9aa52ae6.png

![9aa52ae6.png](../data/class_pack/road/qc/rgb/9aa52ae6.png)

![nhãn 9aa52ae6.png](../labels_carla/overlay/9aa52ae6.png)

- Hiện trạng: Giao lộ có đèn tín hiệu đỏ ở hai bên, người đứng gần giữa trước xe buýt. Đường rộng nhưng vắng, có phản sáng. Nhìn một frame chưa biết được hướng và tốc độ di chuyển; mưa cũng chưa rõ.
- Nhận xét nhãn: Box người khá hẹp, 27×126 px, nhưng vẫn đủ kích thước và visibility 1. Độ hẹp phù hợp với tư thế nhìn nghiêng, không cần nới box cho giống các người ở ảnh khác.
- Cần cải thiện kịch bản: Đồng bộ thời điểm băng qua với đèn và vạch sang đường. Thêm góc nhìn chính diện, nghiêng và quay lưng để đa dạng tư thế người.

## 20. a126bc19.png

![a126bc19.png](../data/class_pack/road/qc/rgb/a126bc19.png)

![nhãn a126bc19.png](../labels_carla/overlay/a126bc19.png)

- Hiện trạng: Xe buýt và người nằm dưới đường trên cao, bên phải có cột bê tông. Người đi gần đầu xe, ánh đèn làm sáng trần và mặt đường. Do có mái che nên khó quan sát mưa trực tiếp trong ảnh này.
- Nhận xét nhãn: Người có box 41×128 px và visibility 1; xe buýt cũng gần như thấy trọn. Gương xe vẫn thuộc box xe buýt, không phải một đối tượng riêng.
- Cần cải thiện kịch bản: Chụp thêm trước và sau đoạn dưới cầu để có thay đổi ánh sáng và dấu hiệu mưa. Giữ cảnh dưới cầu như một nhóm phụ, bổ sung đủ ảnh ngoài trời cho S-01.

## 21. a3cc7d29.png

![a3cc7d29.png](../data/class_pack/road/qc/rgb/a3cc7d29.png)

![nhãn a3cc7d29.png](../labels_carla/overlay/a3cc7d29.png)

- Hiện trạng: Xe đen ló ra bên trái xe buýt, đèn pha phản lên đường; người ở phía bánh sau. Nền có đường trên cao và đèn giao thông. Cả ba lớp xuất hiện, nhưng mưa vẫn khó thấy.
- Nhận xét nhãn: Xe id 4 có box 129×77 px, visibility 0.58 nên giữ và đánh dấu bị che khi chuyển sang XML. Xe id 2 chỉ còn 6×2 px, visibility 0.001 nên lọc. Không vẽ thêm phần thân xe đang khuất sau xe buýt.
- Cần cải thiện kịch bản: Lấy chuỗi frame khi xe con lần lượt lộ ra khoảng 25%, 50% và 75%. Mẩu 6×2 px nên để ngoài tập nhận diện thông thường, nhưng vẫn giữ nhãn gốc để đối chiếu.

## 22. aa16401a.png

![aa16401a.png](../data/class_pack/road/qc/rgb/aa16401a.png)

![nhãn aa16401a.png](../labels_carla/overlay/aa16401a.png)

- Hiện trạng: Cột lớn bên trái hầm che một phần đuôi xe buýt. Người ở nửa phải trước bánh trước, tường bên phải sáng hơn rõ rệt so với vùng cột. Có người trước xe nhưng chưa thấy được mưa ngoài trời.
- Nhận xét nhãn: Xe buýt có visibility 0.862, mask chừa vùng cột che. Box xe vẫn chứa một phần nền ở giữa là bình thường. Người có visibility 1 nên không đánh dấu bị che chỉ vì nằm trong cảnh tối.
- Cần cải thiện kịch bản: Giữ ảnh để có trường hợp xe buýt bị che. Cho người đi qua mép cột trong một lượt khác và chụp thêm ở cửa hầm để bổ sung mưa.

## 23. b5167bd2.png

![b5167bd2.png](../data/class_pack/road/qc/rgb/b5167bd2.png)

![nhãn b5167bd2.png](../labels_carla/overlay/b5167bd2.png)

- Hiện trạng: Xe buýt nằm dưới kết cấu cầu màu vàng, người đi trước giữa thân xe. Bên phải là nhà gạch, mặt đường khá sáng dưới đèn. Cảnh này gần giống nhiều mẫu dưới cầu khác và chưa thể hiện mưa rõ.
- Nhận xét nhãn: Người và xe buýt có mask tách nhau, box đủ lớn, visibility cao. Những hình người qua cửa sổ xe cần thống nhất theo quy ước về hành khách, không tự coi tất cả là nhãn người đi bộ bị thiếu.
- Cần cải thiện kịch bản: Thay mẫu người, loại xe và hướng xuất hiện từ sau xe. Giảm bớt các ảnh dưới cầu quá giống nhau, tăng cảnh ngoài trời có mưa.

## 24. ba18d40f.png

![ba18d40f.png](../data/class_pack/road/qc/rgb/ba18d40f.png)

![nhãn ba18d40f.png](../labels_carla/overlay/ba18d40f.png)

- Hiện trạng: Cột giữa hầm che một khoảng lớn thân xe buýt. Người mặc đồ tối đứng trước cột nên rất khó phân biệt, còn mặt đường bóng dưới đèn. Đây là ảnh khó về tương phản, không phải ảnh thể hiện mưa rõ.
- Nhận xét nhãn: Visibility của xe buýt là 0.66. Box bao hai phần xe còn nhìn thấy nên có cột ở giữa là hợp lý. Người được ghi visibility 1 dù rất tối: mình hiểu đây là mức lộ về hình học, không phải mức dễ nhìn bằng mắt.
- Cần cải thiện kịch bản: Thử tăng nhẹ phơi sáng hoặc thêm đèn ở vùng cột, đồng thời giữ bản tối làm ca khó. Thêm người mặc đồ sáng và các frame người đi tới mép cột để so sánh.

## 25. cac46a37.png

![cac46a37.png](../data/class_pack/road/qc/rgb/cac46a37.png)

![nhãn cac46a37.png](../labels_carla/overlay/cac46a37.png)

- Hiện trạng: Ảnh có vạch qua đường rõ, người ở gần đầu xe buýt và xe đỏ ló ra bên phải. Trời rất tối, đường bóng, người tương phản thấp. Vạch qua đường làm tình huống hợp lý hơn nhưng mưa chưa nổi bật.
- Nhận xét nhãn: Xe id 2 chỉ 3×3 px, visibility 0.002 nên lọc. Xe id 6 có box 57×36 px, visibility 0.457, đủ để giữ làm ca bị che. Người 33×117 px vẫn đủ lớn dù khó thấy trong vùng tối.
- Cần cải thiện kịch bản: Thử người mặc áo sáng hoặc phản quang và tăng sáng có kiểm soát. Đặt xe buýt dừng trước vạch, lấy thêm frame khi người còn khuất sau đầu xe.

## 26. d5f2d73a.png

![d5f2d73a.png](../data/class_pack/road/qc/rgb/d5f2d73a.png)

![nhãn d5f2d73a.png](../labels_carla/overlay/d5f2d73a.png)

- Hiện trạng: Người đứng trước giữa xe buýt dưới cầu, bên trái chỉ lộ một xe rất xa. Đèn trần làm đường khá sáng, bên phải là tường gạch. Mẫu nền dưới cầu bị lặp và chưa thấy mưa trực tiếp.
- Nhận xét nhãn: Xe id 4 chỉ 9×4 px dù visibility 1. Trường hợp này cho thấy nhìn thấy toàn bộ chưa chắc đủ thông tin để nhận dạng; vẫn nên lọc theo kích thước. Giữ nhãn xe buýt và người.
- Cần cải thiện kịch bản: Cho xe nền tiến gần camera hơn để đủ kích thước. Bổ sung tuyến ngoài cầu, tránh chọn quá nhiều ảnh có nền gần giống nhau.

## 27. dc597ecd.png

![dc597ecd.png](../data/class_pack/road/qc/rgb/dc597ecd.png)

![nhãn dc597ecd.png](../labels_carla/overlay/dc597ecd.png)

- Hiện trạng: Khối tường lớn bên trái che đuôi xe buýt và làm người gần bánh sau khó nhìn thấy. Đoạn đường hẹp, tối, có phản sáng cục bộ; phía phải là tường đá. Dấu hiệu mưa vẫn chưa rõ.
- Nhận xét nhãn: Xe buýt có visibility 0.797. Người có box hẹp 29×131 px nhưng visibility 1, nên cần phân biệt người tối với người thực sự bị che. Không đổi visibility chỉ dựa vào độ sáng.
- Cần cải thiện kịch bản: Dịch camera hoặc điểm băng qua ra mép tường để có một bản dễ nhìn hơn. Giữ thêm bản tối, kiểm tra xe không xuyên khối kiến trúc và thử nguồn sáng khác.

## 28. e04b23dc.png

![e04b23dc.png](../data/class_pack/road/qc/rgb/e04b23dc.png)

![nhãn e04b23dc.png](../labels_carla/overlay/e04b23dc.png)

- Hiện trạng: Xe buýt lớn trước dãy nhà cao, người chính gần đầu xe; còn một người khác ở phía phải gần mép ảnh. Đường khá vắng, trời tối và có phản sáng nhẹ. Cả hai người đều gần như lộ trọn, chưa tạo được pha khuất sau xe.
- Nhận xét nhãn: Người id 29 có box 40×92 px, visibility 0.999, vẫn chưa chạm mép ảnh nên giữ và chưa cần đánh dấu cắt khung. Người chính và xe buýt cũng có nhãn đầy đủ.
- Cần cải thiện kịch bản: Cho người thứ hai đi ra từ sau xe buýt thay vì đứng xa trên vỉa hè. Thêm biến thể khoảng cách và trang phục của hai người.

## 29. e2d4c819.png

![e2d4c819.png](../data/class_pack/road/qc/rgb/e2d4c819.png)

![nhãn e2d4c819.png](../labels_carla/overlay/e2d4c819.png)

- Hiện trạng: Người đứng trước bánh sau, xe buýt nằm ngang giao lộ, bên phải có cột đèn trắng. Mặt đường sáng khá đều dù trời tối. Cảnh thưa xe và người chính tiếp tục lặp lại, mưa chưa rõ.
- Nhận xét nhãn: Người có box 40×131 px, visibility 1; xe buýt có box 598×245 px, visibility 0.982. Hai mask phân biệt được. Chỉ thấy hai đối tượng trong ảnh chưa đủ để kết luận số xe và người trên cả bản đồ bị sai.
- Cần cải thiện kịch bản: Thay seed và tuyến xe nền, giữ các thông số thời tiết S-01 để dễ so sánh. Ưu tiên frame có thêm xe trong vùng nhìn và người mới bắt đầu ló ra.

## 30. f49a4e3a.png

![f49a4e3a.png](../data/class_pack/road/qc/rgb/f49a4e3a.png)

![nhãn f49a4e3a.png](../labels_carla/overlay/f49a4e3a.png)

- Hiện trạng: Xe buýt sát tường đá bên phải, người đi gần bánh trước. Một dải xe khác còn lộ dưới đuôi xe buýt. Đường có quầng sáng từ đèn nhưng chưa rõ mưa; người đã gần kết thúc việc băng qua.
- Nhận xét nhãn: Xe id 2 còn box 81×11 px, visibility 0.094 nên lọc dù chiều ngang khá lớn. Người và xe buýt đủ lớn để giữ. Dải xe con dưới gầm vẫn thuộc lớp car, không ghép vào mask xe buýt.
- Cần cải thiện kịch bản: Lấy thêm thời điểm xe con lộ rõ hơn và người mới bắt đầu đi ra. Bổ sung mưa dễ quan sát, giữ một số ca che nặng để kiểm thử riêng.

## Tổng kết cả lô

### 3 vấn đề lặp lại nhiều nhất

1. **Vị trí xe buýt chưa tự nhiên.** Nhiều ảnh có cảm giác bánh xe nổi, xe sát hoặc giao với vỉa hè, cây và cột. Cần kiểm tra lại vị trí đặt xe và va chạm trong mô phỏng; chỉ nhìn ảnh thì chưa xác định được nguyên nhân chính xác.
2. **Mưa chưa thể hiện rõ.** Mặt đường thường bóng nhưng hạt hoặc vệt mưa khó thấy. Một số ảnh lại nằm trong hầm hoặc dưới cầu. Vì vậy, phần “đêm mưa” của S-01 chưa thuyết phục bằng phần “người trước xe buýt”; mình không kết luận lượng mưa bằng 0 chỉ từ ảnh.
3. **Tình huống và vật thể còn lặp.** Cùng một mẫu xe buýt, người chính mặc đồ nâu và nhiều kiểu nền giống nhau. Người thường đã lộ toàn thân, còn xe con hay bị che hết hoặc chỉ còn một dải nhỏ. Cảnh nhìn qua camera khá vắng, dù có thể vẫn có nhiều đối tượng ở ngoài khung hình.

Đếm theo nhãn của đúng 30 ảnh có **76 đối tượng có box: 30 bus, 32 person và 14 car**. Trong đó, **8 box car có một chiều dưới 20 px**. Người chính id 3 ở cả 30 ảnh đều có visibility từ 0.999 đến 1.000; ảnh 16 và 28 có thêm người nhìn thấy. Những số này cho thấy lô ảnh có nhiều mẫu người lộ rõ, nhưng còn ít mẫu người đang bị xe buýt che.

### Tình huống còn thiếu

- Người vừa ló đầu, lộ nửa người rồi mới lộ toàn thân ở cả đầu và đuôi xe buýt; thêm trẻ em, người cao tuổi và nhóm người.
- Mưa lớn có vệt rõ, nước đọng, đèn pha gây chói; cảnh sương mù, ngược sáng và chuyển tiếp từ hầm ra ngoài.
- Xe nền nhìn rõ ở nhiều khoảng cách, đường có nhiều xe hai bánh và bối cảnh Việt Nam. Nên có cả xe buýt đỗ đúng bên đường, không chỉ xe chắn ngang toàn bộ đường.

### Đề xuất cho lần chạy sau

Trước hết nên chạy một lượt giữ đúng S-01 để làm mốc: Town03, seed 1729, mặt trời −8°, mưa 42, mây 66, sương 12; camera 960×540, cao 1.6 m, pitch −5°, FOV 90°. Cần kiểm tra bánh xe chạm đường, xe không xuyên cây/cột/vỉa hè và chờ mô phỏng ổn định trước khi chụp.

Sau đó mới thay từng yếu tố: khoảng cách tới xe buýt 8/12/16 m, mưa 42/65/80, thời điểm −8°/−15° và mức lộ người khoảng 20%/50%/80%/100%. Xe nền cần thực sự đi vào vùng camera nhìn thấy. Giới hạn 40 xe, 20 người là số trên toàn cảnh mô phỏng, không có nghĩa phải thấy đủ trong mỗi ảnh. Đây là đề xuất, chưa chạy lại CARLA trong bài này.

Khi chọn ảnh, nên lấy theo các pha của sự kiện và đổi seed, mẫu người, tuyến đường để giảm lặp. Nhãn cần rà cùng RGB và mask: lọc mẩu quá nhỏ, giữ riêng các ca che khuất khó, ghi nhận vật bị cắt mép. Nếu dùng để huấn luyện, nên chia tập theo lượt chạy hoặc seed để các frame gần nhau không rơi vào nhiều tập.

Ảnh AI ở phần sau được dùng để bổ sung các bối cảnh còn thiếu. Tuy nhiên, ảnh AI không có mask và visibility chuẩn từ hình học như CARLA, nên vẫn cần kiểm tra và gán nhãn riêng.
