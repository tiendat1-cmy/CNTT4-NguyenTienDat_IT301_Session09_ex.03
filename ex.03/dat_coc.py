
"""Nghiệp vụ danh sách đặt cọc trước điện thoại mới của CellphoneS."""

PAGE_SIZE = 3


class Node:
    def __init__(self, value, next=None):
        self.value = value
        self.next = next


class PreorderList:
    """Danh sách liên kết đơn có head và tail."""

    def __init__(self):
        self.head = None
        self.tail = None

    def to_text(self):
        """Chuỗi dạng A -> B -> None."""
        parts = []
        current = self.head
        while current is not None:
            parts.append(str(current.value))
            current = current.next
        return " -> ".join(parts + ["None"])

    def count(self):
        """Đếm số node bằng cách duyệt từ head."""
        total = 0
        current = self.head
        while current is not None:
            total += 1
            current = current.next
        return total

    def add_last(self, value):
        """Thêm node vào cuối danh sách."""
        new_node = Node(value)
        if self.head is None:
            self.head = new_node
            self.tail = new_node
        else:
            self.tail.next = new_node
            self.tail = new_node

    def get(self, index):
        """Lấy giá trị node tại chỉ số index."""
        if type(index) is not int or index < 0:
            raise IndexError("Chỉ số ngoài phạm vi")
        current = self.head
        position = 0
        while current is not None and position < index:
            current = current.next
            position += 1
        if current is None:
            raise IndexError("Chỉ số ngoài phạm vi")

        return current.value

    def insert_at(self, index, value):
        """Chèn node tại chỉ số index."""
        total = self.count()
        if type(index) is not int or index < 0 or index > total:
            raise IndexError("Chỉ số ngoài phạm vi")
        new_node = Node(value)

        # Chèn vào đầu
        if index == 0:
            new_node.next = self.head
            self.head = new_node
            if self.tail is None:
                self.tail = new_node
            return

        # Tìm node đứng trước vị trí cần chèn
        previous = self.head
        for _ in range(index - 1):
            previous = previous.next
        new_node.next = previous.next
        previous.next = new_node
        # Nếu chèn cuối thì cập nhật tail
        if new_node.next is None:
            self.tail = new_node

    def remove_at(self, index):
        """Xóa node tại index và trả về giá trị."""
        total = self.count()
        if type(index) is not int or index < 0 or index >= total:
            raise IndexError("Chỉ số ngoài phạm vi")

        # Xóa node đầu
        if index == 0:
            removed = self.head
            self.head = self.head.next
            if self.head is None:
                self.tail = None
            return removed.value
        # Tìm node đứng trước node cần xóa
        previous = self.head
        for _ in range(index - 1):
            previous = previous.next
        removed = previous.next
        previous.next = removed.next
        # Nếu xóa cuối thì cập nhật tail
        if removed is self.tail:
            self.tail = previous
        return removed.value


def make_list():
    """Tạo danh sách mẫu KH101 đến KH105."""
    customers = PreorderList()
    for k in range(101, 106):
        customers.add_last("KH%d" % k)
    return customers


def check_code(customers, text):
    """Chuẩn hóa và kiểm tra mã khách."""
    code = text.strip().upper()
    if (
        len(code) != 5
        or code[:2] != "KH"
        or not code[2:].isdigit()
    ):
        raise ValueError("Mã khách phải có dạng KH và 3 chữ số")
    current = customers.head
    while current is not None:
        if current.value == code:
            raise ValueError(f"Khách {code} đã có trong danh sách")
        current = current.next
    return code


def parse_position(text, largest):
    """Chuyển vị trí nhập thành số nguyên từ 1 đến largest."""
    try:
        position = int(text.strip())
    except (ValueError, AttributeError):
        raise ValueError("Vị trí phải là số nguyên")
    # Không chấp nhận số dạng 1.5 hoặc +1
    if str(position) != text.strip():
        raise ValueError("Vị trí phải là số nguyên")
    if position < 1 or position > largest:
        raise ValueError(f"Vị trí phải từ 1 đến {largest}")
    return position


def deposit(customers, text):
    """Nhận đặt cọc và thêm khách vào cuối."""
    code = check_code(customers, text)
    customers.add_last(code)
    return code, customers.count()


def prioritize(customers, text, position_text):
    """Chèn khách ưu tiên vào vị trí được chọn."""
    # Phải kiểm tra mã trước vị trí
    code = check_code(customers, text)
    position = parse_position(
        position_text,
        customers.count() + 1
    )
    customers.insert_at(position - 1, code)
    return code, position


def cancel_at(customers, position_text):
    """Hủy suất theo vị trí."""
    total = customers.count()
    if total == 0:
        raise ValueError("Danh sách đặt cọc đang trống")
    position = parse_position(position_text, total)
    code = customers.remove_at(position - 1)
    return code, position


def page(customers, start_text):
    """Lấy tối đa 3 khách từ vị trí bắt đầu."""
    total = customers.count()
    start = parse_position(start_text, total)
    result = []
    current = customers.head
    index = 1
    # Đi đến node bắt đầu
    while current is not None and index < start:
        current = current.next
        index += 1
    # Lấy tối đa PAGE_SIZE khách
    while current is not None and len(result) < PAGE_SIZE:
        result.append((index, current.value))
        current = current.next
        index += 1
    return result
