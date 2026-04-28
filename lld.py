class Grade:
    def __init__(self,s_name,roll):
        self.s_name = s_name
        self.roll = roll
        self.subjects = {}
        self.marks = []
        self.grades = {}
    
    def input_marks(self):
        print("number of subjects:")
        n = int(input())
        for i in range(n):
            print("enter subject",i+1,"name:")
            s = input()
            print("Enter mark(between 1 and 100 and 0 if absent):")
            m = int(input())
            self.subjects[s] = m
        self.marks = list(self.subjects.values())
        #print(self.subjects,self.marks)
        return self.subjects

    def print_details(self):
        print("---------Student Details---------")
        print("Name:",self.s_name.title(), "Roll Number:",self.roll)
        print(*self.marks)
    
    def compute_grade(self):
        print("---------Mark details with grades---------")
        print("Subject Mark Grade")
        for sub,i in self.subjects.items():
            if i<40:
                print(sub,'    ',i,": F")
            if i<40 and i<49:
                print(sub,'    ',i,": C")
            elif i>=50 and i<60:
                print(sub,'    ',i,": B")
            elif i>=60 and i<70:
                print(sub,'    ',i,": B+")
            elif i>=70 and i<80:
                print(sub,i,'    ',": A")
            elif i>=80 and i<90:
                print(sub,i,'    ',": A+")
            else:
                print(sub,'    ',i,": O")

    def generate_report_card(self):
        print("-------------Report Card-------------")
        print("Name:",self.s_name)
        print("Roll number:",self.roll)
        self.compute_grade()
        if self.marks.count("O") > len(self.marks)//2:
            print("Very Good. Work Little Hard to get Centum in All subjects")
        elif self.marks.count("U") > len(self.marks)//2:
            print("Failed in Half of the subjects. Very poor performance. Need more improvement")
        else:
            print("Good Performance. Study hard to get more marks than this.")
    
    def edit_mark(self):
        print("enter subject:")
        sub = input()
        if sub not in self.subjects:
            print("No subject found")
        else:
            print("Enter correct mark:")
            cm = int(input())
            self.subjects[sub] = cm

# for sample testing
# a = "gova"
# b = 30
# d = {30:"gova",25:"Dinesh"}
# s = Grade(a,b)
# s.input_marks()
# s.print_details()
# s.compute_grade()
# s.generate_report_card()

print("--------------------------------Welcome to student Grade Management System--------------------------------")
db = {30:"gova",25:"dinesh"}
print("User Types:")
print("1.Student\n2.Teacher\n3.Admin")
print("Enter User Type:")
choice = int(input())
while choice!=4:
    if choice == 1:
        print("Enter name:")
        name = input()
        print("Enter roll no:")
        roll = int(input())
        db[roll] = name
        stu1 = Grade(db[roll],roll)
        print("Enter action:")
        print("1.View Your details\n2.View Report card\n3.exit")
        stu_cho = int(input())
        
        if stu_cho == 1:
            stu1.print_details()
            print()
        elif stu_cho == 2:
            stu1.generate_report_card()
            print()
        elif stu_cho ==3:
            break

    elif choice == 2:
        print("Welcome Teacher")
        print("Enter Student name:")
        name = input()
        print("Enter roll no:")
        roll = int(input())
        while roll not in db.keys() or name not in db.values():
            print("Student not found")
            print("Enter again Student name:")
            name = input()
            print("Enter again roll no:")
            roll = int(input())
        print("1.Input Mark\n2.Edit mark\n3.Display all Students details\n4.exit")
        print("Enter action:")
        tec_cho = int(input())
        if tec_cho == 1:
            subjects = Grade(name,roll).input_marks()
            print(subjects)
            print()
        elif tec_cho == 2:
            Grade(name,roll).edit_mark()
            print()
        elif tec_cho == 3:
            for roll,name in db.items():
                print(f"Name:{name}, Roll number:{roll}")
            print()
        elif tec_cho == 4:
            break

    elif choice == 3:
        print("Welcome Admin")
        print("1.View all students\n2.Display all mark sheets\n3.Exit")
        print("Enter action:")
        ac = int(input())
        if ac == 1:
            for roll,name in db.items():
                print(f"Name: {name}, Roll Number: {roll}")
            print()
            print()
        elif ac == 2:
            for roll,name in db.items():
                Grade(db[roll],roll).print_details()
            print()
            print()
        elif ac==3:
            print("Thankyou")
            break

    elif choice == 4:
        break
    else:
        print("Enter correct choice")
        break
