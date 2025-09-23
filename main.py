import flet as ft
import assets.theme.palette as palette
import server.function as DB


def main(page: ft.Page):

    # Page setup
    page.title = "QueztNote"
    page.horizontal_alignment = "center"
    page.scroll = "adaptive"
    page.bgcolor = palette.BG
    page.appbar = ft.AppBar(
        title=ft.Text(value="QueztNote", font_family="title"),
        leading=ft.Container(ft.Image(src="img/QueztNote-transparent.png")),
        bgcolor=palette.PRIMARY,
        center_title=True,
    )
    page.fonts = {
        "title": "/font/MontserratAlternates-ExtraBold.ttf",
        "content": "/font/Montserrat-Medium.ttf",
    }
    page.theme = ft.Theme(font_family="content")

    # Components
    in_progress_tasks = ft.Column()
    completed_tasks = ft.Column()
    task_input = ft.TextField(
        label="Add a task...",
        expand=True,
        color=palette.BLACK,
        bgcolor=palette.BG,
        focused_border_color=palette.PRIMARY,
        focused_color=palette.PRIMARY,
        hover_color=palette.HIGHLIGHT,
    )

    # Create tasks
    def createTask(e):
        if task_input.value.strip() == "":
            return
        taskID = DB.createTask(content=task_input.value)
        if taskID:
            task = addTask(task_input.value, taskID, False)
            in_progress_tasks.controls.append(task)
            task_input.value = ""
            page.update()

    # Add tasks
    def addTask(title, taskID, state):

        taskContent = ft.Text(value=title, expand=True, color=palette.BLACK)

        def editTask(e):
            editField = ft.TextField(
                value=taskContent.value, expand=True, color=palette.BLACK
            )

            def saveEditTask(event):
                if editField.value.strip() != "":
                    taskContent.value = editField.value
                    taskContent.update()
                    DB.altarTask(taskID, editField.value)
                    dlg.open = False
                    page.update()

            def close_dialog():
                dlg.open = False
                page.update()

            dlg = ft.AlertDialog(
                modal=True,
                bgcolor=palette.WHITE,
                title=ft.Text(
                    "Alter task",
                    font_family="title",
                    color=palette.PRIMARY,
                    text_align="center",
                ),
                content=editField,
                actions=[
                    ft.OutlinedButton(
                        text="Cancel",
                        icon=ft.Icons.CLOSE_ROUNDED,
                        style=ft.ButtonStyle(
                            color={
                                "hovered": palette.PRIMARY,
                                "": palette.BLACK,
                            }
                        ),
                        on_click=lambda ev: close_dialog(),
                    ),
                    ft.FilledButton(
                        text="Save",
                        icon=ft.Icons.SAVE,
                        color=palette.WHITE,
                        on_click=saveEditTask,
                        bgcolor=palette.PRIMARY,
                    ),
                ],
                actions_alignment="center",
            )

            page.open(dlg)
            page.update()

        def deleteTask(e):
            if task in completed_tasks.controls:

                def deleteTaskBtn(event):
                    dlg.open = False
                    completed_tasks.controls.remove(task)
                    DB.removeTask(taskID)
                    page.update()

                def close_dialog():
                    dlg.open = False
                    page.update()

                dlg = ft.AlertDialog(
                    modal=True,
                    bgcolor=palette.WHITE,
                    title=ft.Text(
                        "Delete task",
                        font_family="title",
                        color=ft.Colors.RED_700,
                        text_align="center",
                    ),
                    content=ft.Text(
                        value="Are you want to delete this task permanently ?",
                        color=palette.BLACK,
                        text_align="center",
                    ),
                    actions=[
                        ft.OutlinedButton(
                            text="Cancel",
                            icon=ft.Icons.CLOSE_ROUNDED,
                            style=ft.ButtonStyle(
                                color={
                                    "hovered": palette.PRIMARY,
                                    "": palette.BLACK,
                                }
                            ),
                            on_click=lambda ev: close_dialog(),
                        ),
                        ft.FilledButton(
                            text="Delete",
                            icon=ft.Icons.DELETE_ROUNDED,
                            color=palette.WHITE,
                            on_click=deleteTaskBtn,
                            bgcolor=ft.Colors.RED_700,
                        ),
                    ],
                    actions_alignment="center",
                )

            page.open(dlg)
            page.update()

        def doneTask(e):
            if task in in_progress_tasks.controls:
                task.controls.remove(editTaskBtn)
                task.controls.remove(doneTaskBtn)
                task.controls.append(undoTaskBtn)
                task.controls.append(removeTaskBtn)
                in_progress_tasks.controls.remove(task)
                completed_tasks.controls.append(task)
                DB.doneTask(taskID)

            page.update()

        def undoTask(e):
            if task in completed_tasks.controls:
                task.controls.remove(undoTaskBtn)
                task.controls.remove(removeTaskBtn)
                task.controls.append(editTaskBtn)
                task.controls.append(doneTaskBtn)
                completed_tasks.controls.remove(task)
                in_progress_tasks.controls.append(task)
                DB.undoTask(taskID)
            page.update()

        # Create a task
        editTaskBtn = ft.IconButton(
            icon=ft.Icons.EDIT,
            on_click=editTask,
            tooltip="Edit task",
            icon_color=palette.PRIMARY,
        )
        removeTaskBtn = ft.IconButton(
            icon=ft.Icons.DELETE,
            on_click=deleteTask,
            tooltip="Remove Task",
            icon_color=ft.Colors.RED_700,
        )
        doneTaskBtn = ft.IconButton(
            icon=ft.Icons.CHECK_CIRCLE,
            on_click=doneTask,
            tooltip="Done",
            icon_color=ft.Colors.GREEN_700,
        )
        undoTaskBtn = ft.IconButton(
            icon=ft.Icons.UNDO_ROUNDED,
            on_click=undoTask,
            tooltip="Undo task",
            icon_color=palette.PRIMARY,
        )

        # Task actions
        task = ft.Row(
            controls=[],
            alignment="spaceBetween",
        )

        if state == False:
            task.controls.clear()
            task.controls.append(taskContent)
            task.controls.append(editTaskBtn)
            task.controls.append(doneTaskBtn)
        else:
            task.controls.clear()
            task.controls.append(taskContent)
            task.controls.append(undoTaskBtn)
            task.controls.append(removeTaskBtn)
        return task

    # Change page function
    def changePage(e):
        page.controls.clear()
        destination = e.control.selected_index
        if destination == 0:
            page.add(
                ft.Row(
                    [
                        task_input,
                        ft.ElevatedButton(
                            text="Add task",
                            icon=ft.Icons.ADD_OUTLINED,
                            on_click=createTask,
                            color=palette.WHITE,
                            bgcolor=palette.PRIMARY,
                            height=40,
                        ),
                    ],
                    alignment="center",
                ),
                in_progress_tasks,
            )
            if len(in_progress_tasks.controls) == 0:
                page.add(
                    ft.Text(
                        value="You haven't created any tasks yet!",
                        font_family="title",
                        text_align="center",
                        color=palette.BLACK,
                    )
                )
                page.update()
            if len(in_progress_tasks.controls) == 0:
                page.add(
                    ft.Text(
                        value="You haven't created any tasks yet!",
                        font_family="title",
                        text_align="center",
                        color=palette.BLACK,
                    )
                )
        elif destination == 1:
            page.add(completed_tasks)
            if len(completed_tasks.controls) == 0:
                page.add(
                    ft.Text(
                        value="You haven't completed any tasks yet!",
                        font_family="title",
                        text_align="center",
                        color=palette.BLACK,
                    )
                )
        page.update()

    # Navigation bar
    page.navigation_bar = ft.NavigationBar(
        destinations=[
            ft.NavigationBarDestination(
                label="In progress", icon=ft.Icons.APPS_ROUNDED
            ),
            ft.NavigationBarDestination(
                label="Completed", icon=ft.Icons.DONE_ALL_ROUNDED
            ),
        ],
        bgcolor=palette.SECONDARY,
        on_change=changePage,
        indicator_color=palette.PRIMARY,
        animation_duration=700,
    )
    page.navigation_bar.selected_index = 0

    # Load tasks
    for t in DB.queryTask():
        taskUI = addTask(t["content"], t["id"], t["state"])
        if t["state"] == True:
            completed_tasks.controls.append(taskUI)
        else:
            in_progress_tasks.controls.append(taskUI)

    # Default page -> page index = 0
    page.add(
        ft.Row(
            [
                task_input,
                ft.ElevatedButton(
                    text="Add task",
                    on_click=createTask,
                    bgcolor=palette.PRIMARY,
                    color=palette.WHITE,
                    height=40,
                    icon=ft.Icons.ADD_ROUNDED,
                ),
            ],
            alignment="center",
        ),
        in_progress_tasks,
    )


ft.app(target=main, assets_dir="assets")
