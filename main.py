from kivy.app import App
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.textinput import TextInput
from kivy.uix.button import Button
from kivy.uix.label import Label
from kivy.uix.scrollview import ScrollView

from seema_brain import generate_reply


class SeemaLayout(BoxLayout):
    def __init__(self, **kwargs):
        super().__init__(orientation="vertical", padding=12, spacing=10, **kwargs)

        self.chat_label = Label(
            text="SEEMA: Namaste! Bataiye main aapki kya madad kar sakti hoon?\n",
            size_hint_y=None,
            text_size=(800, None),
            halign="left",
            valign="top",
        )
        self.chat_label.bind(texture_size=self._update_height)
        self.chat_label.bind(width=lambda inst, w: setattr(inst, "text_size", (w, None)))

        scroll = ScrollView(size_hint=(1, 1))
        scroll.add_widget(self.chat_label)
        self.add_widget(scroll)

        input_row = BoxLayout(orientation="horizontal", size_hint_y=None, height=48, spacing=8)
        self.user_input = TextInput(hint_text="Yahan likhein...", multiline=False)
        self.user_input.bind(on_text_validate=self.send_message)

        send_btn = Button(text="Bhejein", size_hint_x=None, width=110)
        send_btn.bind(on_press=self.send_message)

        input_row.add_widget(self.user_input)
        input_row.add_widget(send_btn)
        self.add_widget(input_row)

    def _update_height(self, instance, value):
        instance.height = max(value[1] + 20, 200)

    def send_message(self, *args):
        msg = self.user_input.text.strip()
        if not msg:
            return
        try:
            reply = generate_reply(msg)
        except Exception as exc:
            reply = f"[Error: {exc}]"

        self.chat_label.text += f"Aap: {msg}\nSEEMA: {reply}\n\n"
        self.user_input.text = ""


class SeemaApp(App):
    def build(self):
        self.title = "SEEMA"
        return SeemaLayout()


if __name__ == "__main__":
    SeemaApp().run()
