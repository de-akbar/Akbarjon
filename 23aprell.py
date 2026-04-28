def  add_students(full_name,age,grade):
    full_name = input("ism: ")
    age = int(input("yosh: "))
    grade = input("bahosi: ")
    with open("students.txt","a") as file:
        file.write("f{full_name},{age},{grade}\n")

        add_students("")
        