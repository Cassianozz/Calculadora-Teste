import tkinter as tk
from tkinter import messagebox
from calculadora import Calculadora

class CalculadoraApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Calculadora")
        self.root.geometry("300x420")
        self.calc = Calculadora()
        
        self.expressao = ""
        
        
        self.display_var = tk.StringVar()
        self.display = tk.Entry(root, textvariable=self.display_var, font=('Arial', 20), bd=10, insertwidth=2, width=14, borderwidth=4, justify='right')
        self.display.grid(row=0, column=0, columnspan=4, pady=10)

        self._criar_botoes()

    def _criar_botoes(self):
        botoes = [
            ('7', 1, 0, 1), ('8', 1, 1, 1), ('9', 1, 2, 1), ('/', 1, 3, 1),
            ('4', 2, 0, 1), ('5', 2, 1, 1), ('6', 2, 2, 1), ('*', 2, 3, 1),
            ('1', 3, 0, 1), ('2', 3, 1, 1), ('3', 3, 2, 1), ('-', 3, 3, 1),
            ('C', 4, 0, 1), ('0', 4, 1, 1), ('.', 4, 2, 1), ('+', 4, 3, 1),
            ('=', 5, 0, 4)
        ]

        for texto, linha, coluna, span in botoes:
            tk.Button(self.root, text=texto, padx=20, pady=20, font=('Arial', 14),
                      command=lambda t=texto: self._on_button_click(t)).grid(row=linha, column=coluna, columnspan=span, sticky="nsew")
                
        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)
        for i in range(1, 6):
            self.root.grid_rowconfigure(i, weight=1)

    def _on_button_click(self, char):
        if char == 'C':
            self.expressao = ""
            self.display_var.set("")
        elif char == '=':
            self._calcular()
        else:
            self.expressao += str(char)
            self.display_var.set(self.expressao)

    def _calcular(self):
        if not self.expressao:
            return

        try:
            resultado = self.calc.avaliar_expressao(self.expressao)
            
            resultado_final = int(resultado) if isinstance(resultado, float) and resultado.is_integer() else resultado
            self.display_var.set(resultado_final)
            self.expressao = str(resultado_final)
            
        except ValueError as e:
            messagebox.showerror("Erro de Cálculo", str(e))
            self.expressao = ""
            self.display_var.set("")
        except Exception:
            messagebox.showerror("Erro", "Erro desconhecido.")
            self.expressao = ""
            self.display_var.set("")

if __name__ == "__main__":
    root = tk.Tk()
    app = CalculadoraApp(root)
    root.mainloop()