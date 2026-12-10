MAX_SHOWS = 5
MAX_TITLE_LENGTH = 40


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class ContinueList:
    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def add_first(self, value):
        self.head = Node(value, self.head)
        if self.tail is None:
            self.tail = self.head

    def add_last(self, value):
        new_node = Node(value)
        if self.tail is None:
            self.head = new_node
        else:
            self.tail.next = new_node
        self.tail = new_node

    def count(self):
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def find(self, value):
        position = 0
        current = self.head
        while current is not None:
            if current.value == value:
                return position
            position += 1
            current = current.next
        return None

    def remove(self, value):
        previous = None
        current = self.head
        while current is not None:
            if current.value == value:
                if previous is None:
                    self.head = current.next
                else:
                    previous.next = current.next
                if current is self.tail:
                    self.tail = previous
                return True
            previous = current
            current = current.next
        return False


def make_list():
    shows = ContinueList()
    for title in ["Cà phê sáng", "V-League vòng 5", "Thời sự 19h", "Phim tối thứ Bảy"]:
        shows.add_last(title)
    return shows


def check_title(text):
    title = text.strip()
    if not 1 <= len(title) <= MAX_TITLE_LENGTH:
        raise ValueError("Tên chương trình phải có từ 1 đến 40 ký tự")
    return title


def watch(shows, text):
    title = check_title(text)
    shows.remove(title)
    shows.add_first(title)
    if shows.count() <= MAX_SHOWS:
        return None
    oldest_title = shows.tail.value
    shows.remove(oldest_title)
    return oldest_title


def finish(shows, text):
    title = check_title(text)
    if not shows.remove(title):
        raise ValueError(f"Không có {title} trong danh sách xem tiếp")
    return title


def next_show(shows):
    if shows.head is None:
        return None
    return shows.head.value