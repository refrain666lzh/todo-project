import json

with open("tasks.json", "r", encoding="utf-8") as f:
    tasks = json.load(f)

tasks = tasks["tasks"]
while True:
    print("1. delete")
    print("2. list")
    print("3. exit")
    
    cmd = input(">> ")
    
    if cmd == "1":
        num = int(input("number: "))
        if num in range(len(tasks)):
            del tasks[num]
        else:
            print("check the number")
    elif cmd == "2":
        for i, t in enumerate(tasks):
            print(i, t)
    else:
        break

with open("tasks.json", "w", encoding="utf-8") as f:
    json.dump({"tasks": tasks}, f, indent=4, ensure_ascii=False)