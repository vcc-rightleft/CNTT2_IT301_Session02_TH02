from kho_sach import (
    make_books,
    format_money,
    format_book,
    find_book,
    inventory_summary,
    add_book,
    restock_book,
    sell_book,
    top_3_books
)


def show_menu():
    print("\n===== FAHASA NGUYỄN HUỆ - QUẢN LÝ KHO SÁCH =====")
    print("1. Xem kho sách")
    print("2. Nhập sách")
    print("3. Bán sách")
    print("4. Top 3 sách tồn nhiều nhất")
    print("5. Thoát")


def main():
    books = make_books()

    while True:
        show_menu()

        choice = input(
            "Chọn chức năng (1-5): "
        ).strip()

        try:
            if choice == "1":
                for i, book in enumerate(books, start=1):
                    print(f"{i}. {format_book(book)}")

                total_titles, total_quantity, total_value = (
                    inventory_summary(books)
                )

                print(
                    f"Tổng: {total_titles} đầu sách, "
                    f"{total_quantity} cuốn, "
                    f"trị giá {format_money(total_value)}"
                )

            elif choice == "2":
                code = input("Mã sách: ").strip().upper()

                if not code:
                    raise ValueError(
                        "Mã sách không được để trống"
                    )

                book = find_book(books, code)

                if book is not None:
                    print(
                        f"Mã đã có: {book[1]} "
                        f"(tồn {book[2]})."
                    )

                    quantity = input(
                        "Số lượng nhập thêm: "
                    )

                    new_stock = restock_book(
                        books, code, quantity
                    )

                    print(
                        f"Đã cộng thêm sách. "
                        f"Tồn mới: {new_stock}."
                    )

                else:
                    title = input("Tên sách: ")
                    price = input("Giá bán (đồng): ")
                    quantity = input("Số lượng nhập: ")

                    add_book(
                        books,
                        code,
                        title,
                        price,
                        quantity
                    )

                    print(
                        f"Đã thêm sách mới {code}. "
                        f"Kho có {len(books)} đầu sách."
                    )

            elif choice == "3":
                code = input("Mã sách: ").strip().upper()
                quantity = input("Số lượng bán: ")

                remaining = sell_book(
                    books, code, quantity
                )

                print(
                    f"Đã bán sách {code}. "
                    f"Còn {remaining} cuốn."
                )

            elif choice == "4":
                print("Top 3 sách tồn nhiều nhất:")

                top_books = top_3_books(books)

                for i, book in enumerate(top_books, start=1):
                    print(f"{i}. {format_book(book)}")

            elif choice == "5":
                print("Đã đóng sổ kho. Hẹn gặp lại!")
                break

            else:
                print(
                    "Lựa chọn không hợp lệ, "
                    "vui lòng nhập số từ 1 đến 5."
                )

        except ValueError as error:
            print(f"Lỗi: {error}")


if __name__ == "__main__":
    main()