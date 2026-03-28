def get_students():
    students = []
    n = int(input("How many students? "))
    
    for i in range(n):
        name = input("Enter name: ")
        score = float(input("Enter score: "))
        students.append((name, score))
    
    return students


def analyze(students):
    total = 0
    
    for s in students:
        total += s[1]
    
    avg = total / len(students)
    print("Average:", avg)
    
    for name, score in students:
        if score >= 16:
            print(name, "Excellent")
        elif score >= 10:
            print(name, "Pass")
        else:
            print(name, "Fail")


students = get_students()
analyze(students)