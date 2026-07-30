import customtkinter as ctk
from PIL import Image
import os


class Pantalla_de_Eleccion(ctk.CTkFrame):
    """
    Frame reutilizable con la pantalla de elección (Piedra/Papel/Tijera).
    Está pensada para heredarse: las clases hijas pueden sobreescribir
    elegir_piedra / elegir_papel / elegir_tijeras para meter la lógica
    real del juego (vs. computadora, vs. jugador local, etc.).
    """

    def __init__(self, master):
        super().__init__(master, fg_color="transparent")

        self.cargar_imagenes()
        self.crear_interfaz()

    def cargar_imagenes(self):
        tamano_icono = (100, 100)

        # Este archivo vive en PROYECTOFINAL/screens/, y las imágenes
        # están en PROYECTOFINAL/assets/ — subimos un nivel (de screens/
        carpeta_screens = os.path.dirname(os.path.abspath(__file__))
        carpeta_proyecto = os.path.dirname(carpeta_screens)
        carpeta_assets = os.path.join(carpeta_proyecto, "assets")

        path_piedra = os.path.join(carpeta_assets, "PIEDRA.png")
        path_papel = os.path.join(carpeta_assets, "PAPEL.png")
        path_tijera = os.path.join(carpeta_assets, "TIJERA.png")

        self.img_piedra = ctk.CTkImage(Image.open(path_piedra), size=tamano_icono)
        self.img_papel = ctk.CTkImage(Image.open(path_papel), size=tamano_icono)
        self.img_tijeras = ctk.CTkImage(Image.open(path_tijera), size=tamano_icono)

    def crear_interfaz(self):
        self.pantalla = ctk.CTkLabel(
            self, text="Elige tu jugada", font=("Arial", 26, "bold"), text_color="black"
        )
        self.pantalla.pack(pady=(15, 8))

        self.frame_botones = ctk.CTkFrame(self, fg_color="transparent")
        self.frame_botones.pack(expand=True, fill="both")

        self.btn_piedra = self._crear_boton(self.frame_botones, self.img_piedra, "Piedra", self.elegir_piedra)
        self.btn_papel = self._crear_boton(self.frame_botones, self.img_papel, "Papel", self.elegir_papel)
        self.btn_tijeras = self._crear_boton(self.frame_botones, self.img_tijeras, "Tijera", self.elegir_tijeras)

    def _crear_boton(self, master, imagen, etiqueta, comando):
        """Crea un botón con su imagen y, debajo, una etiqueta de texto."""
        contenedor = ctk.CTkFrame(master, fg_color="transparent")
        contenedor.pack(side="left", expand=True, padx=10, pady=8)

        boton = ctk.CTkButton(
            contenedor, image=imagen, text="", command=comando,
            width=120, height=120, fg_color="transparent"
        )
        boton.pack()

        ctk.CTkLabel(
            contenedor, text=etiqueta, font=("Arial", 14, "bold"), text_color="black"
        ).pack(pady=(6, 0))

        return boton

    # --- Métodos de acción (sobreescribir en las clases hijas) ---

    def elegir_piedra(self):
        self.pantalla.configure(text="¡Elegiste Piedra!")

    def elegir_papel(self):
        self.pantalla.configure(text="¡Elegiste Papel!")

    def elegir_tijeras(self):
        self.pantalla.configure(text="¡Elegiste Tijeras!")


if __name__ == "__main__":
    root = ctk.CTk()
    root.geometry("400x300")
    pantalla = Pantalla_de_Eleccion(root)
    pantalla.pack(expand=True, fill="both")
    root.mainloop()