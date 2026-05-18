# Input: Hệ thống yêu cầu nhân viên nhập 3 thông tin: Họ tên, Mã bệnh án, Khoa/Phòng khám
# vì tất cả dl đều là văn bản nên dùng kiểu str
# 
# Output:  Bệnh nhân: Nguyễn Văn A - Mã BA: BN1024 - Chuyển tới: Khoa Nội

#Đề xuất giải pháp: Dùng hàm (input(), print())
# 1.Nhập thông tin bệnh nhân
# 2. Lưu dl nhập vào biến
#3. Dùng print() để hiển thị thông tin đúng định dạng


# Bắt đầu chương trình

# Hiển thị tiêu đề hệ thống

# Nhập họ tên bệnh nhân
# Nhập mã bệnh án
# Nhập khoa/phòng khám

# Hiển thị phiếu khám:
# "Bệnh nhân: [Tên] - Mã BA: [Mã bệnh án] - Chuyển tới: [Khoa]"

# Kết thúc chương trình

print('=== Tiếp nhận bệnh nhân ===')

patient_name = input('Nhập họ tên bệnh nhân: ')
medical_id = input('Nhập mã bệnh án: ')
department = input('Nhập khoa/phòng khám: ')

print('\n ====== Phiếu khám bệnh điện tử======')
print(f'Bệnh nhân: {patient_name} - Mã BA: {medical_id} - Chuyển tới: {department}')