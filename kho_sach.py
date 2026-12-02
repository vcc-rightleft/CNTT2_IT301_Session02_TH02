SAMPLE_BOOKS = [
    ["FB001", "Đắc Nhân Tâm", 12, 86000],
    ["FB002", "Nhà Giả Kim", 25, 79000],
    ["FB003", "Tuổi Trẻ Đáng Giá Bao Nhiêu", 8, 90000],
    ["FB004", "Cây Cam Ngọt Của Tôi", 25, 108000],
    ["FB005", "Mắt Biếc", 4, 110000],
]


def make_books():
    return [book.copy() for book in SAMPLE_BOOKS]


def format_money(amount):
    return f"{amount:,}".replace(",", ".") + "đ"


def format_book(book):
    return (
        f"{book[0]} | {book[1]} | "
        f"tồn {book[2]} | {format_money(book[3])}"
    )


def positive_int(value, field_name):
    # Kiểm tra dữ liệu là số nguyên dương
    message = f"{field_name} phải là số nguyên dương"

    if type(value) is int:
        number = value

    elif isinstance(value, str):
        try:
            number = int(value.strip())
        except ValueError:
            raise ValueError(message)

    else:
        raise ValueError(message)

    if number <= 0:
        raise ValueError(message)

    return number


def find_book(books, code):
    code = code.strip().upper()

    # Tìm kiếm tuần tự: O(n)
    for book in books:
        if book[0].upper() == code:
            return book

    return None


def inventory_summary(books):
    total_quantity = 0
    total_value = 0

    # Duyệt toàn bộ kho: O(n)
    for book in books:
        total_quantity += book[2]
        total_value += book[2] * book[3]

    return len(books), total_quantity, total_value


def add_book(books, code, title, price, quantity):
    code = code.strip().upper()
    title = title.strip()

    if not code:
        raise ValueError("Mã sách không được để trống")

    if find_book(books, code) is not None:
        raise ValueError("Mã sách đã tồn tại")

    if not title:
        raise ValueError("Tên sách không được để trống")

    price = positive_int(price, "Giá bán")
    quantity = positive_int(quantity, "Số lượng")

    # Chỉ thêm sau khi kiểm tra toàn bộ dữ liệu
    books.append([code, title, quantity, price])


def restock_book(books, code, quantity):
    code = code.strip().upper()
    book = find_book(books, code)

    if book is None:
        raise ValueError(
            f"Mã sách {code} không có trong kho"
        )

    quantity = positive_int(quantity, "Số lượng")

    # Cộng thêm vào số lượng tồn
    book[2] += quantity

    return book[2]


def sell_book(books, code, quantity):
    code = code.strip().upper()
    book = find_book(books, code)

    if book is None:
        raise ValueError(
            f"Mã sách {code} không có trong kho"
        )

    quantity = positive_int(quantity, "Số lượng")

    if quantity > book[2]:
        raise ValueError(
            f"Không đủ sách: còn {book[2]} cuốn"
        )

    # Chỉ trừ tồn khi dữ liệu hợp lệ
    book[2] -= quantity

    return book[2]


def top_3_books(books):
    # sorted() tạo list mới, không thay đổi kho gốc
    # Thời gian O(n log n), bộ nhớ phụ O(n)
    result = sorted(
        books,
        key=lambda book: book[2],
        reverse=True
    )

    return result[:3]