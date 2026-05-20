# input: có 3 dữ liệu cần thêm vào là mã nhân sự, tên nhân sự, phòng ban công tác cả 3 đều là kiểu str
# output: 
    # nếu nhập đúng sẽ hiện ra phiếu hồ sơ điện tử
    # nhập sai sẽ in ra cảnh báo

# giải pháp: 
# dùng vòng for để lặp 3 lần cho 3 nhân sự
# trong for dùng if/else để kiểm tra điều kiện
    # nếu vi phạm điều kiện in ra cảnh báo
    # nếu không thì in ra phiếu hồ sơ điện tử
    
# mã giả
# bắt đầu
# in tiêu đề hệ thống
# lặp 3 lần:
    # nhập thông tin nhân sự
    # nếu mã nhân viên rỗng hoặc họ tên rỗng
        # in thông báo lỗi
    # nếu không
        # in ra phiếu hồ sơ điện tử
# in thông báo hoàn tất hệ thống
# kết thúc

# triển khai code
print("--- HE THONG THEM MOI NHAN SU ---")
for employee in range(1, 4):
    print(f"--- Them thong tin nhan su thu {employee} ---")
    employee_id = input("Nhap ma nhan vien: ").strip()
    employee_name = input("Nhap ho va ten nhan vien: ").strip()
    employee_departments = input("Nhap phong ban cong tac: ").strip()
    
    if not employee_id or not employee_name or not employee_departments:
        print("[CANH BAO] Du lieu ten hoac ma khong hop le! Huy bo tao ho so cho nhan vien nay.")
    else:
        print("--- PHIEU HO SO DIEN TU ---")
        print(f"Ma nhan vien : {employee_id}")
        print(f"Ho va ten: {employee_name}")
        print(f"Phong ban: {employee_departments}")
        print("---------------------")
print("--- Hoan tat them thong tin cho 3 nhan su ---")