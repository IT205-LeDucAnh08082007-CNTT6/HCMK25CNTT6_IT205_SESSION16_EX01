# PHẦN 1: PHÂN TÍCH LỖI

# - Tuple product_info ban đầu có bao nhiêu phần tử?
#   Ban đầu, tuple product_info có 4 phần tử.
#
# - Phần tử "SP001" đang nằm ở index nào?
#   Phần tử "SP001" đang nằm ở index 0.
#
# - Vì sao dòng lệnh "product_code = product_info[1]" lấy sai mã sản phẩm?
#   Vì chỉ số (index) trong Python bắt đầu từ 0. Lệnh trên lấy phần tử ở index 1, 
#   tức là lấy ra tên sản phẩm "Áo polo nam" chứ không phải mã sản phẩm.
#
# - Phần tử "Áo polo nam" đang nằm ở index nào?
#   Phần tử "Áo polo nam" đang nằm ở index 1.
#
# - Vì sao dòng lệnh "product_name = product_info[2]" lấy sai tên sản phẩm?
#   Vì index 2 thuộc về kích cỡ "Size L". Do đó, lệnh này lấy sai sang kích cỡ 
#   thay vì tên sản phẩm.
#
# - Vì sao dòng lệnh "product_length = product_info.length()" gây lỗi?
#   Vì trong Python, kiểu dữ liệu tuple không có phương thức hoặc thuộc tính nào 
#   tên là `.length()`. Việc gọi một phương thức không tồn tại sẽ kích hoạt lỗi 
#   AttributeError hệ thống.
#
# - Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
#   Cần sử dụng hàm xây dựng sẵn (built-in function) là hàm `len()`. Cú pháp 
#   hợp lệ: len(product_info).
#
# - Vì sao dòng lệnh "product_info[3] = 279000" không hợp lệ?
#   Vì tuple mang đặc tính bất biến (immutable). Khi cấu trúc dữ liệu đã được 
#   khởi tạo, hệ thống sẽ khóa toàn bộ các ô nhớ và không cho phép thực hiện 
#   bất kỳ hành vi sửa đổi, thêm bớt hay ghi đè trực tiếp nào lên các phần tử.
#
# - Tuple có cho phép sửa trực tiếp phần tử không?
#   Hoàn toàn KHÔNG.
#
# - Muốn cập nhật giá bán từ 299000 thành 279000, cần xử lý như thế nào?
#   Cần bóc tách các phần tử cũ không thay đổi (index 0, 1, 2) kết hợp với giá trị 
#   mới (279000) để tái cấu trúc và tạo ra một đối tượng tuple mới hoàn toàn, 
#   sau đó gán ngược trở lại vào biến quản lý.


# PHẦN 2: TRIỂN KHAI CODE PYTHON

product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]
product_name = product_info[1]

product_length = len(product_info)

product_info = (product_info[0], product_info[1], product_info[2], 279000)

print("Mã sản phẩm:", product_code)
print("Tên sản phẩm:", product_name)
print("Số lượng thông tin sản phẩm:", product_length)
print("Thông tin sản phẩm sau cập nhật:", product_info)