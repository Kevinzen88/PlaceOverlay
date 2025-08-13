import tkinter as tk
from tkinter import filedialog, messagebox
from PIL import Image, ImageTk

class VentanaImagen:
    def __init__(self):
        self.ventana = tk.Toplevel()
        self.ventana.title("Imagen Flotante")
        self.ventana.configure(bg="#1e1e1e")
        self.ventana.overrideredirect(True)  # Sin bordes
        self.ventana.attributes("-topmost", True)

        self.tk_img = None
        self.modo_fantasma = False
        self.offset_x = 0
        self.offset_y = 0

        # Label para la imagen
        self.label = tk.Label(self.ventana, bg="#1e1e1e")
        self.label.pack()

        # Arrastre de la imagen
        self.label.bind("<Button-1>", self.iniciar_mover)
        self.label.bind("<B1-Motion>", self.mover_ventana)

        # Forzar siempre encima
        self.ventana.after(100, self.forzar_topmost)

    def forzar_topmost(self):
        self.ventana.attributes("-topmost", True)
        self.ventana.after(100, self.forzar_topmost)

    def cargar_imagen(self, ruta):
        if not ruta:
            return
        try:
            img = Image.open(ruta).convert("RGBA")
        except Exception as e:
            messagebox.showerror("Error", f"No se pudo cargar la imagen:\n{e}")
            return
        img.thumbnail((400, 400))
        self.tk_img = ImageTk.PhotoImage(img)
        self.label.config(image=self.tk_img)
        self.ventana.geometry(f"{img.width + 20}x{img.height + 20}")

    def toggle_fantasma(self):
        if not self.tk_img:
            messagebox.showwarning("Aviso", "Primero debes cargar una imagen.")
            return
        self.modo_fantasma = not self.modo_fantasma
        self.ventana.attributes("-alpha", 0.3 if self.modo_fantasma else 1.0)

    def iniciar_mover(self, event):
        self.offset_x = event.x
        self.offset_y = event.y

    def mover_ventana(self, event):
        x = event.x_root - self.offset_x
        y = event.y_root - self.offset_y
        self.ventana.geometry(f"+{x}+{y}")


class VentanaControl:
    def __init__(self):
        self.root = tk.Tk()
        self.root.title("Control")
        self.root.configure(bg="#2d2d2d")
        self.root.geometry("400x100")
        self.center_window()

        # Crear la ventana de la imagen
        self.ventana_img = VentanaImagen()

        # Botones
        btn_cargar = tk.Button(self.root, text="📂 Cargar Imagen", command=self.cargar_imagen,
                               bg="#444", fg="white", relief="flat", padx=10, pady=5)
        btn_cargar.pack(side="left", padx=10, pady=20)

        btn_fantasma = tk.Button(self.root, text="👻 Activar Fantasma", command=self.toggle_fantasma,
                                 bg="#444", fg="white", relief="flat", padx=10, pady=5)
        btn_fantasma.pack(side="left", padx=10, pady=20)

        btn_salir = tk.Button(self.root, text="❌ Salir", command=self.root.destroy,
                              bg="#a33", fg="white", relief="flat", padx=10, pady=5)
        btn_salir.pack(side="right", padx=10, pady=20)

        self.root.mainloop()

    def center_window(self):
        self.root.update_idletasks()
        w = self.root.winfo_width()
        h = self.root.winfo_height()
        ws = self.root.winfo_screenwidth()
        hs = self.root.winfo_screenheight()
        x = (ws // 2) - (w // 2)
        y = (hs // 2) - (h // 2)
        self.root.geometry(f"+{x}+{y}")

    def cargar_imagen(self):
        ruta = filedialog.askopenfilename(filetypes=[("Archivos de imagen", "*.png;*.jpg;*.jpeg;*.gif")])
        self.ventana_img.cargar_imagen(ruta)

    def toggle_fantasma(self):
        self.ventana_img.toggle_fantasma()


if __name__ == "__main__":
    VentanaControl()
