# task-tracker

CLI lightweight program to manage and track tasks on your terminal.

## usage

Run the `parse.py` file and provide the name of the operation that you want to perform on tasks, followed by the values that are needed.

### list of commands and their usages

**Creating new task:**
```bash
add {your task's description}
```

**Removing task:**
```bash
delete {your intended task's id}
```

**Changing description:**
```bash
update {task's id} {task's description}
```

**Changing state:**
```bash
mark {state} {task's id}
```

**Listing tasks (you can list all tasks or list tasks that have certain state):**
```bash
list {state}
```

## todo
error handling correctly in the case arguments type don't match.
