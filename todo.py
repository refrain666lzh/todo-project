tasks = []

while True:
    print("1. add")
    print("2. list")
    print("3. exit")
    
    cmd = input(">> ")
    
    if cmd == "1":
        task = input("task: ")
        tasks.append(task)
    elif cmd == "2":
        for i, t in enumerate(tasks):
            print(i, t)
    else:
        break