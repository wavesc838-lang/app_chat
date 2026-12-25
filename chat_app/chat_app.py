import reflex as rx
from lib.View.home_view import home_view

app = rx.App()
app.add_page(home_view, route="/")
