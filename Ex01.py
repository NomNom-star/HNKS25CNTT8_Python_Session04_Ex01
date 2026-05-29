cost = int(input("Nhập tổng tiền hóa đơn ban đầu: "))
discount = 0
if cost >= 500000:
    discount = 0.1 * cost
final_cost = cost - discount
print("---HÓA ĐƠN THANH TOÁN RIKKEI STORE---")
print(f"Số tiền được giảm giá: {int(discount)} VND")
print(f"Tổng tiền sau khi áp dụng giảm giá: {int(final_cost)} VND")