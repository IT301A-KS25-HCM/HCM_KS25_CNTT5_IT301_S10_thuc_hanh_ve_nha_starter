# Nhật ký giữ – sửa – loại bỏ (Phần C, Mức AI: AI-2)

Họ tên: ...............................  Mã sinh viên: ...............

Quyết định: **giữ** (đúng ở mọi trường hợp, giữ nguyên), **sửa** (giữ cách làm của AI, thêm hoặc thay vài dòng), **loại bỏ** (bỏ cách làm của AI, viết lại).
Bằng chứng: tên test `test_em_` em viết hoặc số đo thời gian em tự đo, kết quả với bản của AI và với bản em đã sửa.

| Hàm | Trường hợp em thử | Test hoặc số đo | Kết quả với bản AI | Quyết định | Dòng gây lỗi và cách sửa | Kết quả sau khi sửa |
|---|---|---|---|---|---|---|
| `note` | Ghi 3 dòng liên tiếp, kiểm tra `list(room.log)` | `test_em_note_dong_moi_o_ben_phai_va_thu_tu` | Đỏ: log ra `[HV2003, HV2002, HV2001]`, ngược quy ước (dòng mới phải ở bên phải) | **Sửa** | `room.log.appendleft(text)` → `room.log.append(text)`. Giữ nguyên ý tưởng "ghi một dòng vào log", chỉ đổi đầu ghi | Xanh |
| `note` | Nhật ký đã đầy (log_size=5), ghi 7 dòng | `test_em_note_nhat_ky_day_bo_dong_cu_nhat` | Đỏ: thứ tự đảo ngược. Khi đầy, `appendleft` đẩy dòng ở bên phải ra, mà bên phải mới là phía dòng mới theo quy ước của `ExamRoom` | **Sửa** | Cùng một dòng sửa như trên | Xanh: còn 5 dòng mới nhất (3..7) đúng thứ tự |
| `note` | Nhật ký đầy, ghi dòng thứ 6: dòng mới còn không, dòng cũ nhất mất chưa | `test_em_note_khong_lam_mat_dong_moi_nhat_khi_day` | Xanh (tình cờ): kiểm tra `in`/`not in` nên không bắt được thứ tự sai. Test này chỉ có giá trị khi đi cùng hai test kiểm tra `list(room.log)` ở trên | **Sửa** | — | Xanh |
| `peek_next` | Hàng chờ rỗng | `test_em_peek_next_hang_cho_rong_tra_none` | Đỏ: `IndexError`, docstring yêu cầu trả `None` | **Sửa** | Thêm `if not room.waiting: return None` trước `return room.waiting[0]` | Xanh |
| `peek_next` | Hàng chờ chỉ có 1 người, kiểm tra không bị lấy ra | `test_em_peek_next_khong_lay_ra_khi_hang_co_mot_nguoi` | Xanh | **Giữ** phần còn lại | — | Xanh |
| `move_all_to_backup` | Hàng chờ rỗng | `test_em_move_all_to_backup_hang_rong` | Xanh | **Giữ** kết quả | — | Xanh |
| `move_all_to_backup` | Hàng chờ rất dài: 2 000 mã đúng thứ tự (kết quả) và n = 25 000 / 50 000 / 100 000 (thời gian) | `test_em_move_all_to_backup_hang_dai_dung_thu_tu` và `do_thoi_gian_phan_c.py` | Kết quả đúng nhưng chậm: `list.pop(0)` trong vòng `while` là O(n) mỗi lần, cả hàm O(n²). Khi n tăng gấp đôi, thời gian tăng gấp khoảng 4 lần (xem bảng đo) | **Sửa** (viết lại phần thân hàm) | Bỏ vòng `while queue: moved.append(queue.pop(0))`; thay bằng `moved = list(room.waiting)` rồi `room.waiting.clear()`, O(n) | Xanh; thời gian tăng xấp xỉ tuyến tính |
| `waiting_position` | Hàng chờ rỗng; mã không có; mã ở đầu và cuối | `test_em_waiting_position_hang_rong` và `test_waiting_position` của AI | Xanh. Duyệt một lượt, O(n), đúng (chỉ đọc, không lấy ra, không dùng `pop(0)`); đề không yêu cầu O(1) cho hàm này | **Giữ** | — | Xanh |

Bảng số đo `move_all_to_backup` (chép từ máy em; cách đo theo `do_thoi_gian.py` của lab Session 10):

> Lưu ý: bảng dưới là số đo khi chạy `python do_thoi_gian_phan_c.py` trong môi trường của trợ lý AI. Em cần tự chạy lại trên máy mình và thay số cho đúng trước khi nộp (số tuyệt đối mỗi máy khác nhau, nhưng tỉ lệ khi n tăng gấp đôi thì giống nhau).

| n | Bản AI (ms) | Tỉ lệ | Bản đã sửa (ms) | Tỉ lệ |
|---|---|---|---|---|
| 25 000 | 44,57 | - | 0,17 | - |
| 50 000 | 182,96 | 4,1 | 0,40 | 2,3 |
| 100 000 | 734,87 | 4,0 | 1,10 | 2,8 |

Nhận xét: bản AI tăng gấp khoảng 4 lần mỗi khi n tăng gấp đôi, đúng với O(n²). Bản đã sửa tăng gấp khoảng 2–3 lần, gần O(n).

Kết quả cuối cùng của `python -m pytest -q test_ai_phong_thi.py`: `12 passed` (4 test của AI + 8 test `test_em_`). Trước khi sửa: `3 failed, 9 passed`.

Vì sao 4 test AI viết sẵn đều xanh mà module vẫn sai? Trả lời trong 1-2 câu:

Test của AI chỉ thử đường đi "bình thường" (hàng có người, nhật ký chưa đầy, hàng ngắn) và kiểm tra bằng `in`/`len` nên không bắt được thứ tự đảo ngược, `IndexError` khi hàng rỗng, hay chi phí O(n²) khi hàng dài. Test đúng về kết quả vẫn không chứng minh được hàm đúng về thời gian.

Nếu em dùng AI trong phần này, ghi lại câu lệnh đã gửi và chỗ em không đồng ý với câu trả lời:

- Câu lệnh: (em điền câu lệnh thật em đã gửi, ví dụ: dán đề, rồi nhờ trợ lý đọc `ai_phong_thi.py` và `test_ai_phong_thi.py` để tìm trường hợp sai, viết test `test_em_`, tệp đo và nhật ký cho Phần C)
- Chỗ không đồng ý và bằng chứng: (em điền sau khi tự chạy lại và đọc kỹ. Gợi ý để em kiểm tra: lời nhắn của AI nói `appendleft` "tiện đọc" là sai quy ước của `ExamRoom`, bằng chứng là hai test `test_em_note_...` đỏ; lời nhắn "test đều xanh" không chứng minh module đúng, bằng chứng là 3 test đỏ và số đo O(n²).)
