# #FindBooks
books = [
    {"name": "1984", "author": "George Orwell", "pages": 328},
    {"name": "The Alchemist", "author": "Paulo Coelho", "pages": 208},
    {"name": "Clean Code", "author": "Robert C. Martin", "pages": 464},
    {"name": "Harry Potter and the Sorcerer's Stone", "author": "J.K. Rowling", "pages": 309},
    {"name": "Rich Dad Poor Dad", "author": "Robert Kiyosaki", "pages": 195},
    {"name": "The Pragmatic Programmer", "author": "Andrew Hunt", "pages": 352}
]



def findeBooks(book_list):

    result = {}

    for book in book_list:
        if book["pages"] > 300:
            result[book["name"]] = book["author"]
        
    return result

a = findeBooks(books)

for key, value in a.items():
    print(f"{key} by {value}")




#Students grade filtering  (dict)
students = [
    {"Ali": {"score": 85, "active": True}},
    {"Nigar": {"score": 67, "active": True}},
    {"Tural": {"score": 92, "active": False}},
    {"Aysel": {"score": 74, "active": True}},
    {"Murad": {"score": 58, "active": False}},
    {"Leyla": {"score": 88, "active": True}},
    {"Kamal": {"score": 71, "active": False}},
    {"Sabina": {"score": 95, "active": True}}
]

def filtered_students(studentsList):

    result = {}

    for student in studentsList:
        for name, info in student.items():
            if info["score"] > 70 and info["active"]:
                result[name] = info

    return result




new_students = filtered_students(students)

for key, value in new_students.items():
    print(f"{key} - Score: {value['score']}, Active: {value['active']}")


#Products Filtering (list)

products = [
    {
        "name": "Laptop",
        "price": 2500,
        "stock": 15, 
        "in_stock": True
    }
    ,
    {
        "name": 
        "Mouse", 
        "price": 40, 
        "stock": 8, 
        "in_stock": True
    },
    {"name": "Keyboard", "price": 120, "stock": 0, "in_stock": False},
    {"name": "Monitor", "price": 600, "stock": 20, "in_stock": True},
    {"name": "Headset", "price": 180, "stock": 5, "in_stock": True},
    {"name": "USB Cable", "price": 15, "stock": 50, "in_stock": True},
    {"name": "Webcam", "price": 220, "stock": 12, "in_stock": True},
    {"name": "Printer", "price": 900, "stock": 3, "in_stock": False}
]


def filterasya(productList):

    result = []

    for product in productList:
        if product["stock"] > 13:
            result.append(product)

    return result

a = filterasya(products)

for i in a:
    print(f"Name: {i["name"]}, Price: {i["price"]}, Stock: {i["stock"]}")


#CV Projects (dict)

cvs = [
    {
        "name": "Ali",
        "experience_years": 4,
        "projects": [
            {"name": "E-commerce Website", "field": "Web"},
            {"name": "Sentiment Analysis Tool", "field": "NLP"},
            {"name": "Chatbot System", "field": "NLP"}
        ]
    },
    {
        "name": "Nigar",
        "experience_years": 2,
        "projects": [
            {"name": "Portfolio Website", "field": "Web"},
            {"name": "Image Classification Model", "field": "Computer Vision"}
        ]
    },
    {
        "name": "Tural",
        "experience_years": 5,
        "projects": [
            {"name": "Speech Recognition App", "field": "NLP"},
            {"name": "Object Detection System", "field": "Computer Vision"}
        ]
    },
    {
        "name": "Aysel",
        "experience_years": 3,
        "projects": [
            {"name": "Banking App Backend", "field": "Backend"},
            {"name": "Text Summarization Model", "field": "NLP"}
        ]
    }
]


job_requirements = ["NLP", "Computer Vision"]



def cvFilterasiyasi(CV):

    result = []

    for cv in CV:
        for project in cv["projects"]:
            if project["field"] == "NLP":
                result.append(cv)
    return result


a = cvFilterasiyasi(cvs)

for i in a:
    print(f"Name: {i["name"]}")


#Job Requirements Match (list)
def filtered_cv(cvs, job_cv):
    matched_conditional = []

    for cv in cvs:
        for project in cv["projects"]:
            if project["field"] in job_requirements:
                matched_conditional.append(cv["name"])
                break

    return matched_conditional

reslut = filtered_cv(cvs, job_requirements)

print(reslut)

#Experience Years Filter (dict)

ai_engineers = {
    "Ali": 4,
    "Nigar": 2,
    "Tural": 5,
    "Aysel": 3,
    "Orxan": 6,
    "Leman": 1,
    "Kamal": 7,
    "Roya": 3
}

def experience(ai):
    names = []

    for person, year in ai.items():
        if year > 3:
            names.append(person)

    return names

result = experience(ai_engineers)

print(result)

        
