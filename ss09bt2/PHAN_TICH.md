
# PHÂN TÍCH VÀ THIẾT KẾ
## Bài: FPT Play Continue Watching CLI

---

# 1. BỐI CẢNH VÀ VẤN ĐỀ

## 1.1. Bối cảnh

FPT Play có chức năng Xem tiếp giúp người dùng tiếp tục theo dõi những chương trình đã mở trước đó.

Danh sách Xem tiếp có các quy tắc:
- Chương trình vừa mở được đưa lên đầu danh sách.
- Chương trình lâu không mở nằm ở cuối danh sách.
- Danh sách chỉ lưu tối đa 5 chương trình.
- Khi mở lại chương trình đã có, chương trình được chuyển lên đầu.
- Không tạo hai chương trình trùng tên.
- Khi người dùng đánh dấu đã xem xong, chương trình bị xóa khỏi danh sách.

Để quản lý danh sách, chương trình sử dụng cấu trúc dữ liệu danh sách liên kết đơn (Singly Linked List).

## 1.2. Mục tiêu

Xây dựng chương trình FPT Play Continue Watching CLI với các chức năng:

1. Xem danh sách chương trình.
2. Mở một chương trình.
3. Xem tiếp chương trình ở đầu danh sách.
4. Đánh dấu chương trình đã xem xong.
5. Thoát chương trình.

Chương trình phải xử lý đúng các trường hợp biên, cập nhật chính xác hai con trỏ `head`, `tail` và không sử dụng Python list để lưu dữ liệu.

---

# 2. PHÂN TÍCH VÀ THIẾT KẾ CẤU TRÚC DỮ LIỆU

## 2.1. Cấu trúc Node

Mỗi node đại diện cho một chương trình trong danh sách.

Node gồm hai thuộc tính:

- `value`: Lưu tên chương trình.
- `next`: Con trỏ trỏ đến node tiếp theo.

Ví dụ:

```text
Node:
    value = "Cà phê sáng"
    next = địa chỉ node tiếp theo
```

## 2.2. Cấu trúc ContinueList

Lớp `ContinueList` quản lý toàn bộ danh sách liên kết đơn.

Các thuộc tính:

- `head`: Trỏ đến node đầu tiên.
- `tail`: Trỏ đến node cuối cùng.
- `_size`: Số chương trình hiện có.

Các quy tắc quản lý:

- Danh sách rỗng: `head = None`, `tail = None`.
- Danh sách có một node: `head` và `tail` cùng trỏ đến node đó.
- Danh sách có nhiều node: `head` trỏ đến node đầu, `tail` trỏ đến node cuối.
- `tail.next` luôn bằng `None`.
- Số chương trình tối đa là 5.

## 2.3. Các phương thức chính

| Phương thức | Chức năng |
|---|---|
| `add_first(value)` | Thêm chương trình vào đầu |
| `add_last(value)` | Thêm chương trình vào cuối |
| `remove(value)` | Xóa chương trình theo tên |
| `count()` | Đếm số chương trình |
| `find(value)` | Tìm vị trí chương trình |
| `to_text()` | Chuyển danh sách thành chuỗi |

Ngoài ra, các hàm nghiệp vụ độc lập:

| Hàm | Chức năng |
|---|---|
| `make_list()` | Tạo danh sách mẫu |
| `watch(shows, name)` | Mở chương trình và đưa lên đầu |
| `finish(shows, name)` | Đánh dấu chương trình đã xem xong |
| `next_show(shows)` | Lấy chương trình đầu tiên để xem tiếp |

---

# 3. PHÂN TÍCH INPUT / OUTPUT CỦA TỪNG CHỨC NĂNG

## 3.1. Chức năng 1: Xem danh sách

### Input
Không có.

### Xử lý
1. Duyệt danh sách từ `head` đến `None`.
2. Lấy tên từng chương trình.
3. Ghép các tên bằng dấu `->`.
4. Đếm số chương trình bằng phương thức `count()`.

### Output

Ví dụ:

```text
Cà phê sáng -> V-League vòng 5 -> Thời sự 19h -> Phim tối thứ Bảy -> None
Có 4 chương trình
```

Trường hợp danh sách rỗng:

```text
None
Có 0 chương trình
```

## 3.2. Chức năng 2: Mở một chương trình

### Input
Tên chương trình do người dùng nhập.

Ví dụ:

```text
Thời sự 19h
```

### Xử lý

1. Nhận tên chương trình.
2. Xóa khoảng trắng ở đầu và cuối bằng `strip()`.
3. Kiểm tra tên có từ 1 đến 40 ký tự.
4. Kiểm tra chương trình đã tồn tại chưa.
5. Nếu chương trình đã ở đầu, không thay đổi danh sách.
6. Nếu chương trình tồn tại ở vị trí khác, xóa node cũ.
7. Thêm chương trình vào đầu bằng `add_first()`.
8. Nếu số chương trình vượt quá 5, xóa chương trình cuối.
9. Cập nhật lại `tail` và `_size`.

### Output khi mở thành công

```text
Đang xem: Thời sự 19h.
```

### Output khi vượt quá giới hạn 5 chương trình

```text
Đã bỏ chương trình cũ nhất: Phim tối thứ Bảy.
```

### Trường hợp dữ liệu sai

Tên rỗng:

```text
Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự
```

Tên dài hơn 40 ký tự:

```text
Lỗi: Tên chương trình phải có từ 1 đến 40 ký tự
```

### Trường hợp chương trình đã tồn tại

Nếu chương trình đang ở đầu:
- Không tạo node mới.
- Không thay đổi số lượng.
- Không thay đổi thứ tự danh sách.

Nếu chương trình nằm ở cuối:
- Xóa node cũ.
- Cập nhật `tail` về node đứng trước.
- Thêm chương trình lên đầu.

## 3.3. Chức năng 3: Xem tiếp

### Input
Không có.

### Xử lý

1. Kiểm tra danh sách có rỗng không.
2. Nếu có chương trình, lấy giá trị tại `head`.
3. Nếu danh sách rỗng, trả về `None`.

### Output khi có chương trình

```text
Tiếp tục xem: V-League vòng 5
```

### Output khi danh sách rỗng

Không có chương trình để xem tiếp.

Hàm `next_show()` trả về `None` và không làm thay đổi danh sách.

## 3.4. Chức năng 4: Đánh dấu đã xem xong

### Input
Tên chương trình cần xóa khỏi danh sách.

Ví dụ:

```text
Cà phê sáng
```

### Xử lý

1. Nhập tên chương trình.
2. Chuẩn hóa bằng `strip()`.
3. Kiểm tra tên có từ 1 đến 40 ký tự.
4. Tìm chương trình trong danh sách.
5. Nếu tìm thấy, gọi `remove()` để xóa node.
6. Cập nhật `head`, `tail` và `_size`.
7. Nếu không tìm thấy, phát sinh `ValueError`.

### Output khi thành công

```text
Đã xem xong Cà phê sáng.
```

### Output khi không tìm thấy

```text
Lỗi: Không có Ca nhạc trong danh sách xem tiếp
```

## 3.5. Chức năng 5: Thoát

### Input

Người dùng chọn số 5.

### Xử lý

- Hiển thị thông báo thoát.
- Kết thúc vòng lặp menu.

### Output

```text
Hẹn gặp lại trên FPT Play!
```

---

# 4. THIẾT KẾ LUỒNG CHƯƠNG TRÌNH

## 4.1. Luồng hoạt động tổng quát

1. Khởi tạo danh sách mẫu bằng `make_list()`.
2. Hiển thị menu chức năng.
3. Nhận lựa chọn của người dùng.
4. Kiểm tra lựa chọn.
5. Thực hiện chức năng tương ứng.
6. Nếu dữ liệu không hợp lệ, hiển thị thông báo lỗi.
7. Quay lại menu sau mỗi thao tác.
8. Nếu người dùng chọn 5, kết thúc chương trình.

## 4.2. Mã giả

```text
BẮT ĐẦU

    shows = make_list()

    LẶP:

        HIỂN THỊ MENU
        NHẬP lựa chọn

        NẾU lựa chọn = 1:
            HIỂN THỊ danh sách
            HIỂN THỊ số chương trình

        NẾU lựa chọn = 2:
            NHẬP tên chương trình
            KIỂM TRA tên hợp lệ

            NẾU tên đã ở đầu:
                GIỮ NGUYÊN danh sách

            NGƯỢC LẠI:
                XÓA chương trình cũ nếu tồn tại
                THÊM chương trình vào đầu

            NẾU số lượng > 5:
                XÓA chương trình cuối

            HIỂN THỊ kết quả

        NẾU lựa chọn = 3:
            LẤY chương trình đầu tiên

            NẾU danh sách rỗng:
                HIỂN THỊ thông báo
            NGƯỢC LẠI:
                HIỂN THỊ tên chương trình

        NẾU lựa chọn = 4:
            NHẬP tên chương trình
            KIỂM TRA tên hợp lệ

            NẾU tìm thấy:
                XÓA chương trình
                HIỂN THỊ thành công
            NGƯỢC LẠI:
                HIỂN THỊ thông báo lỗi

        NẾU lựa chọn = 5:
            HIỂN THỊ thông báo thoát
            DỪNG vòng lặp

        NẾU lựa chọn không hợp lệ:
            HIỂN THỊ thông báo lỗi

KẾT THÚC
```

---

# 5. SƠ ĐỒ HEAD, TAIL VÀ CÁC NODE

## 5.1. Danh sách ban đầu

Danh sách mẫu gồm 4 chương trình:

```text
head
 |
 v
Cà phê sáng -> V-League vòng 5 -> Thời sự 19h
                                           |
                                           v
              Phim tối thứ Bảy -> None
                       ^
                       |
                      tail
```

## 5.2. Mở lại chương trình ở cuối danh sách

Giả sử mở lại chương trình `Phim tối thứ Bảy`.

### Trước khi mở

```text
head
 |
 v
A -> B -> C -> D -> None
                   ^
                   |
                  tail
```

Trong đó:

- A: Cà phê sáng.
- B: V-League vòng 5.
- C: Thời sự 19h.
- D: Phim tối thứ Bảy.

### Các bước xử lý

Bước 1: Tìm node D và node đứng trước là C.

Bước 2: Nối C với `None`.

Bước 3: Cập nhật `tail = C`.

Bước 4: Đưa D lên đầu danh sách.

### Sau khi mở

```text
head
 |
 v
D -> A -> B -> C -> None
                        ^
                        |
                       tail
```

Danh sách vẫn có 4 chương trình và không có node bị mất.

## 5.3. Mở chương trình thứ sáu

Giả sử danh sách đã có đủ 5 chương trình:

```text
head
 |
 v
A -> B -> C -> D -> E -> None
                             ^
                             |
                            tail
```

Mở chương trình mới F.

### Bước 1: Thêm F vào đầu

```text
head
 |
 v
F -> A -> B -> C -> D -> E -> None
                                  ^
                                  |
                                 tail
```

Lúc này có 6 chương trình.

### Bước 2: Xóa chương trình cuối E

- Tìm node đứng trước tail là D.
- Cập nhật `D.next = None`.
- Cập nhật `tail = D`.
- Giảm số lượng chương trình đi 1.

### Kết quả

```text
head
 |
 v
F -> A -> B -> C -> D -> None
                        ^
                        |
                       tail
```

Thông báo:

```text
Đã bỏ chương trình cũ nhất: E.
```

Danh sách còn đúng 5 chương trình.

## 5.4. Trường hợp danh sách rỗng

Trước khi xóa node duy nhất:

```text
head, tail
    |
    v
    A -> None
```

Sau khi xóa:

```text
head = None
tail = None
```

Khi thêm chương trình mới B:

```text
head, tail
    |
    v
    B -> None
```

Cả hai con trỏ cùng trỏ đến node mới.

---

# 6. PHÂN TÍCH CÁC TRƯỜNG HỢP BIÊN

## 6.1. Phương thức add_first()

| Trường hợp | Xử lý | Kết quả mong đợi |
|---|---|---|
| Danh sách rỗng | Tạo node mới | head và tail cùng trỏ node mới |
| Một node | Thêm node vào đầu | head thay đổi, tail giữ nguyên |
| Nhiều node | Thêm node vào đầu | Node mới trở thành head |
| Chương trình trùng | Kiểm tra trước khi thêm trong watch | Không tạo node trùng |

## 6.2. Phương thức remove(value)

| Trường hợp | Xử lý | Kết quả mong đợi |
|---|---|---|
| Danh sách rỗng | Không tìm thấy node | Trả về False |
| Một node | Xóa node duy nhất | head và tail bằng None |
| Trúng head | Cập nhật head | Node đầu bị xóa |
| Trúng node giữa | Nối node trước với node sau | Node cần xóa bị loại khỏi danh sách |
| Trúng tail | Cập nhật tail về node trước | tail trỏ đúng node cuối |
| Không có chương trình | Duyệt hết danh sách | Trả về False |

## 6.3. Các trường hợp dữ liệu sai

| Trường hợp | Ví dụ | Kết quả |
|---|---|---|
| Tên hợp lệ | Thời sự 19h | Chấp nhận |
| Tên có khoảng trắng hai đầu | " Thời sự 19h " | Loại bỏ khoảng trắng |
| Tên rỗng | "" | Báo lỗi |
| Chỉ có khoảng trắng | "   " | Báo lỗi |
| Tên dài hơn 40 ký tự | Chuỗi 41 ký tự | Báo lỗi |
| Chương trình không tồn tại | Ca nhạc | Báo không có chương trình |
| Menu sai | x | Báo lựa chọn không hợp lệ |
| Danh sách rỗng | Không có node | Xem tiếp trả về None |

---

# 7. PHÂN TÍCH ĐỘ PHỨC TẠP BIG-O

Gọi n là số chương trình trong danh sách.

| Phương thức | Chức năng | Độ phức tạp |
|---|---|---|
| add_first() | Thêm chương trình vào đầu | O(1) |
| add_last() | Thêm chương trình vào cuối | O(1) |
| count() | Đếm số chương trình | O(1) |
| find() | Tìm chương trình | O(n) |
| remove() | Tìm và xóa chương trình | O(n) |
| to_text() | Duyệt danh sách | O(n) |
| watch() | Mở chương trình và cập nhật danh sách | O(n) |
| finish() | Tìm và xóa chương trình | O(n) |
| next_show() | Lấy chương trình đầu tiên | O(1) |

## Giải thích

- `add_first()` có độ phức tạp O(1) vì chỉ cần tạo node và cập nhật con trỏ head.
- `add_last()` có độ phức tạp O(1) vì sử dụng con trỏ tail.
- `count()` có độ phức tạp O(1) vì số lượng node được lưu trong `_size`.
- `find()` có độ phức tạp O(n) vì cần duyệt danh sách để tìm chương trình.
- `remove()` có độ phức tạp O(n) vì cần tìm node và cập nhật liên kết.
- `to_text()` có độ phức tạp O(n) vì phải duyệt toàn bộ danh sách.
- `watch()` có độ phức tạp O(n) do có thể phải tìm và xóa chương trình cũ trước khi thêm lên đầu.
- `finish()` có độ phức tạp O(n) do phải tìm chương trình cần xóa.
- `next_show()` có độ phức tạp O(1) vì chỉ lấy giá trị tại head.

Do danh sách giới hạn tối đa 5 chương trình nên số thao tác thực tế rất nhỏ.

---

# 8. KẾT LUẬN

Chương trình FPT Play Continue Watching CLI được xây dựng bằng cấu trúc dữ liệu danh sách liên kết đơn với hai con trỏ `head` và `tail`.

Các chức năng chính đã được triển khai:
- Xem danh sách chương trình.
- Mở chương trình và đưa lên đầu.
- Xem tiếp chương trình đầu tiên.
- Đánh dấu chương trình đã xem xong.
- Thoát chương trình.

Chương trình xử lý được các trường hợp biên như:
- Mở lại chương trình đang ở cuối danh sách.
- Danh sách rỗng.
- Danh sách chỉ có một node.
- Danh sách đạt giới hạn 5 chương trình.
- Chương trình bị trùng tên.
- Tên chương trình không hợp lệ.
- Xóa chương trình ở đầu, giữa hoặc cuối.

Việc sử dụng danh sách liên kết đơn giúp quản lý các chương trình linh hoạt, cập nhật chính xác các con trỏ và đảm bảo không bị mất dữ liệu khi thêm hoặc xóa node.

Qua bài tập, có thể hiểu rõ hơn về cấu trúc danh sách liên kết đơn, cách quản lý `head`, `tail`, thao tác thêm, xóa node và ứng dụng cấu trúc dữ liệu vào chức năng Xem tiếp của một ứng dụng giải trí.
