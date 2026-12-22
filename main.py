tasks = []

menu_text = """
--- لیست کارهای روزانه ---
1- افزودن کار جدید
2- نمایش کارها
3- حذف کار انجام‌شده
4- خروج
انتخاب تو: """

while True:
    choice = input(menu_text)

    if choice == "4" or choice == "":
        print("موفق باشی، خداحافظ!")
        break

    # افزودن کار جدید
    if choice == "1":
        task = input("کار جدید را بنویس: ")
        tasks.append(task)
        print("کار اضافه شد!")

    # نمایش کارها
    elif choice == "2":
        if len(tasks) == 0:
            print("هیچ کاری توی لیست نیست.")
        else:
            print("\nکارهای تو:")
            for i in range(len(tasks)):
                print(i + 1, "-", tasks[i])

    # حذف کار انجام‌شده
    elif choice == "3":
        if len(tasks) == 0:
            print("لیست خالی است.")
        else:
            for i in range(len(tasks)):
                print(i + 1, "-", tasks[i])

            num = int(input("شماره کاری که انجام دادی رو بزن: "))
            if 1 <= num <= len(tasks):
                removed = tasks.pop(num - 1)
                print("حذف شد:", removed)
            else:
                print("شماره نامعتبره!")

    else:
        print("لطفاً عددی بین 1 تا 4 وارد کن.")
