import random

# 1. الكمبيوتر بينشئ رقم عشوائي (وده هيفضل رقم عادي)
random_password = random.randint(1000, 9999)

# 2. بناخد المدخلات كنص (String) عشان الصفر على الشمال ما يطرش
user_password = input("Enter a 4-digits PIN code: ")

# 3. أول شرط: نتأكد من الطول فوراً (بوابة الأمان)
if len(user_password) != 4:
    print("Please enter exactly 4-digits!")

# 4. ثاني شرط: لو الطول تمام، نقارن (حولت رقم الكمبيوتر لنص عشان يتطابقوا)
elif user_password == str(random_password):
    print("Success! You entered the correct password 🎉")

# 5. الشرط الأخير: لو الطول صح بس الرقم غلط
else:
    print("Failure! PIN code did not match ❌")
    print(f"The computer generated this PIN: {random_password}")