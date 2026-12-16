# Phân tích và thiết kế: đặt cọc CellphoneS

## 1. Input / Output

| Chức năng | Dữ liệu nhập (kiểu) | Kết quả in ra khi hợp lệ | Thông báo trong các bẫy |
|---|---|---|---|
| Xem toàn bộ | Lựa chọn (str) | Danh sách khách, tổng số khách | Lựa chọn không hợp lệ. |
| Xem một trang | Vị trí bắt đầu (str) | Tối đa 3 khách, kèm vị trí | Vị trí phải là số nguyên; Vị trí phải từ 1 đến n |
| Đặt cọc | Mã khách (str) | Mã khách và vị trí cuối | Mã sai định dạng; khách đã tồn tại |
| Chèn ưu tiên | Mã khách, vị trí (str) | Mã khách và vị trí được chèn | Mã sai/trùng; vị trí không hợp lệ |
| Hủy suất | Vị trí (str) | Mã khách bị hủy và vị trí | Danh sách đặt cọc đang trống; vị trí không hợp lệ |
| Thoát | Lựa chọn 5 | Thông báo tạm biệt | Lựa chọn không hợp lệ |

## 2. Luồng chương trình

1. Khởi tạo danh sách liên kết gồm KH101 đến KH105.
2. Hiển thị menu và nhận lựa chọn.
3. Dùng `match case` xử lý:
   - `1`: Xem toàn bộ hoặc xem một trang 3 khách.
   - `2`: Kiểm tra mã, thêm khách vào cuối.
   - `3`: Kiểm tra mã, kiểm tra vị trí, chèn khách ưu tiên.
   - `4`: Kiểm tra danh sách, kiểm tra vị trí, hủy khách.
   - `5`: Thoát chương trình.
4. Dùng `try-except` bắt lỗi và in thông báo.
5. Quay lại menu cho đến khi chọn thoát.

## 3. Sơ đồ con trỏ khi chèn, hủy

**Chèn vào đầu (index = 0):**

```text
Trước: head -> A -> B -> C -> None
Sau:   head -> X -> A -> B -> C -> None
```
- `new_node.next = head`
- `head = new_node`

**Chèn vào giữa:**

```text
Trước: A -> B -> C -> None
Sau:   A -> B -> X -> C -> None
```
- `prev.next = new_node`
- `new_node.next = current`

**Chèn vào cuối:**

```text
Trước: A -> B -> None
Sau:   A -> B -> X -> None
```
- `prev.next = new_node`
- `new_node.next = current`
- `tail = new_node`

**Hủy ở cuối:**

```text
Trước: A -> B -> C -> None
Sau:   A -> B -> None
```
- `prev.next = current.next`
- `tail = prev`

**Hủy ở đầu:** `head = current.next`. Nếu danh sách rỗng sau khi xóa thì `tail = None`.

## 4. Số node đi qua và Big-O

| Phương thức | Số node đi qua (vị trí k) | Big-O |
|---|---|---|
| `count()` | n node | O(n) |
| `get(k)` | k + 1 node | O(n) |
| `insert_at(k)` | k node | O(n) |
| `remove_at(k)` | k + 1 node | O(n) |
| `add_last()` | 0 node | O(1) |
| `page()` | Tối đa 3 node để lấy dữ liệu, nhưng kiểm tra vị trí cần đếm danh sách | O(n) |

## 5. So với list Python

- Linked List: Chèn hoặc xóa ở đầu chỉ cần thay đổi liên kết, O(1).
- Python List: Chèn hoặc xóa ở đầu phải dịch chuyển các phần tử phía sau, O(n).
- Linked List: Truy cập theo chỉ số phải duyệt từ đầu, O(n).
- Python List: Truy cập theo chỉ số trực tiếp, O(1).

**Kết luận:** Linked List phù hợp khi thường xuyên chèn, xóa; Python List phù hợp khi thường xuyên truy cập phần tử theo chỉ số.