Unit_price = int(input("Nhập vào đơn giá sản phẩm: "))
total_unit = int(input("Nhập vào số lượng sản phẩm: "))
total_amount = Unit_price * total_unit
discount = 0
if total_amount >= 1_000_000 :
    discount = total_amount * 0.1
print (f"số tiền giảm giá là: {discount}")
final_pay = total_amount - discount
print(f"số tiền cuối là: {final_pay}")


