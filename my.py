students = []  # قائمة الطلاب

def add_student(name):
    students.append(name)
    print(f"{name} تم إضافته للقائمة.")

def delete_student(name):
    index = linear_search(students, name)
    if index != -1:
        students.pop(index)
        print(f"{name} تم حذفه من القائمة.")
    else:
        print(f"{name} مش موجودة في القائمة.")

def linear_search(lst, target):
    for index in range(len(lst)):
        if lst[index] == target:
            return index
    return -1

def search_student(name):
    index = linear_search(students, name)
    if index != -1:
        print(f"{name} موجود في القائمة في الموقع {index}")
    else:
        print(f"{name} مش موجودة في القائمة.")

def display_students():
    if students:
        print("قائمة الطلاب:")
        for i, student in enumerate(students):
            print(f"{i}. {student}")
    else:
        print("القائمة فاضية.")

# القائمة الرئيسية
while True:
    print("\n1- إضافة طالب")
    print("2- حذف طالب")
    print("3- البحث عن طالب")
    print("4- عرض كل الطلاب")
    print("5- الخروج")

    choice = input("اختر خيار: ")
    
    if choice == "1":
        name = input("ادخل اسم الطالب: ")
        add_student(name)
    elif choice == "2":
        name = input("ادخل اسم الطالب للحذف: ")
        delete_student(name)
    elif choice == "3":
        name = input("ادخل اسم الطالب للبحث: ")
        search_student(name)
    elif choice == "4":
        display_students()
    elif choice == "5":
        print("تم الخروج من البرنامج.")
        break
    else:
        print("خيار غير صحيح، حاول مرة تانية.")
