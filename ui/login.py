import sys
from PyQt5.QtWidgets import QWidget, QLabel, QLineEdit, QPushButton, QVBoxLayout

# Importación de la función que valida usuario en base de datos
from models.usuario import validar_usuario


class Login(QWidget):
    def __init__(self):
        super().__init__()

        # Configuración de la ventana
        self.setWindowTitle("Login - Farmacia")
        self.setGeometry(100, 100, 300, 200)

        # Layout principal
        layout = QVBoxLayout()

        # Etiqueta de título
        self.label = QLabel("Iniciar sesión")

        # Campo de usuario
        self.user = QLineEdit()
        self.user.setPlaceholderText("Usuario")

        # Campo de contraseña
        self.password = QLineEdit()
        self.password.setPlaceholderText("Contraseña")
        self.password.setEchoMode(QLineEdit.Password)

        # Botón de ingreso
        self.button = QPushButton("Ingresar")
        self.button.clicked.connect(self.validar)

        # Agregar elementos al layout
        layout.addWidget(self.label)
        layout.addWidget(self.user)
        layout.addWidget(self.password)
        layout.addWidget(self.button)

        # Asignar layout a la ventana
        self.setLayout(layout)

        # Referencia a ventana principal (IMPORTANTE para que no se cierre)
        self.main_window = None

    # Método que se ejecuta al presionar el botón
    def validar(self):
        usuario = self.user.text().strip()
        contraseña = self.password.text().strip()

        print("Intentando login...")
        print("Usuario:", usuario)
        print("Contraseña:", contraseña)

        try:
            resultado = validar_usuario(usuario, contraseña)
            print("Resultado BD:", resultado)

            if resultado:
                print("Login correcto")

                from ui.main_window import MainWindow

                # Crear y guardar referencia
                self.main_window = MainWindow()
                self.main_window.show()

                # Ocultar login
                self.hide()
            else:
                print("Usuario o contraseña incorrectos")

        except Exception as e:
            print("Error en login:", e)