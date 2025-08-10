student={"name":"Prince","age":18,"course":"Python"}
#Accessing and modify dict
print(student['name'])
print(student["course"])

#update
student["age"]=19
#add new key
student["city"]="Vadodara"
print(student)

#pop
student.pop("course")
print(student)

#delete
del student["city"]
print(student)

#clear
student.clear()
print(student)

#dict methods
student1={"name":"Rudra","age":19,"course":"Python"}
#get
print(student1.get("age"),0)
#key
print(student1.keys())
#values
print(student1.values())
#update
student1.update({"age":21,"course":"Python full stack"})
print(student1)
#items
print(student1.items())

#nested dict
student2={
    "101":{"name":"Mahim","grade":"A"},
    "102":{"name":"Rudraraj","grade":"A"}
}
print(student2["101"]['name'])
print(student2["102"]['name'])
