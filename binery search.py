
print("به یه عدد صحیح توی ذهنت فکر کن...")
ok = input("هروقت انتخاب کردی یه کلید روی صفحه کلیدت رو فشار بده ... ")
minmum = int(input("حالا ازت یه بازه میخوام ، مهم نیست چقدر بزرگ یا کوچیک . عدد شروع بازه رو بنویس ... "))
maximum = int(input(" حالا عدد پایان بازه رو بنویس ... "))

steps = 0

while minmum <= maximum:
    steps += 1
    mid = (minmum + maximum) // 2

    answer = input(f"آیا عددت بزرگتر از {mid} هست؟ (yes/no): ").lower()

    if answer == "yes":
        minmum = mid + 1
    elif answer == "no":
        maximum = mid - 1
    else:
        print("فقط yes یا no بنویس، فلسفه‌بافی نکن")
        steps -= 1
        continue


print(f"پیداش کردم ، عدد تو {minmum} است ")
print(f"{steps} بار هم فکر کردم تا پیداش کنم ... ")


