from task_manager import TaskManager

def menu():
    print("\n=== GERENCIADOR DE TAREFAS ===")
    print("1 - Adicionar tarefa")
    print("2 - Listar tarefas")
    print("3 - Remover tarefa")
    print("4 - Sair")

manager = TaskManager()

while True:
    menu()
    option = input("Escolha: ")

    if option == "1":
        task = input("Digite a tarefa: ")
        manager.add_task(task)

    elif option == "2":
        manager.list_tasks()

    elif option == "3":
        manager.list_tasks()
        index = int(input("Número da tarefa: "))
        manager.remove_task(index)

    elif option == "4":
        print("Saindo...")
        break

    else:
        print("Opção inválida")