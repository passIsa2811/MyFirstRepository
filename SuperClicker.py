import flet as ft

def main(page: ft.Page):

    message = ft.Text("Amount of clicks is 0")
    comments = ft.Text("LET'S CLICK")

    def button_clicked(e: ft.Event[ft.Button]):
        button.data += 1
        message.value = f"Amount of clicks is {button.data}"
        if button.data >= 100:
            comments.value = "Maximum of 100 clicks reached"
        elif button.data > 90:
            comments.value = "STOPPPPPP CLICKING !!!!"
        elif button.data > 80:
            comments.value = "Ok you can stop..."
        elif button.data > 60:
            comments.value = "Alr..."
        elif button.data > 50:
            comments.value = "UR DOING GREAT!!!!"
        elif button.data > 20:
            comments.value = "You are really good at clicking, keep it up!"
        else:
            comments.value = "Keep clicking!"
        
        page.update()

    def button_restart(e: ft.Event[ft.Button]):
        button.data = 0
        message.value = "Amount of clicks is 0"
        comments.value = "LET'S CLICK"
        page.update()

    button = ft.Button("CLICK ME!", on_click=button_clicked)
    button.data = 0
    restart = ft.Button("RESTART", on_click=button_restart)

    page.add(
        message,
        comments,
        button,
        restart
    )

if __name__ == "__main__":
    ft.app(target=main)