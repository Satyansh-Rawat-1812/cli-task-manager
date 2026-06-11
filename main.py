

tasks = [] # initial tasks


# displaying your tasks
def display(all_tasks):
    print("\n Your tasks are as follows : ")

    if len(all_tasks) <= 0:
        print("no tasks are available ")
    else:
        for index , i in enumerate(all_tasks): # we are using enumerate to automatically generate index because our all_tasks has single value
            print(f"{index+1} : {i}")

# editing a task
def edit(all_tasks):
    task_no = int(input("enter the no. of the task you want to remove : "))

    new_task = input("edit task : ")
    all_tasks[(task_no) - 1] = new_task
    print(f"task {task_no} edited ")

    display(all_tasks)
    operations(all_tasks)


# removing a task
def remove(all_tasks):
    task_no = int(input("enter the no. of the task you want to remove : "))
    all_tasks.remove(all_tasks[task_no - 1])
    print(f"\ntask removed no. {task_no}")
    display(all_tasks)
    operations(all_tasks)


# operations available
def operations(all_tasks):
    operation = input("\n write 'Add' to add a new task \n " \
    "write 'Edit' to edit a task \n " \
    "write 'Delete' to remove a task \n " \
    "Write 'End' to finish the task \n " \
    "write 'Quit' to end the application \n \n")

    if operation == "Add":
        addTask(all_tasks)
    elif operation == "Edit":
        edit(all_tasks)
    elif operation == "Delete":
        remove(all_tasks)
    elif operation == "End":
        pass
    elif operation == "Quit":
        return
    else:
        print(f"following operation is not available {operation}")
        operations(all_tasks) # to go again at the beginning


# adding a task
def addTask(all_tasks):
    new_task = input("add a new task : ")
    all_tasks.append(new_task)

    display(all_tasks)

    operations(all_tasks)


addTask(tasks) # started application