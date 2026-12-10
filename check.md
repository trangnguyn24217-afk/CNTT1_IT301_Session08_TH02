# Phân tích và thiết kế: FPT Play Continue Watching CLI

## 1. Cấu trúc dữ liệu

Danh sách liên kết đơn `ContinueList`. `head` là chương trình xem gần nhất, `tail` là chương trình lâu nhất chưa mở lại. Tối đa 5 chương trình.

Điều kiện phải luôn đúng sau mọi thao tác:

- Rỗng: `head = tail = None`.
- Không rỗng: `tail` là node cuối đi được từ `head`, và `tail.next = None`.
- Không có hai node trùng tên.

## 2. Input / Output

Tên chương trình được bỏ khoảng trắng hai đầu trước khi xử lý. Tên so khớp chính xác, phân biệt hoa thường.

### Trường hợp thường

| Chức năng | Input | Output |
|---|---|---|
| 1. Xem danh sách | `1` | `A -> B -> None` và `Có <n> chương trình` |
| 2. Mở chương trình | `2`, tên | `Đang xem: <tên>.` |
| 3. Xem tiếp | `3` | `Tiếp tục xem: <tên ở head>` |
| 4. Đã xem xong | `4`, tên | `Đã xem xong <tên>.` |
| 5. Thoát | `5` | `Hẹn gặp lại trên FPT Play!` |

### Các bẫy

| Bẫy | Input | Xử lý | Output |
|---|---|---|---|
| 1. Mở lại chương trình ở cuối | `2`, tên ở `tail` | `tail` lùi về node trước, tên đó lên `head` | `Đang xem: <tên>.` |
| 2. Mở khi danh sách rỗng | `2`, tên | `head` và `tail` cùng là node mới | `Đang xem: <tên>.` |
| 2. Xóa node duy nhất | `4`, tên | `head = tail = None` | `Đã xem xong <tên>.` |
| 2. Xem danh sách rỗng | `1` | Không đổi | `None` và `Có 0 chương trình` |
| 2. Xem tiếp khi rỗng | `3` | Không đổi | `Danh sách xem tiếp đang trống.` (*) |
| 3. Mở lại chương trình ở đầu | `2`, tên ở `head` | Xóa rồi thêm lại, số lượng không đổi | `Đang xem: <tên>.` |
| 3. Mở chương trình thứ sáu | `2`, tên mới | Thêm vào đầu, bỏ `tail` | `Đang xem: <tên>.` rồi `Đã bỏ chương trình cũ nhất: <tên cũ>.` |
| 4. Tên trống hoặc quá 40 ký tự | `2` hoặc `4`, tên sai | Không đổi danh sách | `Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự` |
| 4. Xem xong chương trình không có | `4`, tên lạ | Không đổi | `Lỗi: Không có <tên> trong danh sách xem tiếp` |
| 4. Chọn menu sai | ví dụ `x` | Không đổi | `Lựa chọn không hợp lệ, vui lòng nhập số từ 1 đến 5.` |

(*) Đề không quy định thông báo cho trường hợp này, câu trên do người làm bài tự đặt.

## 3. Luồng chương trình

```
shows = make_list()
lặp:
    in menu
    đọc lựa chọn
    nếu 1: in shows.to_text(), số chương trình
    nếu 2: đọc tên; bi_bo = watch(shows, tên)
           in "Đang xem"; nếu bi_bo khác None: in "Đã bỏ chương trình cũ nhất"
    nếu 3: tên = next_show(shows); in tên, hoặc báo danh sách trống
    nếu 4: đọc tên; finish(shows, tên); in "Đã xem xong"
    nếu 5: thoát vòng lặp
    khác : báo lựa chọn không hợp lệ
    gặp ValueError: in "Lỗi: <thông báo>", quay lại menu
    gặp Ctrl+C hoặc hết dữ liệu nhập: thoát vòng lặp
in lời chào
```

`watch(shows, text)`:

```
title = check_title(text)        # sai thì báo lỗi, danh sách chưa bị đụng tới
shows.remove(title)              # không có thì không làm gì
shows.add_first(title)
nếu shows.count() > 5:
    cu_nhat = shows.tail.value
    shows.remove(cu_nhat)
    trả cu_nhat
trả None
```

## 4. Sơ đồ head, tail

### Mở lại chương trình đang ở cuối ("Phim tối thứ Bảy")

Trước:

```
head                                                   tail
 ↓                                                      ↓
[Cà phê sáng] → [V-League vòng 5] → [Thời sự 19h] → [Phim tối thứ Bảy] → None
```

Sau bước `remove` (`tail` lùi về node trước):

```
head                                      tail
 ↓                                         ↓
[Cà phê sáng] → [V-League vòng 5] → [Thời sự 19h] → None
```

Sau bước `add_first`:

```
head                                                       tail
 ↓                                                          ↓
[Phim tối thứ Bảy] → [Cà phê sáng] → [V-League vòng 5] → [Thời sự 19h] → None
```

Nếu `remove` quên lùi `tail`, `tail` vẫn trỏ vào node đã rời khỏi cuối hàng, và các thao tác sau dùng `tail` sẽ làm sai danh sách.

### Mở chương trình thứ sáu ("Hoạt hình cho bé")

Trước (đủ 5):

```
head                                                                     tail
 ↓                                                                        ↓
[Đố vui] → [Thời sự 19h] → [Cà phê sáng] → [V-League vòng 5] → [Phim tối thứ Bảy] → None
```

Sau bước `add_first` (tạm thời có 6):

```
head                                                                                   tail
 ↓                                                                                      ↓
[Hoạt hình] → [Đố vui] → [Thời sự 19h] → [Cà phê sáng] → [V-League vòng 5] → [Phim tối thứ Bảy] → None
```

Sau khi bỏ `tail` (còn 5):

```
head                                                              tail
 ↓                                                                 ↓
[Hoạt hình] → [Đố vui] → [Thời sự 19h] → [Cà phê sáng] → [V-League vòng 5] → None
```

("Đố vui" và "Hoạt hình" là tên viết tắt của "Đố vui cuối tuần" và "Hoạt hình cho bé".)

## 5. Bảng trường hợp biên

### `add_first(X)`

| Trường hợp | Trước | Sau | `head` | `tail` |
|---|---|---|---|---|
| Rỗng | `None` | `X -> None` | X | X |
| Một node | `A -> None` | `X -> A -> None` | X | A (giữ nguyên) |
| Nhiều node | `A -> B -> None` | `X -> A -> B -> None` | X | B (giữ nguyên) |

`add_first` không tự kiểm tra trùng; `watch` lo việc đó bằng cách gọi `remove` trước.

### `remove(X)`

| Trường hợp | Trước | Sau | `head` | `tail` | Trả về |
|---|---|---|---|---|---|
| Rỗng | `None` | `None` | None | None | `False` |
| Một node, trúng | `X -> None` | `None` | None | None | `True` |
| Một node, không trúng | `A -> None` | `A -> None` | A | A | `False` |
| Trúng `head` | `X -> A -> B -> None` | `A -> B -> None` | A | B | `True` |
| Ở giữa | `A -> X -> B -> None` | `A -> B -> None` | A | B | `True` |
| Trúng `tail` | `A -> B -> X -> None` | `A -> B -> None` | A | B (lùi lại) | `True` |
| Không có | `A -> B -> None` | `A -> B -> None` | A | B | `False` |

## 6. Độ phức tạp của `watch`

| Bước | Thời gian |
|---|---|
| `check_title` | O(1) theo n |
| `remove(title)` | O(n) |
| `add_first` | O(1) |
| `count` | O(n) |
| Bỏ `tail` khi vượt giới hạn | O(n) |

Tổng: **O(n)** thời gian, **O(1)** bộ nhớ phụ.

Xóa `tail` vẫn tốn O(n) dù đã có con trỏ `tail`, vì danh sách liên kết đơn phải đi từ `head` để tìm node đứng trước. Ở bài này n tối đa là 5 nên chi phí thực tế rất nhỏ.