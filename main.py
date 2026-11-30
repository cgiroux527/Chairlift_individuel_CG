from MainApp import MainApp
import customtkinter as ctk

#Loop du MainApp et choix de l'apparence du ctk
if __name__ == "__main__" :
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("midnight.json") #créé par a13xe : https://github.com/a13xe/CTkThemesPack/blob/main/themes/midnight.json
    application = MainApp()
    application.mainloop()
