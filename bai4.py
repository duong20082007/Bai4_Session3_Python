# Input: new_employee_count(int)
# Output: 
    # Nếu <= 0: In ra thông báo lỗi màu đỏ/cảnh báo và quay lại lệnh yêu cầu nhập
    # Nếu > 0: In thông báo "Ghi nhận thành công" và thoát vòng lặp

# Giải pháp 1: Vòng lặp vô hạn kết hợp Phanh khẩn cấp (while True + break)
# Giải pháp 2: Vòng lặp dựa trên biến điều kiện (while condition)

# Bảng
# Tiêu chí      Giải pháp 1         Giải pháp 2
# Độ ngắn       Rất cao             Thấp hơn
# Tính linh     Rất cao             Thấp
# hoạt

# Code
while True:
    new_employee_count = int(input("Vui lòng nhập số lượng nhân sự mới trong tháng này: "))
    
    if new_employee_count <= 0:
        print(f"[LỖI CÚ PHÁP] Không thể ghi nhận '{new_employee_count}' nhân sự.")
        print("Vui lòng nhập một số nguyên dương (lớn hơn 0)!")
    else:
        print(f"\n[XÁC NHẬN] Ghi nhận thành công {new_employee_count} nhân sự mới vào hệ thống!")
        break 
print("Chương trình tiếp tục các nghiệp vụ khác ở đây...")