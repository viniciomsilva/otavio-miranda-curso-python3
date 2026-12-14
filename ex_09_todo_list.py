# ex_09_todo_list


from utils import (
    clean_terminal,
    clean_usr_input,
    is_empty,
    read_json_file,
    write_json_file,
)

TODO_LIST_FILENAME = "todo_list.json"


@clean_usr_input
def _read_usr_input(prompt):
    return input(prompt)


def _pause():
    _read_usr_input("  Pressione qualquer tecla para continuar...")


def _print_todo_list(todo_list):
    print("  Lista de Tarefas \n")

    if not todo_list:
        print("  Não há tarefas na lista")
    else:
        for task in todo_list:
            print(f"  - {task}")

    print("\n ", "-" * 4, "\n")


def _print_menu_options():
    print(f"  {'Adicionar':15} [add]")
    print(f"  {'Remover':15} [rem]")
    print(f"  {'Desfazer':15} [undo]")
    print(f"  {'Refazer':15} [redo]")
    print(f"  {'Sair':15} [ext] \n")


def _add_new_task(new_task, target_list):
    if not is_empty(new_task):
        target_list.append(new_task)


def _remove_last_task(target_list, backup_list):
    if not is_empty(target_list):
        removed_task = target_list.pop()

        _add_new_task(removed_task, backup_list)


def _load_todo_list():
    try:
        fp_data = read_json_file(TODO_LIST_FILENAME)

        return fp_data

    except FileNotFoundError:
        return []


def _save_todo_list(todo_list):
    write_json_file(todo_list, TODO_LIST_FILENAME)


def main():
    try:
        todo_list = _load_todo_list()
        removed_tasks = []

        undo = lambda: None
        redo = lambda: None

        while True:
            clean_terminal()
            _print_todo_list(todo_list)
            _print_menu_options()

            cmd = _read_usr_input("> Digite um comando: ").lower()

            match cmd:
                case "add":
                    undo = lambda: _remove_last_task(todo_list, removed_tasks)
                    redo = lambda: _remove_last_task(removed_tasks, todo_list)

                    new_task = _read_usr_input("> Digite a nova tarefa: ")

                    _add_new_task(new_task, todo_list)

                case "rem":
                    undo = lambda: _remove_last_task(removed_tasks, todo_list)
                    redo = lambda: _remove_last_task(todo_list, removed_tasks)

                    _remove_last_task(todo_list, removed_tasks)

                case "undo":
                    undo()

                case "redo":
                    redo()

                case "ext":
                    _save_todo_list(todo_list)
                    break

                case _:
                    print("  Comando inválido. Tente novamente!")
                    _pause()

    except KeyboardInterrupt:
        print("  O programa foi interrompido...")


if __name__ == "__main__":
    main()
