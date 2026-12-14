"""Test do trợ lý AI viết kèm ai_phong_thi.py. Chạy: python -m pytest -q test_ai_phong_thi.py

Thêm test của em ở cuối tệp, tên bắt đầu bằng test_em_.
"""
from ai_phong_thi import move_all_to_backup, note, peek_next, waiting_position
from phong_thi import ExamRoom


def room_waiting(codes):
    room = ExamRoom(capacity=2, log_size=5)
    for code in codes:
        room.waiting.append(code)
    return room


def test_note_writes_line():
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    assert "SU_CO HV2001" in room.log
    assert "SU_CO HV2002" in room.log
    assert len(room.log) == 2


def test_peek_next():
    room = room_waiting(["HV2001", "HV2002"])
    assert peek_next(room) == "HV2001"
    assert len(room.waiting) == 2


def test_move_all_to_backup():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert move_all_to_backup(room) == ["HV2001", "HV2002", "HV2003"]
    assert len(room.waiting) == 0


def test_waiting_position():
    room = room_waiting(["HV2001", "HV2002", "HV2003"])
    assert waiting_position(room, "HV2001") == 1
    assert waiting_position(room, "HV2003") == 3
    assert waiting_position(room, "HV9999") is None


# ---------------------------------------------------------------------------
# Test của em (Phần C): các trường hợp biên mà test của AI không thử
# ---------------------------------------------------------------------------

def test_em_note_dong_moi_o_ben_phai_va_thu_tu():
    # Quy ước của ExamRoom: dòng cũ ở trái, dòng mới ở phải.
    room = room_waiting([])
    note(room, "SU_CO HV2001")
    note(room, "SU_CO HV2002")
    note(room, "SU_CO HV2003")
    assert list(room.log) == ["SU_CO HV2001", "SU_CO HV2002", "SU_CO HV2003"]


def test_em_note_nhat_ky_day_bo_dong_cu_nhat():
    # log_size=5: ghi 7 dòng thì phải còn 5 dòng MỚI NHẤT (3..7), đúng thứ tự.
    room = room_waiting([])
    for i in range(1, 8):
        note(room, f"SU_CO HV200{i}")
    assert list(room.log) == [f"SU_CO HV200{i}" for i in range(3, 8)]


def test_em_note_khong_lam_mat_dong_moi_nhat_khi_day():
    room = room_waiting([])
    for i in range(1, 6):
        note(room, f"SU_CO HV200{i}")
    note(room, "SU_CO HV2006")
    assert "SU_CO HV2006" in room.log
    assert "SU_CO HV2001" not in room.log


def test_em_peek_next_hang_cho_rong_tra_none():
    room = room_waiting([])
    assert peek_next(room) is None


def test_em_peek_next_khong_lay_ra_khi_hang_co_mot_nguoi():
    room = room_waiting(["HV2001"])
    assert peek_next(room) == "HV2001"
    assert list(room.waiting) == ["HV2001"]


def test_em_move_all_to_backup_hang_rong():
    room = room_waiting([])
    assert move_all_to_backup(room) == []
    assert len(room.waiting) == 0


def test_em_move_all_to_backup_hang_dai_dung_thu_tu():
    codes = [f"HV{i:04d}" for i in range(1, 2001)]
    room = room_waiting(codes)
    assert move_all_to_backup(room) == codes
    assert len(room.waiting) == 0


def test_em_waiting_position_hang_rong():
    room = room_waiting([])
    assert waiting_position(room, "HV2001") is None
