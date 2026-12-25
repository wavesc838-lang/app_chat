import reflex as rx

from lib.Controller.controller_home import HomeController


def home_view():
    return rx.vstack(
        rx.heading("Prima mea aplicație Reflex"),

        rx.text(HomeController.message),

        rx.button(
            "Schimbă mesajul",
            on_click=HomeController.change_message
        ),

        padding="40px",
        align="center",
        spacing="4"
    )