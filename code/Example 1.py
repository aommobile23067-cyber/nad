print ("เริ่มโปรแกรม") #
print ("คำนวณรายรับรายจ่าย")
print ("จบ")

income = 1500 # income เก็บยอดเงินรายได้
expense = 700 # expense เก็บยอดเงินรายจ่าย
balance = income - expense #คำนวณหายอดคงเหลือ
print ("ยอดคงเหลือ : ",balance)

quantity = 3 # ตัวเลขจำนวณเต็ม int
price = 35.50 # ตัวเลขจำนวณจริง float
stoeore = "BPG" # อักขระ str
#Boolean เท็จและจริง
# เครื่องหมายในการคำนวณ + - * /

totalPrice = 100 + 20 / 2 * 4
total2 = (100 + 20 ) * 2
print (totalPrice)
print (total2)

income = float(input("รายรับ : ")) # input รับค่าจากผู้ใช้ท่าไม่กำหนด int หรือ float จะเป็น str
i = income / 7
price ("ยอดคงเหลือ :",i,"บาท")
price (f"ยอดคงเหลือ : {i:,.2f} บาท") #f-string ใฃ้แสดงผล และกำหนอดตำแหน่งทศนิยม
