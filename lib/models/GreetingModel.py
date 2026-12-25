class GreetingModel:
    def create_greeting(self, name):
        name = name.strip()
        return f"Salut, {name or 'lume'}!"
