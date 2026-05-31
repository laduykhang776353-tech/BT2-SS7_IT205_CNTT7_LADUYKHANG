# transaction = "  nguyEN vAn a | PYTHON-01 | 1500000 | paid  "

# transaction.strip()

# parts = transaction.split('-')

# student_name = parts[0].title()
# course_code = parts[1]
# amount = parts[2]
# status = parts[3].upper()

# print (f'Học viên: {student_name}')
# print (f'Khóa học: {course_code}')
# print (f'Số tiền: {amount} VNĐ')
# print (f'Trạng thái: {status}')


# code chuẩn
transaction = "  nguyEN vAn a | PYTHON-01 | 1500000 | paid  "

# Xóa khoảng trắng đầu cuối
transaction = transaction.strip()

# Tách dữ liệu đúng delimiter
parts = transaction.split("|")

# Chuẩn hóa dữ liệu
student_name = parts[0].strip().title()
course_code = parts[1].strip().upper()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

# Hiển thị kết quả
print(f'Học viên: {student_name}')
print(f'Khóa học: {course_code}')
print(f'Số tiền: {amount:,} VNĐ')
print(f'Trạng thái: {status}')