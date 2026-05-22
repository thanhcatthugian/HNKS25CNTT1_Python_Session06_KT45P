# Cau 1
price = float(input("Nhập vào đơn giá của sản phẩm: "))
quantity = int(input("Nhập vào số lượng sản phẩm: "))
total = price*quantity

if total >= 1000000:
    total = total*0.9

print(f"Tổng tiền khách phải thanh toán: {total}")

# Cau 2
count_wrong = 0
password = 123456
while count_wrong < 3:
    print(f"Bạn còn {3-count_wrong} luọt nhập")
    check_password = int(input("Nhập vào mật khẩu của người dùng: "))
    if check_password == password:
        print("Đăng nhập thành công!")
        count_wrong = 4
    else:
        if count_wrong >=2:
            print("Đã hết lượt nhập")
        else:
            print("Mật khẩu sai, vui lòng nhập lại!")
        count_wrong+=1


# Cau 3
while True:
    total_amount = int(input("Nhập tổng số lượng sản phẩm "))
    if total_amount < 0:
        print("Số lượng không hợp lệ, vui lòng nhập lại")
    else:
        break;
count = 1
saving = ""
total_product = 0
while True:
    amount_of_product = 0
    containers = int(input(f"Nhập vào số lượng hàng trong thùng {count}: "))
    if containers <0:
        print("Số lượng không hợp lệ, bỏ qua thùng này!")
    elif containers ==0 or total_amount ==0:
        print("Đã kiểm đếm xong!")
        break
    elif containers > total_amount:
        print("Số lượng không đủ, vui lòng nhập lại!") 
    elif containers > 0 and containers<=total_amount:
        amount_of_product+=containers
        total_product+=containers
        total_amount-=containers
        saving+=f"Thùng hàng {count}, đang chứa {amount_of_product} đơn vị hàng hóa\n"
        count+=1
print("=== Danh sách các thùng hàng ===")
print(saving)
print(f"Tổng số thùng hàng đã đếm: {count}")
print(f"Tổng lượng sản phẩm thu được: {total_product}")

