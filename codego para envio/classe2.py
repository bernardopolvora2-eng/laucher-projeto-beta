import tkinter as tk
from tkinter import messagebox
import urllib.request
import os





def baixar_arquivo():
    file_id = "1mzwJ1nVvPMKYiEOVxm5thx1pe0Dr4xgN"
    url = f"https://drive.google.com/uc?export=download&id={file_id}"

    pasta_downloads = os.path.join(os.path.expanduser("~"), "Downloads")
    os.makedirs(pasta_downloads, exist_ok=True)

    destino = os.path.join(pasta_downloads, "projeto python 16 beta.exe")

    urllib.request.urlretrieve(url, destino)
    print("Baixado em:", destino)
    messagebox.showinfo("Concluído", f"Arquivo salvo em:\n{destino}")








janela = tk.Tk()
janela.configure(bg="black")
janela.title("Launcher")
janela.geometry("600x300")

base_dir = os.path.dirname(os.path.abspath(__file__))
caminho_icone = os.path.join(base_dir, "icone1.png")

icone1_png = tk.PhotoImage(file=caminho_icone)
janela.iconphoto(False, icone1_png)



tk.Label(text="baixar o projeto python 16 beta", bg="black", fg="white").place(x=0, y=25)



tk.Button(text="download", bg="red", command=baixar_arquivo).place(x=0, y=50)


tk.Label(text="iso e tudo por agora", bg="black", fg="white", font=("Arial", 10)).place(x=0, y=99)
tk.mainloop()



janela.mainloop()



