import customtkinter as ctk
from screens.Eleccion_Imagenes import Pantalla_de_Eleccion


class PantallaJuego(Pantalla_de_Eleccion):
    """
    Clase hija de Pantalla_de_Eleccion. Sobreescribe elegir_piedra /
    elegir_papel / elegir_tijeras para avisarle al controlador
    (JuegoApp) qué jugada se hizo, y agrega dos "cajas" donde se
    muestran las jugadas de cada lado una vez resuelta la ronda.
    """

    def __init__(self, master, controlador):
        self.controlador = controlador
        super().__init__(master)
        self.crear_zona_elecciones()

    def crear_zona_elecciones(self):
        nombre_izq, nombre_der = self.controlador.obtener_nombres_jugadores()

        self.frame_elecciones = ctk.CTkFrame(self, fg_color="transparent")
        # Se inserta ARRIBA de los botones piedra/papel/tijera
        self.frame_elecciones.pack(before=self.frame_botones, pady=(50, 25))

        self.caja_jugador = self._crear_caja(nombre_izq, "#1a1a1a")
        self.caja_rival = self._crear_caja(nombre_der, "#1a1a1a")

    def _crear_caja(self, nombre, color_borde):
        contenedor = ctk.CTkFrame(self.frame_elecciones, fg_color="transparent")
        contenedor.pack(side="left", padx=25)

        ctk.CTkLabel(
            contenedor, text=nombre, font=("Arial", 26, "bold"), text_color="black"
        ).pack(pady=(0, 6))

        # El borde va en un CTkFrame (CTkLabel no soporta border_width/border_color).
        marco = ctk.CTkFrame(
            contenedor, width=130, height=130, corner_radius=10,
            border_width=3, border_color=color_borde, fg_color="transparent"
        )
        marco.pack()
        marco.pack_propagate(False)  # que no se encoja al tamaño del contenido

        caja = ctk.CTkLabel(marco, text="", fg_color="transparent")
        caja.pack(expand=True, fill="both")
        return caja

    def mostrar_elecciones(self, imagen_jugador, imagen_rival):
        #Rellena las dos cajas con las imágenes de la jugada de cada lado.
        self.caja_jugador.configure(image=imagen_jugador)
        self.caja_rival.configure(image=imagen_rival)

    def elegir_piedra(self):
        self.controlador.registrar_eleccion("piedra")

    def elegir_papel(self):
        self.controlador.registrar_eleccion("papel")

    def elegir_tijeras(self):
        self.controlador.registrar_eleccion("tijera")