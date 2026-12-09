class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class EditablePlaylist:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        self._nodes_by_code = {}

    def add_song(self, code, title):
        code = code.strip().upper()
        if code in self._nodes_by_code:
            return f"Bài {code} đã có trong danh sách phát."

        node = Node(f"{code} - {title.strip()}")
        if self.tail is None:
            self.head = node
        else:
            self.tail.next = node
        self.tail = node
        self._nodes_by_code[code] = node
        self.size += 1
        return f"Đã thêm: {node.value}"

    def insert_after(self, after_code, code, title):
        code = code.strip().upper()
        after_code = after_code.strip().upper()
        if code in self._nodes_by_code:
            return f"Bài {code} đã có trong danh sách phát."

        anchor = self._nodes_by_code.get(after_code)
        if anchor is None:
            return f"Không tìm thấy bài {after_code} để chèn sau."

        node = Node(f"{code} - {title.strip()}", anchor.next)
        anchor.next = node
        if anchor is self.tail:
            self.tail = node
        self._nodes_by_code[code] = node
        self.size += 1
        return f"Đã chèn: {node.value} (sau {after_code})"

    def move_to_top(self, code):
        code = code.strip().upper()
        node = self._nodes_by_code.get(code)
        if node is None:
            return f"Không tìm thấy bài {code} trong danh sách phát."
        if node is self.head:
            return f"Bài {code} đã ở đầu danh sách phát."

        previous = self.head
        while previous.next is not node:
            previous = previous.next
        previous.next = node.next
        if node is self.tail:
            self.tail = previous
        node.next = self.head
        self.head = node
        return f"Đã đưa lên đầu: {node.value}"

    def to_lines(self):
        if self.head is None:
            return ["Danh sách phát đang trống."]
        lines = []
        current = self.head
        position = 1
        while current is not None:
            lines.append(f"{position}. {current.value}")
            current = current.next
            position += 1
        return lines


if __name__ == "__main__":
    playlist = EditablePlaylist()
    print(playlist.add_song("ZM001", "Bình minh trên phố"))
    print(playlist.add_song("  zm002 ", " Mưa đêm "))
    print(playlist.add_song("ZM003", "Đường về nhà"))
    print(playlist.insert_after("zm001", "ZM004", "Phố cũ"))
    print(playlist.insert_after("ZM999", "ZM005", "Gió qua thềm"))
    print(playlist.insert_after("ZM002", "zm004", "Phố cũ"))
    print(playlist.insert_after("ZM003", "ZM005", "Gió qua thềm"))
    print(playlist.add_song("ZM006", "Ngày nắng"))
    for line in playlist.to_lines():
        print(line)
    print(playlist.move_to_top("ZM001"))
    print(playlist.move_to_top("ZM999"))
    print(playlist.move_to_top("zm006"))
    print(playlist.add_song("ZM007", "Đêm thành phố"))
    for line in playlist.to_lines():
        print(line)
    print("Số bài:", playlist.size, "| bài cuối:", playlist.tail.value)
