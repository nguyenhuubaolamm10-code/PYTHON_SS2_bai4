tuoi_bn = int(input("Nhập tuổi : "))
huyet_ap = int(input("Nhập huyết áp tâm thu : "))
duong_huyet = int(input("Nhập đường huyết : "))

if tuoi_bn >= 75:
    print("Tuổi :", tuoi_bn, "- Không đạt")
else:
    print("Tuổi :", tuoi_bn, "- Đạt")

if huyet_ap < 90 or huyet_ap > 140:
    print("Huyết áp tâm thu :", huyet_ap, "- Không đạt")
else:
    print("Huyết áp tâm thu :", huyet_ap, "- Đạt")

if duong_huyet >= 150:
    print("Đường huyết :", duong_huyet, "- Không đạt")
else:
    print("Đường huyết :", duong_huyet, "- Đạt")

if not (tuoi_bn >= 75 or huyet_ap < 90 or huyet_ap > 140 or duong_huyet >= 150):
    print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")
else:
    print("TỪ CHỐI PHẪU THUẬT")