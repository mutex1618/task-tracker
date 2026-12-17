# task-tracker

CLI lightweight program to manage and track tasks on your terminal. also sample solution for the [task-tracker](https://roadmap.sh/projects/task-tracker) challenge from [roadmap.sh](https://roadmap.sh)

## usage

Run the `parse.py` file and provide the name of the operation that you want to perform on tasks, followed by the values that are needed.

### list of commands and their usages

**Creating new task:**
```bash
add {your task description}
```

**Removing task:**
```bash
delete {your intended task id}
```

**Changing description:**
```bash
update {task id} {task description}
```

**Changing state:**
```bash
mark {state} {task id}
```

**Listing tasks (you can list all tasks or list tasks that have certain state):**
```bash
list {state}
```

## todo
error handling correctly in the case arguments type don't match.


