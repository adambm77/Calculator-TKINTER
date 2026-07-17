import tkinter as tk


class Calculatrice:

    def __init__(self, root):

        self.root = root
        self.root.title("Calculatrice")
        self.root.geometry("350x500")
        self.root.resizable(False, False)
        self.root.configure(bg="#0F172A")

        self.expression = ""
        self.saisie = tk.StringVar(value="0")

        self.creer_ecran()
        self.creer_boutons()

        self.root.bind("<Key>", self.touche_pressee)

    def creer_ecran(self):

        ecran = tk.Entry(
            self.root,
            textvariable=self.saisie,
            font=("Arial",28,"bold"),
            justify="right",
            bd=0,
            bg="#1E293B",
            fg="white",
            insertbackground="white",
            state="readonly",
            readonlybackground="#1E293B"
        )

        ecran.grid(
            row=0,
            column=0,
            columnspan=4,
            sticky="nsew",
            padx=10,
            pady=15,
            ipady=20
        )

    def creer_boutons(self):

        boutons = [

            ("C",1,0,"#E53935"),
            ("←",1,1,"#E53935"),
            ("(",1,2,"#3949AB"),
            (")",1,3,"#3949AB"),

            ("%",2,0,"#5E35B1"),
            ("/",2,1,"#FB8C00"),
            ("*",2,2,"#FB8C00"),
            ("-",2,3,"#FB8C00"),

            ("7",3,0,"#37474F"),
            ("8",3,1,"#37474F"),
            ("9",3,2,"#37474F"),
            ("+",3,3,"#FB8C00"),

            ("4",4,0,"#37474F"),
            ("5",4,1,"#37474F"),
            ("6",4,2,"#37474F"),
            ("=",4,3,"#43A047"),

            ("1",5,0,"#37474F"),
            ("2",5,1,"#37474F"),
            ("3",5,2,"#37474F"),

            ("0",6,0,"#37474F"),
            (".",6,3,"#37474F"),
        ]

        for texte, ligne, colonne, couleur in boutons:

            bouton = tk.Button(
                self.root,
                text=texte,
                font=("Arial",17,"bold"),
                bg=couleur,
                fg="white",
                bd=0,
                activebackground="#64748B",
                activeforeground="white",
                cursor="hand2",
                command=lambda t=texte: self.gerer_clic(t)
            )

            if texte == "=":
                bouton.grid(
                    row=ligne,
                    column=colonne,
                    rowspan=2,
                    sticky="nsew",
                    padx=5,
                    pady=5,
                    ipady=12
                )

            elif texte == "0":
                bouton.grid(
                    row=ligne,
                    column=colonne,
                    columnspan=3,
                    sticky="nsew",
                    padx=5,
                    pady=5,
                    ipady=12
                )

            else:
                bouton.grid(
                    row=ligne,
                    column=colonne,
                    sticky="nsew",
                    padx=5,
                    pady=5,
                    ipady=12
                )

        for i in range(4):
            self.root.grid_columnconfigure(i, weight=1)

        for i in range(7):
            self.root.grid_rowconfigure(i, weight=1)

    def gerer_clic(self, valeur):

        if valeur == "C":
            self.expression = ""

        elif valeur == "←":
            self.expression = self.expression[:-1]

        elif valeur == "=":
            self.calculer()
            return

        elif valeur == "%":
            self.expression += "/100"

        else:
            self.expression += valeur

        self.saisie.set(self.expression if self.expression else "0")

    def calculer(self):

        try:
            resultat = eval(self.expression, {"__builtins__":None}, {})
            self.expression = str(resultat)
            self.saisie.set(self.expression)

        except:
            self.expression = ""
            self.saisie.set("Erreur")

    def touche_pressee(self, event):

        caractere = event.char
        touche = event.keysym

        if caractere in "0123456789.+-*/()":
            self.expression += caractere
            self.saisie.set(self.expression)

        elif touche == "Return":
            self.calculer()

        elif touche == "BackSpace":
            self.expression = self.expression[:-1]
            self.saisie.set(self.expression if self.expression else "0")

        elif touche == "Escape":
            self.expression = ""
            self.saisie.set("0")


if __name__ == "__main__":

    root = tk.Tk()

    Calculatrice(root)

    root.mainloop()