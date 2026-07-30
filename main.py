import os
import customtkinter as ctk
from PIL import Image
from logic import reglas
from screens.pantalla_juego import PantallaJuego


class JuegoApp(ctk.CTk):
    def __init__(self):
        super().__init__()

        # ---------- Configuración ----------
        ctk.set_appearance_mode("dark")
        ctk.set_default_color_theme("blue")

        self.title("PiPa Te")
        # 📐 Nuevas dimensiones verticales
        self.geometry("430x700")
        self.resizable(False, False)

        # ---------- Variables de estado ----------
        self.modo = ctk.StringVar(value="Máquina")
        self.turno_actual = 1
        self.eleccion_jugador1 = None

        self.nombre_jugador1 = "Jugador 1"
        self.nombre_jugador2 = "Jugador 2"

        self.rondas_totales = 3
        self.ronda_actual = 1
        self.puntos_jugador1 = 0
        self.puntos_jugador2 = 0  # PC en modo Máquina, o Jugador 2 en modo 1v1
        self.ultimo_resultado = None

        self.frame_juego = None      # contenedor de la pantalla de juego activa
        self.pantalla_juego = None   # referencia al widget PantallaJuego activo
        self.frame_resultado = None
        self.label_estadisticas = None

        # ---------- Construcción del menú de inicio (Vertical) ----------
        self.frame_menu = ctk.CTkFrame(self, fg_color="#FFD500")
        self.frame_menu.pack(expand=True, fill="both")

        self.cargar_imagenes_menu()

        # El footer se empaqueta PRIMERO abajo
        self.crear_footer()

        # Contenedor central vertical para que todo quepa cómodamente
        self.frame_contenido = ctk.CTkFrame(self.frame_menu, fg_color="transparent")
        self.frame_contenido.pack(expand=True, fill="both", padx=20, pady=10)

        self.crear_logo()
        self.crear_titulo()
        self.crear_decoracion()
        self.crear_campo_nombre()
        self.crear_seleccion_modo()
        self.crear_rondas()
        self.crear_boton_start()

    def ruta_assets(self, nombre_archivo):
        """Ruta absoluta a un archivo de assets/."""
        carpeta_proyecto = os.path.dirname(os.path.abspath(__file__))
        return os.path.join(carpeta_proyecto, "assets", nombre_archivo)

    def cargar_imagenes_menu(self):
        self.img_piedra_menu = ctk.CTkImage(Image.open(self.ruta_assets("PIEDRA.png")), size=(80, 80))
        self.img_papel_menu = ctk.CTkImage(Image.open(self.ruta_assets("PAPEL.png")), size=(80, 80))
        self.img_tijera_menu = ctk.CTkImage(Image.open(self.ruta_assets("TIJERA.png")), size=(80, 80))

    # ---------- Componentes del menú principal ----------

    def crear_logo(self):
        self.imagen = ctk.CTkImage(
            light_image=Image.open(self.ruta_assets("logoIngcivil.png")),
            dark_image=Image.open(self.ruta_assets("logoIngcivil.png")),
            size=(170, 170)
        )
        self.logo = ctk.CTkLabel(self.frame_contenido, image=self.imagen, text="")
        self.logo.pack(pady=(15, 0))

    def crear_titulo(self):
        self.titulo = ctk.CTkLabel(
            self.frame_contenido,
            text="Piedra Papel o Tijera",
            font=("Impact", 30),
            text_color="black",
            justify="center"
        )
        self.titulo.pack(pady=(0, 20))

    def crear_decoracion(self):
        """Muestra las 3 jugadas centradas."""
        frame_manos = ctk.CTkFrame(self.frame_contenido, fg_color="transparent")
        frame_manos.pack(pady=(0, 15))

        self._crear_mano_decorativa(frame_manos, self.img_piedra_menu, "PIEDRA")
        self._crear_mano_decorativa(frame_manos, self.img_papel_menu, "PAPEL")
        self._crear_mano_decorativa(frame_manos, self.img_tijera_menu, "TIJERA")

    def _crear_mano_decorativa(self, master, imagen, texto):
        contenedor = ctk.CTkFrame(master, fg_color="transparent")
        contenedor.pack(side="left", padx=10)

        ctk.CTkLabel(contenedor, image=imagen, text="").pack()
        ctk.CTkLabel(
            contenedor, text=texto, font=("Arial", 9, "bold"), text_color="black"
        ).pack(pady=(2, 0))

    def crear_campo_nombre(self):
        ctk.CTkLabel(
            self.frame_contenido, text="Ingresa tu nombre",
            font=("Arial", 14, "bold"), text_color="black"
        ).pack(pady=(0, 10))

        self.entry_nombre = ctk.CTkEntry(
            self.frame_contenido, placeholder_text="Tu nombre",
            width=240, height=35, fg_color="white", text_color="black",
            border_color="black", placeholder_text_color="gray"
        )
        self.entry_nombre.pack(pady=(0, 15))

    def crear_seleccion_modo(self):
        ctk.CTkLabel(
            self.frame_contenido, text="Modo de juego",
            font=("Arial", 14, "bold"), text_color="black"
        ).pack(pady=(0, 4))

        frame_modo = ctk.CTkFrame(self.frame_contenido, fg_color="transparent")
        frame_modo.pack(pady=(0, 15))

        ctk.CTkRadioButton(
            frame_modo, text=" VS Máquina", variable=self.modo, value="Máquina",
            text_color="black", fg_color="black", hover_color="#333333"
        ).pack(side="left", padx=10)

        ctk.CTkRadioButton(
            frame_modo, text="1 VS 1", variable=self.modo, value="Jugador",
            text_color="black", fg_color="black", hover_color="#333333"
        ).pack(side="left", padx=10)

    def crear_rondas(self):
        frame_rondas = ctk.CTkFrame(self.frame_contenido, fg_color="transparent")
        frame_rondas.pack(pady=(0, 20))

        ctk.CTkLabel(
            frame_rondas, text="Rondas:", font=("Arial", 14, "bold"), text_color="black"
        ).pack(side="left", padx=(0, 10))

        self.combo = ctk.CTkComboBox(
            frame_rondas, values=["1", "3", "5", "7"], width=100, height=32,
            fg_color="white", text_color="black",
            button_color="black", button_hover_color="#333333",
            dropdown_fg_color="white", dropdown_text_color="black"
        )
        self.combo.set("3")
        self.combo.pack(side="left")

    def crear_boton_start(self):
        ctk.CTkButton(
            self.frame_contenido,
            text="START",
            width=220,
            height=48,
            font=("Arial", 18, "bold"),
            fg_color="black",
            hover_color="#333333",
            text_color="#FFD500",
            command=self.iniciar
        ).pack(pady=(5, 5))

    def crear_footer(self):
        footer = ctk.CTkFrame(self.frame_menu, fg_color="transparent")
        footer.pack(side="bottom", fill="x", padx=20, pady=8)

        ctk.CTkLabel(
            footer, text="© UTMACH • CDIA", text_color="black", font=("Arial", 11)
        ).pack(side="left")

        ctk.CTkLabel(
            footer, text="Versión 1.0", text_color="black", font=("Arial", 11)
        ).pack(side="right")

    # ---------- Navegación entre pantallas ----------

    def iniciar(self):
        nombre_ingresado = self.entry_nombre.get().strip()
        self.nombre_jugador1 = nombre_ingresado if nombre_ingresado else "Jugador 1"

        self.rondas_totales = int(self.combo.get())
        self.ronda_actual = 1
        self.puntos_jugador1 = 0
        self.puntos_jugador2 = 0
        self.turno_actual = 1
        self.eleccion_jugador1 = None
        self.ultimo_resultado = None

        if self.modo.get() == "Jugador":
            self.pedir_nombre_jugador2()

        self.frame_menu.pack_forget()
        self.mostrar_pantalla_juego()

    def pedir_nombre_jugador2(self):
        dialogo = ctk.CTkInputDialog(text="Nombre del Jugador 2:", title="¿Quién más juega?")
        nombre2 = dialogo.get_input()
        self.nombre_jugador2 = nombre2.strip() if nombre2 and nombre2.strip() else "Jugador 2"

    def obtener_nombres_jugadores(self):
        if self.modo.get() == "Máquina":
            return self.nombre_jugador1, "Máquina"
        return self.nombre_jugador1, self.nombre_jugador2

    def calcular_porcentajes(self):
        rondas_ganadas_totales = self.puntos_jugador1 + self.puntos_jugador2
        if rondas_ganadas_totales == 0:
            return 0, 0
        porc1 = round((self.puntos_jugador1 / rondas_ganadas_totales) * 100)
        porc2 = round((self.puntos_jugador2 / rondas_ganadas_totales) * 100)
        return porc1, porc2

    def mostrar_pantalla_juego(self):
        if self.frame_juego is not None:
            self.frame_juego.destroy()

        self.frame_juego = ctk.CTkFrame(self, fg_color="#FFD500")
        self.frame_juego.pack(expand=True, fill="both")

        texto_encabezado = (
            f"Ronda {self.ronda_actual}/{self.rondas_totales}   |   "
            f"{self.puntos_jugador1} - {self.puntos_jugador2}"
        )
        ctk.CTkLabel(
            self.frame_juego, text=texto_encabezado, font=("Arial", 15, "bold"),
            text_color="black"
        ).pack(pady=(15, 3))

        nombre_izq, nombre_der = self.obtener_nombres_jugadores()
        porc_izq, porc_der = self.calcular_porcentajes()
        self.label_estadisticas = ctk.CTkLabel(
            self.frame_juego,
            text=f"{nombre_izq}: {porc_izq}%   |   {nombre_der}: {porc_der}%",
            font=("Arial", 15, "bold"), text_color="black"
        )
        self.label_estadisticas.pack(pady=(0, 8))

        self.pantalla_juego = PantallaJuego(self.frame_juego, self)
        self.pantalla_juego.pack(expand=True, fill="both")

        if self.modo.get() == "Jugador" and self.turno_actual == 1:
            self.pantalla_juego.pantalla.configure(text=f"Turno de {self.nombre_jugador1} 🙋")

    def volver_al_menu(self):
        if self.frame_resultado is not None:
            self.frame_resultado.destroy()
            self.frame_resultado = None
        if self.frame_juego is not None:
            self.frame_juego.destroy()
            self.frame_juego = None
            self.pantalla_juego = None
        self.frame_menu.pack(expand=True, fill="both")

    # ---------- Lógica del juego ----------

    def registrar_eleccion(self, eleccion):
        if self.modo.get() == "Máquina":
            eleccion_pc = reglas.jugada_maquina()
            self.resolver_ronda(eleccion, eleccion_pc)
        else:
            self.registrar_eleccion_1v1(eleccion)

    def registrar_eleccion_1v1(self, eleccion):
        if self.turno_actual == 1:
            self.eleccion_jugador1 = eleccion
            self.turno_actual = 2
            self.pantalla_juego.pantalla.configure(text=f"Turno de {self.nombre_jugador2} 🙋")
        else:
            self.resolver_ronda(self.eleccion_jugador1, eleccion)
            self.turno_actual = 1

    def resolver_ronda(self, eleccion_jugador, eleccion_rival):
        resultado = reglas.jugar_ronda(eleccion_jugador, eleccion_rival)
        self.ultimo_resultado = resultado
        es_maquina = self.modo.get() == "Máquina"

        mapa_imagenes = {
            "piedra": self.pantalla_juego.img_piedra,
            "papel": self.pantalla_juego.img_papel,
            "tijera": self.pantalla_juego.img_tijeras,
        }
        self.pantalla_juego.mostrar_elecciones(
            mapa_imagenes[eleccion_jugador], mapa_imagenes[eleccion_rival]
        )

        if resultado == "jugador":
            self.puntos_jugador1 += 1
            texto = f"🏆 ¡Ganaste la ronda, {self.nombre_jugador1}!" if es_maquina else f"🏆 ¡Gana {self.nombre_jugador1}!"
        elif resultado == "rival":
            self.puntos_jugador2 += 1
            texto = "💻 Gana la Máquina" if es_maquina else f"🏆 ¡Gana {self.nombre_jugador2}!"
        else:
            texto = "🤝 Empate — se repite la ronda"

        self.pantalla_juego.pantalla.configure(text=texto)
        self.pantalla_juego.btn_piedra.configure(state="disabled")
        self.pantalla_juego.btn_papel.configure(state="disabled")
        self.pantalla_juego.btn_tijeras.configure(state="disabled")

        self.after(1500, self.avanzar_ronda)

    def avanzar_ronda(self):
        if self.ultimo_resultado == "empate":
            self.mostrar_pantalla_juego()
        elif self.ronda_actual >= self.rondas_totales or self.partida_decidida():
            self.mostrar_resultado_final()
        else:
            self.ronda_actual += 1
            self.mostrar_pantalla_juego()

    def partida_decidida(self):
        mayoria = self.rondas_totales // 2 + 1
        return self.puntos_jugador1 >= mayoria or self.puntos_jugador2 >= mayoria

    def mostrar_resultado_final(self):
        if self.frame_juego is not None:
            self.frame_juego.destroy()
            self.frame_juego = None
            self.pantalla_juego = None

        es_maquina = self.modo.get() == "Máquina"
        if self.puntos_jugador1 > self.puntos_jugador2:
            ganador = f"¡Ganaste la partida, {self.nombre_jugador1}! 🏆" if es_maquina else f"¡{self.nombre_jugador1} gana la partida! 🏆"
        elif self.puntos_jugador2 > self.puntos_jugador1:
            ganador = "Gana la Máquina 💻" if es_maquina else f"¡{self.nombre_jugador2} gana la partida! 🏆"
        else:
            ganador = "Empate en la partida 🤝"

        self.frame_resultado = ctk.CTkFrame(self, fg_color="#FFD500")
        self.frame_resultado.pack(expand=True, fill="both")

        ctk.CTkLabel(
            self.frame_resultado, text=ganador, font=("Arial", 22, "bold"), text_color="black", wraplength=380
        ).pack(pady=(120, 10))

        ctk.CTkLabel(
            self.frame_resultado,
            text=f"{self.puntos_jugador1} - {self.puntos_jugador2}",
            font=("Arial", 42, "bold"), text_color="black"
        ).pack(pady=20)

        ctk.CTkButton(
            self.frame_resultado, text="Volver al menú",
            width=200, height=45,
            fg_color="black", hover_color="#333333", text_color="#FFD500",
            font=("Arial", 15, "bold"),
            command=self.volver_al_menu
        ).pack(pady=30)


if __name__ == "__main__":
    app = JuegoApp()
    app.mainloop()