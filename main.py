from kivy.app import App
from kivy.core.window import Window
from kivy.uix.boxlayout import BoxLayout
from kivy.uix.button import Button
from kivy.uix.gridlayout import GridLayout
from kivy.uix.textinput import TextInput

# Dark background color (#121212)
Window.clearcolor = (0.07, 0.07, 0.07, 1)


class CalculatorApp(App):

  def build(self):
    self.operators = ["÷", "×", "-", "+"]
    main_layout = BoxLayout(
        orientation="vertical", padding=[15, 25, 15, 15], spacing=15
    )

    # Display Screen
    self.solution = TextInput(
        multiline=False,
        readonly=True,
        halign="right",
        font_size=55,
        background_color=(0.12, 0.12, 0.12, 1),
        foreground_color=(1, 1, 1, 1),
        size_hint=(1, 0.25),
        padding=[20, 30, 20, 20],
    )
    main_layout.add_widget(self.solution)

    # Buttons Grid
    buttons_layout = GridLayout(cols=4, spacing=10, size_hint=(1, 0.75))

    # Color helper (R, G, B, A)
    num_color = (0.17, 0.17, 0.17, 1)  # Dark Grey
    op_color = (1.0, 0.62, 0.04, 1)  # Orange
    func_color = (0.23, 0.23, 0.24, 1)  # Grey
    danger_color = (0.83, 0.18, 0.18, 1)  # Red
    equal_color = (0.20, 0.78, 0.35, 1)  # Green

    buttons = [
        ("C", danger_color),
        ("⌫", func_color),
        ("%", func_color),
        ("÷", op_color),
        ("7", num_color),
        ("8", num_color),
        ("9", num_color),
        ("×", op_color),
        ("4", num_color),
        ("5", num_color),
        ("6", num_color),
        ("-", op_color),
        ("1", num_color),
        ("2", num_color),
        ("3", num_color),
        ("+", op_color),
        ("00", num_color),
        ("0", num_color),
        (".", num_color),
        ("=", equal_color),
    ]

    for label, bg_color in buttons:
      button = Button(
          text=label,
          font_size=32,
          bold=True,
          background_normal="",
          background_color=bg_color,
          color=(1, 1, 1, 1),
      )
      button.bind(on_press=self.on_button_press)
      buttons_layout.add_widget(button)

    main_layout.add_widget(buttons_layout)
    return main_layout

  def on_button_press(self, instance):
    current = self.solution.text
    button_text = instance.text

    if current == "Error":
      current = ""

    if button_text == "C":
      self.solution.text = ""
    elif button_text == "⌫":
      self.solution.text = current[:-1]
    elif button_text == "=":
      self.calculate(current)
    elif button_text == "%":
      try:
        expression = current.replace("×", "*").replace("÷", "/")
        result = eval(expression) / 100
        self.solution.text = str(result)
      except Exception:
        self.solution.text = "Error"
    else:
      self.solution.text = current + button_text

  def calculate(self, expression):
    if not expression:
      return
    try:
      expr = expression.replace("×", "*").replace("÷", "/")
      result = eval(expr)
      if isinstance(result, float) and result.is_integer():
        result = int(result)
      self.solution.text = str(result)
    except Exception:
      self.solution.text = "Error"


if __name__ == "__main__":
  CalculatorApp().run()
