import tkinter as tk, os

LARGE_FONT_STYLE = ("Arial", 40, "bold")
SMALL_FONT_STYLE = ("Arial", 16)
DIGITS_FONT_STYLE = ("Arial", 24, "bold")
DEFAULT_FONT_STYLE = ("Arial", 20)

OFF_WHITE = "#F8FAFF"
WHITE = "#FFFFFF"
LIGHT_BLUE = "#CCEDFF"
LIGHT_GRAY = "#F5F5F5"
LABEL_COLOR = "#25265E"


class Calculator:
    def __init__(self):
        directory = os.getcwd().replace('\\', '/')
        self.window = tk.Tk()
        self.window.geometry("375x467")
        self.window.resizable(0, 0)
        self.window.title("::-Calculator-::")
        self.window.iconphoto(False, tk.PhotoImage(file=directory+'/calc3.png'))
        self.total_expression = ""
        self.current_expression = ""
        self.mem=0
        self.display_frame = self.create_display_frame()

        self.total_label, self.label, self.memol = self.create_display_labels()
        self.entrou=1
        self.digits = {
            7: (1, 1), 8: (1, 2), 9: (1, 3),
            4: (2, 1), 5: (2, 2), 6: (2, 3),
            1: (3, 1), 2: (3, 2), 3: (3, 3),
            0: (4, 2), '.': (4, 1)
        }
        self.operations = {"/": "\u00F7", "*": "\u00D7", "-": "-", "+": "+"}
        self.memory_buttons = {"MC": (1, 0), "MR": (2, 0), "M+": (3, 0), "M-": (4, 0)}
        self.buttons_frame = self.create_buttons_frame()

        self.buttons_frame.rowconfigure(0, weight=1)
        for x in range(1, 5):
            self.buttons_frame.rowconfigure(x, weight=1)
            self.buttons_frame.columnconfigure(x, weight=1)
        self.create_digit_buttons()
        self.create_operator_buttons()
        self.create_special_buttons()
        self.bind_keys()

    def bind_keys(self):
        self.window.bind("<Return>", lambda event: self.evaluate())
        self.window.bind("<KP_Enter>", lambda event: self.evaluate())
        self.window.bind("<Escape>", lambda event: self.clear())
        self.window.bind("<KP_Multiply>", lambda event, operator="*": self.append_operator(operator))
        self.window.bind("<KP_Add>", lambda event, operator="+": self.append_operator(operator))
        self.window.bind("<KP_Subtract>", lambda event, operator="-": self.append_operator(operator))
        self.window.bind("<KP_Decimal>", lambda event, operator=".": self.add_to_expression(operator))
        self.window.bind("<KP_Separator>", lambda event, operator=".": self.add_to_expression(operator))
        self.window.bind("<KP_Divide>", lambda event, operator="/": self.append_operator(operator))
        self.window.bind("<BackSpace>", lambda event: self.minus_expression())
        for key in self.digits:
            self.window.bind(str(key), lambda event, digit=key: self.add_to_expression(digit))
            if key != ".":
                self.window.bind('<KP_'+ str(key) + '>', lambda event,digit=key: self.add_to_expression(digit))
        for key in self.operations:
            self.window.bind(key, lambda event, operator=key: self.append_operator(operator))
            

    def create_special_buttons(self):
        self.create_clear_button()
        self.create_equals_button()
        self.create_square_button()
        self.create_sqrt_button()
        self.create_perc_button()
        self.create_memory_buttons()

    def _create_label(self, text, font):
        label = tk.Label(self.display_frame, text=text, anchor=tk.E, bg=LIGHT_GRAY,
                         fg=LABEL_COLOR, padx=24, font=font)
        label.pack(expand=True, fill='both')
        return label

    def _create_button(self, text, command, row, column, bg=OFF_WHITE,
                       font=DEFAULT_FONT_STYLE, columnspan=1):
        button = tk.Button(self.buttons_frame, text=text, bg=bg, fg=LABEL_COLOR,
                           font=font, borderwidth=0, command=command)
        button.grid(row=row, column=column, columnspan=columnspan, sticky=tk.NSEW)
        return button

    def create_display_labels(self):
        total_label = self._create_label(self.total_expression, SMALL_FONT_STYLE)
        label = self._create_label(self.current_expression, LARGE_FONT_STYLE)
        memol = self._create_label("", SMALL_FONT_STYLE)
        return total_label, label, memol

    def create_display_frame(self):
        frame = tk.Frame(self.window, height=221, bg=LIGHT_GRAY)
        frame.pack(expand=True, fill="both")
        return frame

    def add_to_expression(self, value):
        if self.entrou == 0:
            if value != '.' or '.' not in self.current_expression:
                self.current_expression += str(value)
        elif self.entrou == 1:
            self.current_expression = str(value)
            self.entrou = 0
        self.update_label()
	
    def minus_expression(self):
        self.current_expression = self.current_expression[:-1]
        self.update_label()
    
    def create_digit_buttons(self):
        for digit, grid_value in self.digits.items():
            self._create_button(str(digit), lambda x=digit: self.add_to_expression(x),
                                grid_value[0], grid_value[1], bg=WHITE, font=DIGITS_FONT_STYLE)

    def append_operator(self, operator):
        subs = self.total_expression[len(self.total_expression)-1:]
        for key in self.operations:
            if (subs==str(key) and self.current_expression==''):
                return
        self.current_expression += operator
        self.total_expression += self.current_expression
        self.current_expression = ""
        self.update_total_label()
        self.update_label()

    def create_operator_buttons(self):
        for i, (operator, symbol) in enumerate(self.operations.items()):
            self._create_button(symbol, lambda x=operator: self.append_operator(x), i, 4)

    def create_clear_button(self):
        self._create_button("C", self.clear, 0, 0)

    def _apply(self, expression):
        self.current_expression = str(eval(expression))
        self.update_label()

    def square(self):
        self._apply(f"{self.current_expression}**2")

    def create_square_button(self):
        self._create_button("x\u00b2", self.square, 0, 1)

    def sqrt(self):
        self._apply(f"{self.current_expression}**0.5")

    def create_sqrt_button(self):
        self._create_button("\u221ax", self.sqrt, 0, 2)

    def perc(self):
        if(self.total_expression==""):
            return
        self._apply(f"{self.total_expression[:-1]}*{self.current_expression}/100")

    def create_memory_buttons(self):
        for label, grid_value in self.memory_buttons.items():
            self._create_button(label, lambda opm=label: self.memoria(opm),
                                grid_value[0], grid_value[1])

    def create_perc_button(self):
        self._create_button("%", self.perc, 0, 3)
    
    def evaluate(self):
        if(self.current_expression==""):
            return
        self.total_expression += self.current_expression
        self.update_total_label()
        try:
            self.current_expression = str(eval(self.total_expression))
            self.total_expression = ""
        except Exception as e:
            self.current_expression = "Error"
        finally:
            self.entrou=1
            self.update_label()

    def create_equals_button(self):
        self._create_button("=", self.evaluate, 4, 3, bg=LIGHT_BLUE, columnspan=2)

    def create_buttons_frame(self):
        frame = tk.Frame(self.window)
        frame.pack(expand=True, fill="both")
        return frame

    def update_total_label(self):
        expression = self.total_expression
        for operator, symbol in self.operations.items():
            expression = expression.replace(operator, f' {symbol} ')
        self.total_label.config(text=expression)

    def update_label(self):
        self.label.config(text=self.current_expression[:11])

    def clear(self):
        self.current_expression = ""
        self.total_expression = ""
        self.update_label()
        self.update_total_label()
        self.entrou=1
        
    def memoria(self,opm):
        if (self.current_expression == "" and opm !="MR" and opm !="MC"):
            return
        if opm=="MC":
            self.mem=0
            self.memol.config(text="")
            self.clear
        elif opm=="MR":
            self.current_expression = ""         
            self.current_expression = str(self.mem)
            self.entrou=1
            self.update_label()
        elif opm=="MS":
            self.mem=float(self.current_expression)
            self._update_memory_label()
        elif opm=="M+":
            self.mem=self.mem + float(self.current_expression)
            self._update_memory_label()
        elif opm=="M-":
            self.mem=self.mem - float(self.current_expression)
            self._update_memory_label()
            self.current_expression = str(self.mem)
            self.entrou=1
            self.update_label()
    #-#------------------- Fim Memoria ---- -------------#-#

    def _update_memory_label(self):
        self.memol.config(text="M: " + str(self.mem))

    def run(self):
        self.window.mainloop()


if __name__ == "__main__":
    calc = Calculator()
    calc.run()
