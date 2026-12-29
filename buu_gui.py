from bisect import bisect_left
import random
import re
import sys
import timeit


_CODE_PATTERN = re.compile(r"EE[0-9]{9}VN")
_INVALID_CODE = "Số hiệu phải có dạng EE, 9 chữ số, VN"


def make_codes():
    return ["EE100200301VN", "EE100200315VN", "EE100200342VN", "EE100200388VN", "EE100200410VN",
            "EE100200457VN", "EE100200493VN", "EE100200520VN"]


def check_code(text):
    if not isinstance(text, str):
        raise ValueError(_INVALID_CODE)
    code = text.strip().upper()
    if _CODE_PATTERN.fullmatch(code) is None:
        raise ValueError(_INVALID_CODE)
    return code


class Tracker:
    def __init__(self, codes=()):
        normalized_codes = {check_code(code) for code in codes}
        self.codes = sorted(normalized_codes)
        self.code_set = set(self.codes)

    def has_list(self, code):
        """Tìm bằng nhị phân và xác nhận phần tử ở vị trí tìm được."""
        normalized_code = check_code(code)
        index = bisect_left(self.codes, normalized_code)
        return index < len(self.codes) and self.codes[index] == normalized_code

    def has_set(self, code):
        """Kiểm tra số hiệu trong set."""
        return check_code(code) in self.code_set

    def add(self, text):
        """Nhận bưu gửi vào kho; trả (số hiệu, vị trí trong list)."""
        code = check_code(text)
        if code in self.code_set:
            raise ValueError(f"Số hiệu đã có: {code}")
        index = bisect_left(self.codes, code)
        self.codes.insert(index, code)
        self.code_set.add(code)
        return code, index

    def deliver(self, text):
        """Phát xong: bỏ số hiệu khỏi cả list và set; trả số hiệu."""
        code = check_code(text)
        if code not in self.code_set:
            raise ValueError(f"Không có số hiệu: {code}")
        index = bisect_left(self.codes, code)
        self.codes.pop(index)
        self.code_set.remove(code)
        return code

    def batch(self, text):
        """Kiểm tra nhiều số hiệu; trả (có trong kho, không có) theo thứ tự nhập."""
        raw_codes = text.replace(",", " ").split()
        if not raw_codes:
            raise ValueError("Chưa nhập số hiệu nào")
        codes = [check_code(code) for code in raw_codes]
        present = [code for code in codes if code in self.code_set]
        missing = [code for code in codes if code not in self.code_set]
        return present, missing


def benchmark(sizes=(100000, 200000, 400000), queries=20000):
    """Trả các dòng (n, ms list nhị phân, ms set, KB list, KB set)."""
    rng = random.Random(20)
    results = []
    for size in sizes:
        codes = [f"EE{number:09d}VN" for number in range(size)]
        code_set = set(codes)
        query_codes = [f"EE{rng.randrange(max(size * 2, 1)):09d}VN" for _ in range(queries)]

        def contains_list(code):
            index = bisect_left(codes, code)
            return index < len(codes) and codes[index] == code

        def list_lookup():
            return sum(contains_list(code) for code in query_codes)

        def set_lookup():
            return sum(code in code_set for code in query_codes)

        list_ms = timeit.timeit(list_lookup, number=1) * 1000
        set_ms = timeit.timeit(set_lookup, number=1) * 1000
        list_kb = sys.getsizeof(codes) / 1024
        set_kb = sys.getsizeof(code_set) / 1024
        results.append((size, list_ms, set_ms, list_kb, set_kb))
    return results
