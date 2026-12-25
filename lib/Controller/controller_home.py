import reflex as rx


class HomeController(rx.State):

    message: str = "Salut! Aplicația Reflex funcționează."

    def change_message(self):
        self.message = "Mesaj modificat din Controller!"