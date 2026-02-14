import json
import os

def run():
    file = "tasks.json"
    
    if os.path.exists(file):
        with open(file, "r") as f:
            tasks = json.load(f)
    else:
        tasks = []

    while True:
        cmd = input("\nCommande (add/list/done/exit): ")

        if cmd.startswith("add "):
            tasks.append({"title": cmd[4:], "done": False})
            print("Tâche ajoutée.")

        elif cmd == "list":
            if not tasks:
                print("Aucune tâche.")
            for i, task in enumerate(tasks):
                status = "[x]" if task["done"] else "[ ]"
                print(f"{i}: {status} {task['title']}")

        elif cmd.startswith("done "):
            try:
                i = int(cmd[5:])
                tasks[i]["done"] = True
                print("Tâche terminée.")
            except:
                print("Index invalide.")

        elif cmd == "exit":
            with open(file, "w") as f:
                json.dump(tasks, f)
            print("Tâches sauvegardées.")
            break

        else:
            print("Commande inconnue.")
