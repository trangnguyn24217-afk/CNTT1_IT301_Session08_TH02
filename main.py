from xem_tiep import make_list, watch, finish, next_show


def show_menu():
    print()
    print("===== FPT PLAY - XEM TIẾP =====")
    print("1. Xem danh sách")
    print("2. Mở một chương trình")
    print("3. Xem tiếp")
    print("4. Đánh dấu đã xem xong")
    print("5. Thoát")


def main():
    shows = make_list()
    while True:
        show_menu()
        try:
            choice = input("Chọn chức năng (1-5): ").strip()
            if choice == "1":
                print(shows.to_text())
                print(f"Có {shows.count()} chương trình")
            elif choice == "2":
                text = input("Tên chương trình: ")
                dropped_title = watch(shows, text)
                print(f"Đang xem: {next_show(shows)}.")
                if dropped_title is not None:
                    print(f"Đã bỏ chương trình cũ nhất: {dropped_title}.")
            elif choice == "3":
                title = next_show(shows)
                if title is None:
                    print("Danh sách xem tiếp đang trống.")
                else:
                    print(f"Tiếp tục xem: {title}")
            elif choice == "4":
                title = finish(shows, input("Tên chương trình: "))
                print(f"Đã xem xong {title}.")
            elif choice == "5":
                break
            else:
                print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.")
        except ValueError as error:
            print(f"Lỗi: {error}")
        except (EOFError, KeyboardInterrupt):
            print()
            break
    print("Hẹn gặp lại trên FPT Play!")


if __name__ == "__main__":
    main()