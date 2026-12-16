"""Tra xe theo biển số đọc từ camera cổng bãi xe Xanh SM, kể cả khi camera đọc nhầm một ký tự."""

LOOK_ALIKE = {"0": "D", "D": "0", "8": "B", "B": "8", "1": "I", "I": "1", "5": "S", "S": "5", "2": "Z", "Z": "2"}


def normalize_plate(raw):
    """Có sẵn. Bỏ dấu gạch, dấu chấm, khoảng trắng; chữ in hoa. Ví dụ "30A-123.45" thành "30A12345"."""
    return raw.replace("-", "").replace(".", "").replace(" ", "").upper()


def is_valid_plate(plate):
    """Biển (đã chuẩn hóa) hợp lệ: 2 chữ số, 1 chữ cái, rồi 4 hoặc 5 chữ số."""
    if len(plate) != 7 and len(plate) != 8:
        return False
    if not plate[:2].isdigit():
        return False
    if plate[2] < "A" or plate[2] > "Z":
        return False
    if not plate[3:].isdigit():
        return False
    return True


class PlateIndex:
    def __init__(self):
        self.plates = {}

    def add(self, raw, vehicle):
        """Ghi biển số của một xe; trả dòng thông báo."""
        plate = normalize_plate(raw)
        if not is_valid_plate(plate):
            return f"Biển số không hợp lệ: {raw}"
        if plate in self.plates:
            return f"Biển số đã có: {plate} ({self.plates[plate]})"
        self.plates[plate] = vehicle
        return f"Đã ghi {plate} -> {vehicle}"

    def find(self, raw):
        """Mã xe của biển số đọc được, không có thì None."""
        plate = normalize_plate(raw)
        if plate in self.plates:
            return self.plates[plate]
        return None

    def find_similar(self, raw):
        """Các biển đã ghi khác biển đọc được đúng một ký tự theo bảng LOOK_ALIKE, theo thứ tự vị trí ký tự."""
        plate = normalize_plate(raw)
        result = []
        # Thử đổi tối đa 1 ký tự ở từng vị trí rồi tra trực tiếp trong dict O(1)
        for i in range(len(plate)):
            ch = plate[i]
            if ch in LOOK_ALIKE:
                candidate = plate[:i] + LOOK_ALIKE[ch] + plate[i + 1:]
                if candidate in self.plates:
                    result.append(candidate)
        return result

    def gate_message(self, raw):
        """Dòng hiển thị ở cổng bãi xe."""
        plate = normalize_plate(raw)
        if plate in self.plates:
            return f"Mở cổng: {plate} ({self.plates[plate]})"
        similar = self.find_similar(raw)
        if len(similar) > 0:
            parts = ""
            for i in range(len(similar)):
                p = similar[i]
                if i > 0:
                    parts = parts + ", "
                parts = parts + f"{p} ({self.plates[p]})"
            return f"Kiểm tra lại: {plate} có thể là {parts}"
        return f"Không có xe: {plate}"


if __name__ == "__main__":
    index = PlateIndex()
    for raw, vehicle in [("30A-123.45", "XE1001"), ("51F-888.12", "XE1002"), ("30A 12346", "XE1003"),
                         ("30a12345", "XE1009"), ("3OA-111.11", "XE1004"), ("29D-555.10", "XE1005")]:
        print(index.add(raw, vehicle))
    for raw in ("30A12345", "51F-BB8.12", "30A-I23.45", "290-555.10", "30A-123.4S", "30A-123.47"):
        print(index.gate_message(raw))
