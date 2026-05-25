

full_name = input('Nhập họ tên:')
age = int(input('Nhập tuổi:'))

if not full_name:
    print('tên không được để trống, vui lòng nhập tên')
    exit()

if 6 <= age <= 79:
    print('Tên', full_name)
    print('Tuổi', age)
    print('Khám thường: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh')
elif 6 > age:
    print('Tên', full_name)
    print('Tuổi', age)
    print('Ưu tiên: Bệnh nhi - chuyển thẳng phòng khám nhi.')
elif 80 < age:
    if 0 < age < 120:
        print('Tên', full_name)
        print('Tuổi', age)
        print('Ưu tiên: Người cao tuổi - hỗ trợ xe lăn, chuyển phòng khám lão khoa.')
    else:
        print('Lỗi: Tuổi không hợp lệ hoặc ngoài phạm vi cho phép (0 - 120)')
else:
    print('Số tuổi không hợp lệ')
