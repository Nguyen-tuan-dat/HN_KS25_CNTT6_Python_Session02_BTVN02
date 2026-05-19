# bời vì trong code dùng toán tử or nên khi hệ thống kiểm tra 1 chỉ kiểm tra đúng 
# 1 trong 2 kiều kiện chứ không kiểm tra đúng cả 2 điều kiện cùng lúc nên phải thay or = and


print(" BLOOD DONOR SCREENING SYSTEM -")
donor_age = int(input("Enter donor's age: "))
donor_weight = float(input("Enter donor's weight (kg): "))
# Hệ thống kiểm tra diều kiện hiến máu
if donor_age >= 18 and donor_weight >= 50:
    print("Result: ELIGIBLE. Please proceed to the blood donation room.")
else:
    print("Result: NOT ELIGIBLE. Thank you for your interest.")