transaction = " nguEN vAn a | PYTHON-01 | 15000000 | paid "

transaction = transaction.strip()
parts = transaction.split("|")

student_name = parts[0].strip().title()
course_code = parts[1].strip()
amount = int(parts[2].strip())
status = parts[3].strip().upper()

formatted_amount = f"{amount:,}"

print(f"Học viên: {student_name}")
print(f"Khóa học: {course_code}")
print(f"Số tiền: {formatted_amount} VND")
print(f"Trạng thái: {status}")