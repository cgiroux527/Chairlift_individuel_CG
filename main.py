import os,sys
"""Pour pouvoir avoir les images et le thème avec .exe, il faut rediriger lorsqu'on l'ouvre :"""

#Si c'est l'exécutable :
if hasattr(sys, "_MEIPASS") :
    #Déplacer le dossier courant de l'exécutable dans celui-ci (_MEIPASS celui de l'exécutable vers ici avec chdir) -> on ajoute donnee avec add-data en buildant
    os.chdir(sys._MEIPASS)



from MainApp import MainApp
import customtkinter as ctk

#Loop du MainApp et choix de l'apparence du ctk
if __name__ == "__main__" :
    ctk.set_appearance_mode("light")
    ctk.set_default_color_theme("donnee/midnight.json") #créé par a13xe : https://github.com/a13xe/CTkThemesPack/blob/main/themes/midnight.json
    application = MainApp()
    application.mainloop()
