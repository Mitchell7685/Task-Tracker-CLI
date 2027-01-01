import argparse
import json
import os

tasks_file = 'tasks.json'

# Writes a task to the json file to be saved
def save_tasks(tasks):
    with open(tasks_file, 'w') as file:
        json.dump(tasks, file, indent=4)

# Loads the kson file containing the tasks
def load_tasks():
    if not os.path.exists(tasks_file):
        save_tasks([])
        return[]

    try:
        with open(tasks_file, 'r') as file:
            return json.load(file)
    except json.JSONDecodeError:
        raise SystemExit('Error')
    

print(load_tasks())

parser = argparse.ArgumentParser(description='Task Tracker CLI')
subparsers = parser.add_subparsers(dest='command', required=True)

# Add a task
add_parser = subparsers.add_parser('add', help='Add new task')
add_parser.add_argument('description')

# List tasks
list_parser = subparsers.add_parser('list', help='lists all your tasks')
list_parser.add_argument('status', 
                         nargs="?", 
                         choices=['todo', 'in-progress', 'done', 'not-done']
                         )

# Update a task's description
update_parser = subparsers.add_parser('update', help="Change a task's description")
update_parser.add_argument('id', type=int)
update_parser.add_argument('description')

# deletes a task
delete_parser = subparsers.add_parser('delete', help='Delete a task')
delete_parser.add_argument('id', type=int)

# marks a task
mark_parser = subparsers.add_parser('mark', help='Change the status of a task')
mark_parser.add_argument('id', type=int)
mark_parser.add_argument('status',  
                         choices=['todo', 'in-progress', 'done']
                         )

args = parser.parse_args()
