class Student:
    def __init__(self, first_name, last_name, age, id, course):
        self.__first_name = first_name
        self.__last_name = last_name
        self.__age = age 
        self.__student_id = id 
        self.__course = 1
    def get_full_name(self):
        return f"{self.__first_name} {self.__last_name}"
    
    def get_age(self):
        return self.__age
    
    def get_course_id(self):
        return self.__student_id
    
    def get_course(self):
        return self.__course

    def set_age(self,age):
        if 18 < age < 30:
            self.__age = age
        else: 
            print("Yosh 18 va 30 oralig'ida bo'lishi kerak")

    def set_full_name(self, fisrt_name, last_name):
        self.__first_name = fisrt_name
        self.__last_name = last_name

    def increase_course(self):
        if self.__course < 4:
            self.__course += 1
        else:
            print("Maksimal kurs 4")

    def update_student_id(self,new_id):
        self.__student_id = new_id

talaba = Student("Ra'no", "Sobirjonova", 17,49, "Foundation")
print(talaba.get_full_name())
talaba.set_age(75)
talaba.set_age(12)
print(talaba.get_age())
talaba.increase_course()
print(talaba.get_course())
talaba.update_student_id(48)
print(talaba.get_course_id())