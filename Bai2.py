transaction = "  nguyEN vAn a | PYTHON-01 | 15000000 | paid  "

# LỖI CŨ: 
# 1. Không gán lại biến sau khi .strip() -> Khoảng trắng vẫn còn.
# 2. Dùng sai dấu cắt .split("-") -> Gây lỗi IndexError (thiếu phần tử).
# 3. Chưa xóa khoảng trắng thừa từng phần và chưa ép kiểu dữ liệu cho amount.

# SỬA LẠI GỌN GÀNG:
# Tách chuỗi bằng dấu "|" chuẩn sau khi đã xóa khoảng trắng ở 2 đầu
parts = transaction.strip().split("|")

# Lấy từng phần, dùng .strip() để làm sạch khoảng trắng thừa xung quanh dấu "|"
student_name = parts[0].strip().title()  # Chuẩn hóa chữ hoa đầu từ
course_code = parts[1].strip()
amount = int(parts[2].strip())           # Ép kiểu số nguyên để định dạng được dấu phẩy
status = parts[3].strip().upper()        # Chuẩn hóa chữ hoa toàn bộ

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {amount:,} VND")        
print(f"Trạng thái: {status}")