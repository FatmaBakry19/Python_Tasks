student ={"name":"Fatma Zakaria Bakry","age":19,"major":"CS"}

print(student.get("name"))

student.update({"age":20,"grade":"A"})

for key,value in student.items():
    print(f"{key}:{value}")

