print("HỆ THỐNG KHAI BÁO NHÂN SỰ MỚI")
num_of_new_employees = int(input("Số lượng nhân viên mới trong tháng này: "));

while num_of_new_employees <= 0:
    print("[Lỗi] Số lượng không hợp lệ!")
    num_of_new_employees = int(input("Số lượng nhân viên mới trong tháng này: "));

print(f"[THÀNH CÔNG ] Đã ghi nhập yêu cầu cấp phát tài sản cho {num_of_new_employees} nhân sự mới!");

# input nhận num_of_new_employees ép kiểu int

# Dùng while check nếu âm hoặc = 0 thì cho nhận lại đến khi có số dương

# output
# Khi nhập sai: Xuất thông báo lỗi dạng chuỗi: "[Lỗi] Số lượng không hợp lệ!" và lặp lại dòng lệnh yêu cầu nhập.
# Khi nhập đúng: Xuất thông báo xác nhận thành công dạng chuỗi, có chèn giá trị số lượng nhân sự đã nhập: "[THÀNH CÔNG ] Đã ghi nhập yêu cầu cấp phát tài sản cho [Số lượng] nhân sự mới!".

# Cách 1:
# Dùng while có điều kiện thì sẽ có 2 biến như nhau

# Cách 2:
# Dùng while true để nhập số lượn bên trong
# Dùng thêm if để check điều kiện và báo lỗi