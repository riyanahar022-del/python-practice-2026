student = {"name": "Riya", "age": 20}

print(student["name"])


#-------------------------------

print(student.get("age")) #by both ways we can access the value of a key in dictionary

#--------------------------------

#print(student["city"])      # KeyError
print(student.get("city"))  # None

#--------------------------------

#adding a new key_value pair

student = {
    "name": "Riya",
    "age": 20
}

student["branch"] = "AIML"

print(student)

#-------------------------------

#updating existing value

student["age"] = 21

print(student)

#--------------------------------

marks = {
    "Python": 85,
    "DBMS": 78
}

marks["OS"] = 90
marks["Python"] = 95

print(marks)


#------------------------------


#removing element from dic

#pop
student = {"name": "Riya", "age": 20, "branch": "AIML"}

student.pop("age")
print(student)
del student["name"] #delete any specefic key
student.clear()
print(student)#clear removes everything

#-----------------------------
data = {
    "a": 10,
    "b": 20,
    "c": 30,
    "d": 40
}

data.pop("b")
data["e"] = 50
data.popitem()#remove last inserted key_value pair

print(data)

#------------------------------
#dict methods 
student = {
    "name": "Riya",
    "age": 20,
    "branch": "AIML"
}

print(student.keys())
print(student.values())
print(student.items())


prices = {"pen": 10, "book": 50, "bag": 500}

print(list(prices.keys()))
print(list(prices.values()))
print(list(prices.items()))#gave tuple

#----------------------------

#looping

student = {"name": "Riya", "age": 20, "branch": "AIML"}

for key in student:
    print(key) #through keys


for value in student.values():
    print(value) #through values


for key, value in student.items():
    print(key, ":", value)#through key_value pair


marks = {"Python": 85, "DBMS": 78, "OS": 90}

for subject, score in marks.items():
    if score >= 80:
        print(subject)


#-----------------------------
#Important: in checks keys, not values.

student = {"name": "Riya", "age": 20}

print("name" in student)
print("city" in student)

#update methood
student = {"name": "Riya", "age": 20}

student.update({"age": 21, "branch": "AIML"})

print(student)
