# PHÂN TÍCH LỖI — BÀI 7: BỎ MÓN KHỎI GIỎ HÀNG GRABFOOD

## 1. Chạy tay `pop(0)` trên giỏ `["A", "B", "C"]` (mã hiện tại)

Trạng thái ban đầu: `_data = ["A", "B", "C"]`, `_size = 3`, `moves = 0`.
`index = _normalize_index(0)` -> `0`, `value = _data[0]` -> `"A"`.

Vòng lặp `for j in range(0, 2):`
- `j = 0`: `_data[0] = _data[1]` (`"B"`), `moves = 1` -> `_data = ["B", "B", "C"]`, `_size = 3`
- `j = 1`: `_data[1] = _data[2]` (`"C"`), `moves = 2` -> `_data = ["B", "C", "C"]`, `_size = 3`

Sau vòng dịch:
- `_data = ["B", "C", "C"]`
- `_size = 3`

**Các bước còn thiếu so với đặc tả:**
1. Không giảm `_size` đi `1` (`self._size -= 1`).
2. Không gán ô cuối cùng sau khi dồn (`self._data[self._size] = None`, tức ô chỉ số `2`) về `None` để giải phóng tham chiếu thừa.

---

## 2. Vì sao lần gọi `pop()` đầu tiên trả đúng `"Chè"` nhưng giỏ vẫn còn `"Chè"`?

Ban đầu giỏ có `["Phở bò", "Trà đá", "Bánh mì", "Trà đá", "Chè"]` với `_size = 5`.
Khi gọi `pop()` (mặc định `index = -1`, chuẩn hóa thành `index = 4`):
- `value = _data[4]` lấy đúng `"Chè"`.
- Vòng lặp `for j in range(4, 4):` không chạy vì khoảng rỗng (không có phần tử phía sau chỉ số `4` để dồn).
- Do thiếu `self._size -= 1` và `self._data[self._size] = None`, `_size` vẫn bằng `5` và `_data[4]` vẫn giữ `"Chè"`. Vì vậy `items()` duyệt `range(self._size)` (`0..4`) vẫn in ra đủ 5 món, trong đó có `"Chè"` ở cuối.

---

## 3. Chạy tay `remove("Trà đá")` của mã hiện tại trên `["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"]`

Trạng thái đầu vào ở bước này: `_data = ["Trà đá", "Bánh mì", "Trà đá", "Chè", "Chè"]`, `_size = 5` (do hai lần `pop` trước đó không giảm `_size`).
`for j in range(5):` (lưu ý `range(5)` sinh dãy cố định `0, 1, 2, 3, 4` trước khi vào vòng):

- `j = 0`: `checks = 1`, `_data[0] == "Trà đá"` (khớp) -> gọi `self.pop(0)`:
  - Dịch `j` từ `0` đến `3`: `_data` thành `["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]` (`moves` tăng `4`), `_size` vẫn là `5`.
  - Sau vòng: `j = 0`, `_size = 5`, `_data = ["Bánh mì", "Trà đá", "Chè", "Chè", "Chè"]`.
- `j = 1`: `checks = 2`, `_data[1] == "Trà đá"` (khớp) -> gọi `self.pop(1)`:
  - Dịch `j` từ `1` đến `3`: `_data` thành `["Bánh mì", "Chè", "Chè", "Chè", "Chè"]` (`moves` tăng `3`), `_size` vẫn là `5`.
  - Sau vòng: `j = 1`, `_size = 5`, `_data = ["Bánh mì", "Chè", "Chè", "Chè", "Chè"]`.
- `j = 2`: `checks = 3`, `_data[2]` là `"Chè"` != `"Trà đá"` -> `_size = 5`, `_data = ["Bánh mì", "Chè", "Chè", "Chè", "Chè"]`.
- `j = 3`: `checks = 4`, `_data[3]` là `"Chè"` != `"Trà đá"` -> `_size = 5`, `_data = ["Bánh mì", "Chè", "Chè", "Chè", "Chè"]`.
- `j = 4`: `checks = 5`, `_data[4]` là `"Chè"` != `"Trà đá"` -> `_size = 5`, `_data = ["Bánh mì", "Chè", "Chè", "Chè", "Chè"]`.

**Vì sao vòng lặp không dừng sau lần khớp đầu?**
Trong phương thức `remove`, sau khi gọi `self.pop(j)` không có câu lệnh `return` (hoặc `break`), nên vòng `for` tiếp tục chạy hết các chỉ số còn lại và xóa luôn lần xuất hiện thứ hai của `"Trà đá"`. Đồng thời, vì `pop` không giảm `_size`, các phần tử cuối liên tục bị lặp lại.

---

## 4. Nếu đã sửa `pop` nhưng `remove` vẫn không dừng sau lần khớp đầu, xóa hai ly `"Trà đá"` liền nhau sẽ ra sao?

Giả sử giỏ có `["Trà đá", "Trà đá", "Phở"]` (`_size = 3`):
- Khi `j = 0`: khớp `"Trà đá"`, gọi `pop(0)` -> giỏ còn `["Trà đá", "Phở"]` (`_size = 2`). Ly `"Trà đá"` thứ hai bị dồn về chỉ số `0`.
- Sang vòng kế tiếp, `j` tăng lên `1` -> **bỏ qua** ly `"Trà đá"` vừa dồn sang chỉ số `0` (nếu có 2 ly `"Trà đá"` không liền nhau thì ly thứ hai ở vị trí sau sẽ bị xóa nhầm).
- Nếu có hai ly `"Trà đá"` liền nhau ở vị trí `1` và `2` trong `["Phở", "Trà đá", "Trà đá"]`:
  - `j = 1`: xóa phần tử ở chỉ số `1`, ly `"Trà đá"` ở chỉ số `2` dồn lên chỉ số `1`, `_size` giảm còn `2`.
  - Vòng lặp tăng `j` lên `2`, lúc này `range(self._size)` là `range(2)` nên dừng lại -> **ly `"Trà đá"` thứ hai không bị xóa** (chỉ xóa được 1 ly thay vì toàn bộ). Ngoài ra, nếu có phần tử khác khớp ở phía sau hoặc `self._size` thay đổi trong lúc duyệt, việc không `return` sau lần khớp đầu tiên làm sai lệch hành vi "chỉ xóa lần xuất hiện đầu tiên" của `remove`.

---

## 5. Số lượt so sánh (`checks`), số lượt dịch (`moves`) và độ phức tạp Big-O của `remove`

Gọi $n$ là kích thước giỏ (`_size`) trước khi gọi `remove(value)` (giả sử `pop` hoạt động đúng và trả về phần tử đã xóa).

- **Món ở đầu (`index = 0`):**
  - `checks` (trong `remove`): `1` lượt so sánh.
  - `moves` (cộng dồn trong `pop(0)`): `n - 1` lần dịch tham chiếu.
  - Big-O: `O(n)` (do dịch chuyển `n - 1` phần tử).

- **Món ở cuối (`index = n - 1`):**
  - `checks` (trong `remove`): `n` lượt so sánh.
  - `moves` (cộng dồn trong `pop(n - 1)`): `0` lần dịch tham chiếu.
  - Big-O: `O(n)` (do duyệt qua `n` phần tử để tìm).

- **Món không có trong giỏ:**
  - `checks` (trong `remove`): `n` lượt so sánh.
  - `moves`: `0` lần dịch tham chiếu (sau đó ném `ValueError("không tìm thấy món")`).
  - Big-O: `O(n)`.

**Tổng quát:**
- Thời gian (số phép so sánh + dịch chuyển): $O(n)$ trong trường hợp xấu nhất và trung bình; $O(1)$ chỉ khi $n$ cố định nhỏ không phụ thuộc đầu vào.
- Không gian phụ trợ: $O(1)$.

---

## 6. Bốn bộ dữ liệu thử và kết quả mong đợi

1. **Giỏ một món:** `Basket(["Phở bò"])` gọi `pop()`
   - Trả về: `"Phở bò"`
   - Giỏ sau khi `pop()`: `[]`, `len(basket) == 0`, `_data[0] is None`.

2. **Gọi `pop` trên giỏ rỗng:** `Basket([])` gọi `pop()`
   - Kết quả mong đợi: ném ngoại lệ `IndexError` (`"Chỉ số ngoài phạm vi phần tử"`).

3. **Hai món trùng liền nhau:** `Basket(["Trà đá", "Trà đá", "Bánh mì"])` gọi `remove("Trà đá")`
   - Kết quả mong đợi: chỉ xóa ly `"Trà đá"` đầu tiên, giỏ còn `["Trà đá", "Bánh mì"]`, `len(basket) == 2`.

4. **Bỏ món không có trong giỏ:** `Basket(["Phở bò", "Chè"])` gọi `remove("Bún chả")`
   - Kết quả mong đợi: ném ngoại lệ `ValueError` với thông báo `"không tìm thấy món"`, giỏ giữ nguyên `["Phở bò", "Chè"]`.