import reflex as rx

def index():
    return rx.text("Hola")

app = rx.App()
app.add_page(index)
