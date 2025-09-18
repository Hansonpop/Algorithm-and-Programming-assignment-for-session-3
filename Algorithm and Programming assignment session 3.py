Students = [
    ('Gilbert', 18, 90),
    ('Kenzie', 17, 95),
    ('Raphael', 19, 100)
]

Classroom={'students': Students}
Classroom['students'].append(('Louis', 20, 100))
print(Classroom)
for student in Classroom['students']:
    if student[0] == 'Gilbert':
        Classroom['students'].remove(student)
print(Classroom)

def class_summary(students):
    Highest_score = students[0]
    for s in students:
        if s[2] > Highest_score[2]:
            Highest_score = s
    return Highest_score
Highest_Score = class_summary(Classroom['students'])
print('Top student is:', Highest_Score[0])
print('Highest score is:', Highest_Score[2])
print(Classroom)