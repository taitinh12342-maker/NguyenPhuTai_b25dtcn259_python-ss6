flag = 0
while flag < 3:
    enter_password= int(input("Nhập mật khẩu"))
    if enter_password == 123456:
        print("Đăng nhập thành công!")
        break
    else:
        flag = flag + 1
        print("Mật khẩu sai, vui lòng nhập lại!")
if flag == 3:
    print("Tài khoản đã bị khóa!")