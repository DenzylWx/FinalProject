import argparse
import os
import sys

# Argument setup
parser = argparse.ArgumentParser()
parser.add_argument("command")
parser.add_argument("--topic", default=None)
parser.add_argument("--desc", default=None)
parser.add_argument("--status", default=None)
parser.add_argument("--id", type=int, default=None)
parser.add_argument("--name", default="TODO.txt")
args = parser.parse_args()

# This looks for the todolist file and if the todolist is found it loops through each line, separating the lines by splitting the line at every | symbol, these seperate parts are then added as dictionarys to the todo list 
todo = []
if os.path.exists(args.name):
    with open(args.name, "r") as f:
        next(f)
        for line in f:
            line = line.strip()
            parts = line.split("|")
            todo.append({"id": int(parts[0]),"topic": parts[1],"description": parts[2],"status": parts[3]})

# add command, This command checks to make sure that the user inputs a description and topic, then adds these to the txt file with an id
if args.command == "add":
    if args.topic is None or args.desc is None:
        print("Error: --topic and --desc are required")
        sys.exit(1)
    new_id = len(todo) + 1
    todo.append({"id": new_id,"topic": args.topic,"description": args.desc,"status": "incomplete"})
    print("added item #" + str(new_id))

# Checks to see if list is empty and then prints out each item in the list
elif args.command == "list":
    if len(todo) == 0:
        print("no items in " + args.name)
    for t in todo:
        print(str(t["id"]) + " | " + t["topic"] + " | " + t["description"] + " | " + t["status"])

# Checks to make sure the id's provided, then updates the status of the item, only allowing incomplete, in progress, and complete
elif args.command == "status":
    if args.id is None:
        print("Error: --id needed")
        sys.exit(1)
    if args.status not in ["incomplete", "in progress", "complete"]:
        print("Error: status must be incomplete, 'in progress', or complete")
        sys.exit(1)
    found = False
    for t in todo:
        if t["id"] == args.id:
            t["status"] = args.status
            found = True
            print("status updated!")
    if not found:
        print("Error: item with that id doesnt exist " + str(args.id))
        sys.exit(1)

# This code runs when someone uses the update command, it looks for the item in the txt file with the id, and then takes the inputted id and allows the user to update the items properties like its topic, discription, and status
elif args.command == "update":
    if args.id is None:
        print("Error: use --id to update list")
        sys.exit(1)
    found = False
    for t in todo:
        if t["id"] == args.id:
            if args.topic is not None:
                t["topic"] = args.topic
            if args.desc is not None:
                t["description"] = args.desc
            if args.status is not None:
                t["status"] = args.status
            found = True
            print("updated item")
    if not found:
        print("Error: no item with id " + str(args.id))
        sys.exit(1)

# file save
with open(args.name, "w") as f:
    f.write("id|topic|description|status\n")
    for t in todo:
        f.write(str(t["id"]) + "|" + t["topic"] + "|" + t["description"] + "|" + t["status"] + "\n")