# Sau lệnh express_orders.insert(0, "GE100-FAST"), danh sách thay đổi thế nào?
# Phần tử "GE100-FAST" được chèn vào vị trí đầu tiên (index 0). Toàn bộ các phần tử cũ bị đẩy lùi sang phải một vị trí.

# Danh sách chuyển từ: ["GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]
# Thành: ["GE100-FAST", "GE101", "GE102-WRONG", "GE103-CANCEL", "GE104"]

# Vì sao dòng express_orders[1] = "GE102-UPDATED" sửa nhầm "GE101" thay vì "GE102-WRONG"?
#  Do tác động của lệnh insert(0, ...) ở trên, chỉ số (index) của các phần tử đã bị thay đổi. Lúc này, "GE101" đã bị đẩy từ index 0 sang index 1. Do đó, lệnh express_orders[1] vô tình ghi đè lên "GE101".

# Sau khi chèn "GE100-FAST", "GE102-WRONG" nằm ở index nào?
#  "GE102-WRONG" đã bị đẩy từ index 1 sang index 2.

# Vì sao dòng express_orders.pop(3) không xóa đúng đơn hàng bị hủy?
#  Sau bước sửa sai ở trên, danh sách hiện tại là: ['GE100-FAST', 'GE102-UPDATED', 'GE102-WRONG', 'GE103-CANCEL', 'GE104'].

# Vị trí index 3 lúc này tương ứng với phần tử "GE103-CANCEL". Lệnh này thực chất có xóa "GE103-CANCEL", nhưng vì các bước trước đó đã làm sai lệch toàn bộ cấu trúc dữ liệu của danh sách nên tổng thể kết quả nghiệp vụ bị sai.

# Nếu muốn xóa đúng đơn hàng "GE103-CANCEL", nên dùng remove() như thế nào?
#  Phương thức remove() xóa phần tử theo giá trị trực tiếp mà không cần quan tâm đến chỉ số index hiện tại của nó. Cú pháp đúng sẽ là:

# express_orders.remove("GE103-CANCEL")
# Phương thức pop() không truyền index sẽ lấy phần tử ở đâu trong danh sách?
#  Mặc định sẽ lấy và loại bỏ phần tử cuối cùng (phần tử đuôi) của danh sách.

# Vì sao dòng current_order = express_orders.pop() lấy sai đơn hàng đang giao?
#  Nghiệp vụ yêu cầu lấy đơn hàng đầu tiên (đơn hỏa tốc vừa chèn vào đầu). Do không truyền index, lệnh này đã lấy phần tử cuối cùng là "GE104".
# Muốn lấy đơn hàng đầu tiên trong danh sách ra để giao, cần viết lệnh như thế nào?
#  Cần truyền chỉ số 0 vào hàm pop:
# current_order = express_orders.pop(0)
# Muốn chương trình cho ra kết quả đúng, cần sửa lại những dòng nào?
# Cần sửa lại chỉ số cập nhật đơn hàng sai (từ 1 thành 2), sử dụng đúng phương thức xóa đơn hàng hủy, và chỉ định rõ index 0 khi pop() đơn hàng đầu tiên.

# 1. Danh sách đơn hàng ban đầu
express_orders = ["GE101", "GE102-WRONG", "GE103-CANCEL"]

# 2. Thêm đơn hàng mới vào cuối danh sách
# Trạng thái list sau lệnh: ['GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']
express_orders.append("GE104")

# 3. Chèn đơn hàng hỏa tốc vào đầu danh sách
# Trạng thái list sau lệnh: ['GE100-FAST', 'GE101', 'GE102-WRONG', 'GE103-CANCEL', 'GE104']
express_orders.insert(0, "GE100-FAST")

# 4. Sửa mã đơn hàng bị nhập sai
# Lúc này "GE102-WRONG" đã dịch chuyển sang index 2 do có phần tử hỏa tốc chèn vào đầu
express_orders[2] = "GE102-UPDATED"

# 5. Xóa đơn hàng bị khách hủy
# An toàn nhất là xóa theo giá trị bằng remove(), không sợ sai lệch index
express_orders.remove("GE103-CANCEL")

# 6. Lấy đơn hàng đầu tiên ra để bắt đầu giao (Đơn hỏa tốc GE100-FAST)
current_order = express_orders.pop(0)

# --- IN KẾT QUẢ KIỂM TRA ---
print("Danh sách đơn hàng còn lại:", express_orders)
print("Đơn hàng đang giao:", current_order)