Phân tích và thiết kế sắp xếp lại danh sách phát Zing MP3

Đầu vào và đầu ra

add_song nhận mã bài và tên bài kiểu str. Mã được bỏ khoảng trắng ở hai đầu rồi chuyển sang chữ hoa, tên được bỏ khoảng trắng ở hai đầu. Khi thêm thành công, hàm trả về chuỗi như Đã thêm: ZM001 - Bình minh trên phố. Với mã đã có, hàm trả về Bài ZM001 đã có trong danh sách phát. và danh sách giữ nguyên. Thêm bài đầu tiên khiến head và tail cùng trỏ đến node mới.

insert_after nhận ba chuỗi là mã bài mốc, mã bài mới và tên bài mới. Khi chèn thành công, hàm trả về chuỗi như Đã chèn: ZM004 - Phố cũ (sau ZM001). Mã bài mới được kiểm tra trùng trước khi tra cứu bài mốc. Nếu mã mới trùng, hàm trả về thông báo bài đã có ngay cả khi bài mốc không tồn tại. Nếu mã mới chưa có nhưng bài mốc không tồn tại, hàm trả về chuỗi như Không tìm thấy bài ZM999 để chèn sau. Danh sách rỗng cũng thuộc trường hợp này. Chèn sau bài cuối làm tail chuyển sang node mới để lần thêm kế tiếp nối đúng chỗ.

move_to_top nhận một mã bài kiểu str và trả về một chuỗi. Khi thành công, hàm trả về chuỗi như Đã đưa lên đầu: ZM002 - Mưa đêm. Nếu bài đã ở đầu, kể cả danh sách có một bài, hàm trả về Bài ZM001 đã ở đầu danh sách phát. Nếu mã không có hoặc danh sách rỗng, hàm trả về chuỗi như Không tìm thấy bài ZM999 trong danh sách phát. Khi đưa bài cuối lên đầu, tail phải chuyển về node đứng trước vị trí cũ của bài đó. size không đổi.

to_lines không yêu cầu dữ liệu ngoài đối tượng danh sách. Hàm trả list chuỗi theo thứ tự từ head đến tail, đánh số từ 1. Ví dụ, dòng đầu có thể là 1. ZM001 - Bình minh trên phố. Nếu danh sách rỗng, kết quả là list có một dòng Danh sách phát đang trống.

Thứ tự gán hai liên kết khi chèn

Gọi M là node mốc, S là node ngay sau M và N là node mới.

Trước khi chèn: M → S → phần còn lại.

Bước đầu, gán N.next = M.next. Lúc này M → S và N → S.

Sau đó, gán M.next = N. Kết quả là M → N → S → phần còn lại.

Nếu làm ngược và chưa lưu S, sau lệnh M.next = N thì M → N. Lệnh N.next = M.next lúc đó tương đương N.next = N. Đường duyệt trở thành M → N ↺ và không còn đi tới S. Bản cài đặt truyền anchor.next vào lúc tạo node mới để giữ liên kết trước khi sửa anchor.next.

Đưa một bài ở giữa lên đầu

Khi duyệt, phải giữ node đứng ngay trước bài cần chuyển để có thể gán lại next của nó. Danh sách liên kết đơn không có con trỏ từ một node về node trước.

Trước: head → A → B → C → D → None, tail là D. Đưa B lên đầu.

Gỡ B bằng A.next = C. Đường đi từ head lúc này là A → C → D → None.

Nối B.next = A rồi gán head = B. Kết quả: head → B → A → C → D → None, tail vẫn là D.

Đưa bài cuối lên đầu

Trước: head → A → B → C → None, tail là C. Đưa C lên đầu.

Gỡ C bằng B.next = None rồi cập nhật tail = B.

Nối C.next = A rồi gán head = C. Kết quả: head → C → A → B → None, tail là B.

Sau cả hai thao tác, node được chuyển vẫn là đối tượng cũ. Số bài giữ nguyên và tail.next là None.

Các bước của insert_after

Chuẩn hóa hai mã. Tra mã bài mới trong bảng mã. Nếu mã trùng thì trả thông báo trùng.

Tra mã bài mốc. Nếu không có bài mốc thì trả thông báo tương ứng.

Tạo node mới trỏ đến node đang đứng sau mốc rồi thay liên kết của mốc để trỏ đến node mới. Nếu mốc là tail, dời tail đến node mới. Cập nhật bảng mã và tăng size lên một.

Các bước của move_to_top

Chuẩn hóa mã rồi tra node tương ứng. Trả thông báo nếu không có node hoặc node đã là head.

Duyệt từ head để tìm node previous có previous.next là node cần chuyển. Gán previous.next bằng next của node cần chuyển. Nếu node đó là tail, gán tail bằng previous.

Cho node cần chuyển trỏ tới head cũ rồi cập nhật head. Trả thông báo thành công.

Độ phức tạp

Danh sách phát được lưu bằng các node nối nhau. Bảng ánh xạ mã sang node hỗ trợ tra mã và kiểm tra trùng. Bảng dùng O(n) bộ nhớ phụ với n là số bài. Phân tích thời gian dưới đây coi độ dài mã và tên bài là cố định.

Chức năng | Big-O thời gian | Giải thích

add_song | O(1) trung bình theo chuỗi thao tác | Kiểm tra mã bằng bảng ánh xạ và nối thẳng qua tail.

insert_after | O(1) trung bình theo chuỗi thao tác | Tra mã mới, tra node mốc bằng bảng ánh xạ rồi sửa số liên kết cố định.

move_to_top | O(n) xấu nhất | Tra node theo mã mất O(1) trung bình. Tìm node trước mất O(n) xấu nhất. Gỡ và nối lại mất O(1).

to_lines | O(n) | Duyệt toàn bộ node và tạo n dòng kết quả. Danh sách rỗng mất O(1).

Thời gian trung bình của add_song và insert_after dựa trên tra cứu bảng băm. Một thao tác có thể lâu hơn nếu bảng phải mở rộng hoặc gặp va chạm băm.

Với list Python, chèn vào giữa hoặc đưa bài lên đầu phải dịch các tham chiếu còn lại, kể cả khi đã biết vị trí. Trong danh sách liên kết đơn, sau khi biết node mốc hoặc node ngay trước bài cần chuyển, việc chèn và đổi vị trí chỉ cần sửa một số liên kết cố định.

Kiểm tra thực tế

Kịch bản chạy thử khớp cả 26 dòng và bộ pytest gốc đạt 8/8. Kiểm tra bổ sung với 500 thao tác xác nhận đúng thứ tự, danh tính node, size và tail.
