
class Node:
    """Node lưu tên chương trình."""

    def __init__(self, value):
        self.value = value
        self.next = None


def to_text(head):
    """Chuyển danh sách liên kết thành chuỗi."""
    result = ""
    current = head

    while current is not None:
        result += str(current.value) + " -> "
        current = current.next

    return result + "None"


class ContinueList:
    """Quản lý danh sách Xem tiếp bằng danh sách liên kết đơn."""

    def __init__(self):
        self.head = None
        self.tail = None
        self._size = 0

    def add_first(self, value):
        """Thêm chương trình vào đầu danh sách."""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            new_node.next = self.head
            self.head = new_node

        self._size += 1

    def add_last(self, value):
        """Thêm chương trình vào cuối danh sách."""
        new_node = Node(value)

        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

        self._size += 1

    def count(self):
        """Trả về số chương trình trong danh sách."""
        return self._size

    def find(self, value):
        """Tìm vị trí chương trình, bắt đầu từ 0."""
        current = self.head
        index = 0

        while current is not None:
            if current.value == value:
                return index

            current = current.next
            index += 1

        return None

    def remove(self, value):
        """Xóa chương trình theo tên."""
        current = self.head
        previous = None

        while current is not None:
            if current.value == value:

                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next

                if current is self.tail:
                    self.tail = previous

                self._size -= 1

                if self.head is None:
                    self.tail = None

                return True

            previous = current
            current = current.next

        return False

    def to_text(self):
        """Trả về chuỗi biểu diễn danh sách."""
        return to_text(self.head)


def make_list():
    """Tạo danh sách mẫu gồm 4 chương trình."""
    shows = ContinueList()

    shows.add_last("Cà phê sáng")
    shows.add_last("V-League vòng 5")
    shows.add_last("Thời sự 19h")
    shows.add_last("Phim tối thứ Bảy")

    return shows


def validate_name(name):
    """Kiểm tra và chuẩn hóa tên chương trình."""
    name = name.strip()

    if len(name) < 1 or len(name) > 40:
        raise ValueError(
            "Tên chương trình phải có từ 1 đến 40 ký tự"
        )

    return name


def watch(shows, name):
    """Mở chương trình và đưa lên đầu danh sách."""
    name = validate_name(name)

    # Nếu chương trình đã ở đầu thì không cần thay đổi.
    if shows.head is not None and shows.head.value == name:
        return None

    # Xóa vị trí cũ nếu chương trình đã tồn tại.
    shows.remove(name)

    # Đưa chương trình lên đầu.
    shows.add_first(name)

    # Nếu vượt quá 5 chương trình thì xóa node cuối.
    if shows.count() > 5:
        current = shows.head

        while current.next is not shows.tail:
            current = current.next

        removed_name = shows.tail.value
        current.next = None
        shows.tail = current
        shows._size -= 1

        return removed_name

    return None


def finish(shows, name):
    """Đánh dấu chương trình đã xem xong."""
    name = validate_name(name)

    if not shows.remove(name):
        raise ValueError(
            f"Không có {name} trong danh sách xem tiếp"
        )

    return name


def next_show(shows):
    """Trả về chương trình đầu tiên cần xem tiếp."""
    if shows.head is None:
        return None

    return shows.head.value
