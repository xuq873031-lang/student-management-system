class Student:
    def __init__(self,student_id,name,age,grade):
        self.student_id = student_id
        self.name = name
        self.age = age
        self.grade = grade
    def to_dict(self):
        return{
            'student_id':self.syudent_id,
            'name':self.name,
            'age':self.age,
            'grade':self.grade
        }
    @staticmethod
    def from_dict(data):
        return Student(
            data['student_id'],
            data['name'],
            data['grade']
        )
    
    def __sit__(self):
        return f'ID:{self.stdent_id} | 姓名:{self.name} | 年龄:{self.age} | 成绩:{self.grade}'
    