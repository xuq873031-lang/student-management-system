#main.py
from manager import StudentManager
def main():
    manager = StudentManager()
    
    while True:
        print('\n==== 学生管理系统 ====')
        print('1.添加学生')
        print('2.删除学生')
        print('3.修改学生')
        print('5.查询学生')
        print('6.显示所有学生')
        print('0.退出')

        choice = input('请选择操作:')
        if choice == '1':
            name = input('学生:')
            age = input('年龄:')
            grade = input('成绩:')
            manager.add_student(student_id,name,age,grade)
        elif choice == '2':
            student_id = input('学生:')
            manager.delete_student(student_id)
        elif choice == '3':
            student_id = input('学号:')
            name = input('新姓名:')
            age = input('新年龄:')
            grade = input('新成绩:')
            manager.update_student(student_id,name,age,grade)
        elif choice == '4':
            student_if = input('学号:')
            student = manager.find_student(student_id)
            print(student if student else '未找到学生')
        elif choice =='5':
            manager.list_students()
        elif choice == '0':
            print('退出系统')
            break
        else:
            print('无效输入')

if __name__ == '__main__':
    main()
