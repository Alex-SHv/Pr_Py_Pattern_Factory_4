from abc import ABC, abstractmethod

class Button(ABC):
    @abstractmethod
    def render(self):
        pass

    @abstractmethod
    def on_click(self, func):
        pass

class WindowsButton(Button):
    def render(self):
        print("Кнопка в стиле Windows (кнопка с тенью).")

    def on_click(self, func):
        print(f"События Windows: {func.__name__}")

class HTMLButton(Button):
    def render(self):
        print("HTML-кнопка (<button>Submit</button>).")

    def on_click(self, func):
        print(f"События браузера (JS): {func.__name__}")


class Dialog(ABC):
    def render_dialog(self):
        ok_button = self.create_button()
        
        ok_button.on_click(self.close_dialog)
        ok_button.render()

    def close_dialog(self):
        return "Диалог закрыт"

    @abstractmethod
    def create_button(self) -> Button:
        pass

class WindowsDialog(Dialog):
    def create_button(self) -> Button:
        return WindowsButton()

class WebDialog(Dialog):
    def create_button(self) -> Button:
        return HTMLButton()


class Application:
    def __init__(self):
        self.dialog = None

    def initialize(self, os_type: str):
        if os_type == "Windows":
            self.dialog = WindowsDialog()
        elif os_type == "Web":
            self.dialog = WebDialog()
        else:
            raise Exception("Ошибка! Неизвестная операционная система.")

    def main(self):
        if self.dialog:
            self.dialog.render_dialog()

if __name__ == "__main__":
    app = Application()
    
    print("Запуск в Windows")
    app.initialize("Windows")
    app.main()

    print("\nЗапуск в Web")
    app.initialize("Web")
    app.main()