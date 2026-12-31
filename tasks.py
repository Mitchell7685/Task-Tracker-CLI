import argparse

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