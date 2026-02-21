#Task 1
candidates = {
    "Ali": {
        "skills": ["Python", "Java", "SQL", "Python", "SQL"],
        "experience": 5
        },
    "Veli": {"skills": ["C++", "Python", "JavaScript", "C++", "JavaScript"], "experience": 2},
    "Aysel": {"skills": ["Java", "Python", "SQL", "Java"], "experience": 4},
    "Elvin": {"skills": ["HTML", "CSS", "React", "HTML", "Python"], "experience": 1}
}
new_canitates = {}

for name, data in candidates.items():
    skills = data["skills"]                
    unique_skills = list(dict.fromkeys(skills))  
    new_canitates[name] = unique_skills   

print(new_canitates)

# Task 2
stop_words = {"eating", "sleeping", "dancing"}


cv = input("Please, enter your Resume: ")

newcv = set(persons.lower() for persons in cv.split())

filtered_cv = newcv - stop_words

filter_cv = " ".join(filtered_cv)

print(filter_cv)

#Task 3

vacancy_weights = {
    "Python": 5,
    "Java": 4,
    "C++": 3,
    "SQL": 3,
    "JavaScript": 2,
    "HTML": 2,
    "CSS": 1,
    "React": 4,
    "Node": 3
}


score = 0

canditates_dict = {}

for names, skilss in new_canitates.items():

    for bacariqlar, puan in vacancy_weights.items():
        if  bacariqlar in skilss:
            score += puan
                
    canditates_dict[names] = score
    score = 0

print(canditates_dict)        

# #Task 4
min_experience = 2
min_score = 11

shortlisted = []
rejected = []

for name in candidates:
    score = canditates_dict[name]
    exp = candidates[name]["experience"]
    
    if score >= min_score and exp >= min_experience:
        shortlisted.append(f"{name} | Xal: {score} | Təcrübə: {exp} il")
    else:
        if score < min_score:
            reason = f"Xal çatışmır (Xalı: {score})"
        else:
            reason = f"Təcrübə azdır (Təcrübə: {exp} il)"
        rejected.append(f"{name} | Səbəb: {reason}")


print("=== ANALİZ NƏTİCƏLƏRİ ===\n")

print("Qəbul edilənlər (Shortlisted):")
for i, person in enumerate(shortlisted, 1):
    print(f"{i}. {person}")

print("\nİmtina edilənlər (Rejected):")
for i, person in enumerate(rejected, 1):
    print(f"{i}. {person}")

