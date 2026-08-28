age_list = [24,25,26,27,28]
name_list = ["Ananya","Bala","Charan","Divya","Eshwar"]
name_list.append("Yazhini")
age_list.insert(2, 30)
name_list.remove("Yazhini")
age_list.pop()
age_list.extend([29,30,26])
age_list.sort(reverse=True)
max_age = max(age_list)
min_age = min(age_list)
total_sum = sum(age_list)
total_sum = sum(age_list)
print(name_list[0])
print(name_list[-1])
print(name_list[2:5])
print(name_list[::-1])



student_marks = {
    "Amit": 85,
        "Rahul": 92,
        "Sneha": 78,
        "Priya": 95,
        "Vikram": 64
  }

print("Mark of Rahul:", student_marks["Rahul"])
student_marks["Janani"] = 80
student_marks["Sneha"] = 82
print("Keys:", list(student_marks.keys()))
print("Values:", list(student_marks.values()))
print("Key-Value Pairs:")
for student, mark in student_marks.items():
    print(f"{student}: {mark}")


    my_set = {'a' , 'e' , 'i' , 'o' , 'u' , 'a' , 'a' , 'i'}
    print(my_set)

my_set[4] = 's'

set1 = {1, 3, 5, 7, 9}    
set2 = {2, 3, 5, 8, 10}

union_result = set1.union(set2)
print("Union", union_result)

intersection_result =set1.intersection(set2)
print("Intersection:", intersection_result)



score_input = input("Enter your score (0 to 10): ")


score = float(score_input)


if score < 0 or score > 10:
    print("Invalid input! Please enter a score between 0 and 10.")
else:
    
    if score > 7:
       
        print("Above Average: Excellent work! You have mastered this concept.")
    elif score >= 4:
        
        print("Average: Good effort! Keep practicing, there's room for improvement.")
    else:
        
        print("Below Average: Need to improve your performance. Consistent practice will lead to better results.")