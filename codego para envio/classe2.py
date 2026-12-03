import tkinter as tk
from tkinter import messagebox
import urllib.request
import os, sys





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

if getattr(sys, "frozen", False):
    base = os.path.dirname(sys.executable)
else:
    base = os.path.dirname(os.path.abspath(__file__))

caminho_imagem = os.path.join(base, "icone1.png")

caminho_imagem = os.path.join(base, "icone1.png")
img = tk.PhotoImage(file=caminho_imagem)

janela.iconphoto(False, img)
    



tk.Label(text="baixar o projeto python 16 beta", bg="black", fg="white").place(x=0, y=25)



tk.Button(text="download", bg="red", command=baixar_arquivo).place(x=0, y=50)


tk.Label(text="iso e tudo por agora", bg="black", fg="white", font=("Arial", 10)).place(x=0, y=99)
tk.mainloop()



janela.mainloop()






