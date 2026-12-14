"""Đo thời gian move_all_to_backup với n = 25 000, 50 000, 100 000 (theo mẫu timeit).

Chạy: python do_thoi_gian_phan_c.py
Mỗi n: dựng phòng ngoài phần đo (setup), đo đúng một lần gọi, lấy min của 5 lần.
"""
import timeit

from ai_phong_thi import move_all_to_backup
from phong_thi import ExamRoom

SIZES = [25_000, 50_000, 100_000]
REPEAT = 5


def build_room(n):
    room = ExamRoom(capacity=2)
    room.waiting.extend(f"HV{i % 10000:04d}" for i in range(n))
    return room


def measure(n):
    best = float("inf")
    for _ in range(REPEAT):
        room = build_room(n)
        t = timeit.timeit(lambda: move_all_to_backup(room), number=1)
        best = min(best, t)
    return best * 1000  # ms


if __name__ == "__main__":
    prev = None
    print(f"{'n':>10} | {'ms':>10} | {'ti le':>6}")
    for n in SIZES:
        ms = measure(n)
        ratio = "-" if prev is None else f"{ms / prev:.1f}"
        print(f"{n:>10} | {ms:>10.2f} | {ratio:>6}")
        prev = ms
