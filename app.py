print('*'*50)
print('Student Grade Management System'.center(50))
print('*'*50)

students=[]
names=[]
rolls=[]
marks=[]
n=int(input('Enter number of students:'))
for i in range(n):
    print(f'Enter Student {i+1} details:')
    name=input('enter student name:')
    roll=input('enter student roll number:')
    m1=float(input('enter subject 1 marks:'))
    m2=float(input('enter subject 2 marks:'))
    m3=float(input('enter subject 3 marks:'))
    m4=float(input('enter subject 4 marks:'))
    m5=float(input('enter subject 5 marks:'))

    mark=[m1,m2,m3,m4,m5]
    names.append(name)
    rolls.append(roll)
    marks.append(mark)

    total=sum(mark)
    percentage=(total/500)*100

    grade=''
    if percentage>90:
        grade += 'A+'
    elif percentage>80:
        grade += 'A'
    elif percentage>70:
        grade += 'B'
    elif percentage>60:
        grade += 'C'
    elif percentage>50:
        grade += 'D'
    elif percentage>40:
        grade += 'E'
    else:
        grade += 'F'

    status='pass' if percentage>40 else 'fail'

    student_details={
        'names':names,
        'rolls':rolls,
        'marks':marks,
        'total_marks':total,
        'percentage':percentage,
        'grade':grade,
        'status':status
    }
    students.append(student_details)
print(students)

print('*'*50)
print('Grade Report')
print('*'*50)

for s in students:
    print('Name :',s['names'])
    print('Roll Number :',s['rolls'])
    print('Marks :',s['marks'])
    print('Total :',s['total_marks'], '|' ,'percentage :',s['percentage'])
    print('Grade :',s['grade'], '|' ,'Status :',s['status'])
    print('-'*50)

total_pass=0
total_fail=0
total_percentage=[]
for s in students:
    if s['status']=='Pass':
        total_pass+=1
    elif s['status']=='Fail':
        total_fail +=1
    total_percentage.append(s['percentage'])
class_percentage=sum(total_percentage)/len(total_percentage)
highest_percentage=max(total_percentage)
lowest_percentage=min(total_percentage)


