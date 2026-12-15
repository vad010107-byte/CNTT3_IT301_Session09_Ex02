
from xem_tiep import make_list, watch, finish, next_show


def run():
    """Chạy giao diện CLI FPT Play."""
    shows = make_list()

    print("===== FPT PLAY - XEM TIẾP =====")

    while True:
        print("\n1. Xem danh sách")
        print("2. Mở một chương trình")
        print("3. Xem tiếp")
        print("4. Đánh dấu đã xem xong")
        print("5. Thoát")

        choice = input("Chọn chức năng (1-5): ").strip()

        # Chức năng 1: Xem danh sách
        if choice == "1":
            print(shows.to_text())
            print(f"Có {shows.count()} chương trình")

        # Chức năng 2: Mở chương trình
        elif choice == "2":
            name = input("Tên chương trình: ")

            try:
                removed = watch(shows, name)
                normalized_name = name.strip()

                print(f"Đang xem: {normalized_name}.")

                if removed is not None:
                    print(
                        f"Đã bỏ chương trình cũ nhất: {removed}."
                    )

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 3: Xem tiếp
        elif choice == "3":
            name = next_show(shows)

            if name is None:
                print("Không có chương trình nào để xem tiếp.")
            else:
                print(f"Tiếp tục xem: {name}")

        # Chức năng 4: Đánh dấu đã xem xong
        elif choice == "4":
            name = input("Tên chương trình: ")

            try:
                finished_name = finish(shows, name)
                print(f"Đã xem xong {finished_name}.")

            except ValueError as error:
                print(f"Lỗi: {error}")

        # Chức năng 5: Thoát
        elif choice == "5":
            print("Hẹn gặp lại trên FPT Play!")
            break

        # Menu không hợp lệ
        else:
            print(
                "Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5."
            )


if __name__ == "__main__":
    run()
