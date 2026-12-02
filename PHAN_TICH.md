# Phân tích và thiết kế: kho sách Fahasa

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| 1 | Danh sách sách (list 2 chiều) | Danh sách sách, tổng số đầu sách, tổng số cuốn và trị giá kho | Kho rỗng thì các giá trị tổng bằng 0 |
| 2 | Mã sách, tên sách (str), giá bán và số lượng (int hoặc chuỗi nhập từ bàn phím) | Cộng thêm số lượng nếu mã đã có hoặc thêm sách mới vào cuối kho | Báo lỗi nếu mã trống, tên trống, giá bán hoặc số lượng không hợp lệ |
| 3 | Mã sách (str), số lượng bán (int hoặc chuỗi nhập từ bàn phím) | Thông báo số sách còn lại sau khi bán | Báo lỗi nếu mã không tồn tại, số lượng sai hoặc không đủ sách |
| 4 | Danh sách sách (list 2 chiều) | Top 3 sách có số lượng tồn nhiều nhất | Nếu kho có ít hơn 3 đầu sách thì hiển thị số sách hiện có |
| Menu | Lựa chọn từ 1 đến 5 (str) | Thực hiện chức năng tương ứng | Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5. |


## 2. Luồng chương trình

```text
BẮT ĐẦU

    Khởi tạo kho sách bằng make_books()

    LẶP LIÊN TỤC:

        Hiển thị menu
        Nhập lựa chọn

        NẾU lựa chọn là 1:
            Duyệt danh sách sách
            Hiển thị thông tin từng đầu sách
            Tính tổng số đầu sách
            Tính tổng số cuốn
            Tính tổng trị giá kho
            In kết quả

        NẾU lựa chọn là 2:
            Nhập mã sách
            Chuẩn hóa mã sách
            Tìm kiếm mã sách trong kho

            NẾU mã đã tồn tại:
                Hiển thị tên sách và số tồn
                Nhập số lượng nhập thêm
                Kiểm tra số lượng
                Cộng thêm vào số lượng tồn
                In số lượng tồn mới

            NGƯỢC LẠI:
                Nhập tên sách
                Nhập giá bán
                Nhập số lượng
                Kiểm tra dữ liệu
                Thêm sách vào cuối kho
                In thông báo thành công

            NẾU dữ liệu sai:
                In thông báo lỗi
                Giữ nguyên kho

        NẾU lựa chọn là 3:
            Nhập mã sách
            Nhập số lượng bán
            Tìm kiếm sách trong kho
            Kiểm tra số lượng bán

            NẾU không đủ sách:
                In thông báo lỗi
            NGƯỢC LẠI:
                Trừ số lượng tồn
                In số cuốn còn lại

        NẾU lựa chọn là 4:
            Tạo danh sách đã sắp xếp theo số tồn
            Sắp xếp giảm dần và ổn định
            Lấy tối đa 3 đầu sách
            Hiển thị kết quả
            Giữ nguyên thứ tự kho gốc

        NẾU lựa chọn là 5:
            In thông báo tạm biệt
            Thoát vòng lặp

        NẾU lựa chọn không hợp lệ:
            In thông báo lỗi

        Quay lại menu chính

KẾT THÚC
```
## 3. Top 3 và thứ tự của kho; bộ nhớ phụ

Thứ tự kho ban đầu:

| Mã sách | Số lượng tồn |
|---|---|
| FB001 | 12 |
| FB002 | 25 |
| FB003 | 8 |
| FB004 | 25 |
| FB005 | 4 |

Nếu sử dụng:

```python
books.sort(key=lambda book: book[2], reverse=True)
```

Danh sách kho ban đầu sẽ bị thay đổi thứ tự.

Điều này vi phạm yêu cầu nghiệp vụ vì chức năng
Top 3 chỉ dùng để xem thống kê, không được
thay đổi thứ tự kho.

Giải pháp sử dụng sorted():

```python
result = sorted(
    books,
    key=lambda book: book[2],
    reverse=True
)

return result[:3]
```

## 4. Big-O

| Chức năng | Big-O thời gian | Lý do |
|---|---|---|
| 1. Xem kho sách | O(n) | Duyệt toàn bộ kho để hiển thị và tính tổng |
| 2. Nhập sách | O(n) | Tìm kiếm mã sách trước khi cập nhật hoặc thêm mới |
| 3. Bán sách | O(n) | Tìm kiếm mã sách rồi cập nhật số lượng |
| 4. Top 3 sách tồn nhiều nhất | O(n log n) | Sắp xếp bản sao danh sách theo số lượng tồn |

