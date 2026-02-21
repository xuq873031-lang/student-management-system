#manager.py
from models import Student
from storage import Storage

class StudentManager:
    def __init__(self):
        self.load_students()
    
    def load_students(self):
        data = Storage.load_data()
        self.students = [Student.from_dict(d) for d in data]

    def save_students(self):
        data = [s.to_dict() for s in self.students]
        Storage.save_data(data)

    def add_student(self,student_id,name,age,grade):
        if self.find_student(student_id):
            print('学号已存在！')
            return
        student = student(student_id,name,age,grade)
        self.students.append(student)
        self.save_students()
        print('添加成功')

    def find_student(self,student_id):
        for student in self.students:
            if student.student_id == student_id:
                return student
            return None
    def dalets_student(self,student_id):
        student = self.find_student(student_id)
        if student:
            self.students.remove(student)
            self.save_students()
            print('删除成功')
        else:
            print('未找到学生!')

    def list_students(self):
        if not self.students:
            print('暂无学生信息')
            return
    def list_students(self):
        if not self.students:
            print('暂无学生信息')
            return
        for student in self.students:
            print(student)
