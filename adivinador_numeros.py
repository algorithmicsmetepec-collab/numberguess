import sys
import random
from PyQt5.QtWidgets import QApplication, QWidget, QVBoxLayout, QHBoxLayout, QLabel, QPushButton
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QCursor

stylesheet = """
QWidget {
    background-color: #0f172a;
    color: #f8fafc;
    font-family: 'Segoe UI', Arial, sans-serif;
}
QLabel#title {
    font-size: 38px;
    font-weight: bold;
    color: #a855f7;
    margin-bottom: 5px;
}
QLabel#subtitle {
    font-size: 16px;
    color: #cbd5e1;
    margin-bottom: 25px;
}
QLabel#question {
    font-size: 26px;
    color: #f8fafc;
    margin: 15px 0px;
    font-weight: bold;
}
QLabel#numbers {
    font-size: 24px;
    font-weight: bold;
    background-color: #1e293b;
    color: #38bdf8;
    border: 2px solid #334155;
    border-radius: 15px;
    padding: 30px;
    margin: 20px 0px;
    line-height: 1.5;
}
QPushButton {
    color: white;
    border: none;
    border-radius: 10px;
    padding: 15px;
    font-size: 20px;
    font-weight: bold;
    min-width: 150px;
}
QPushButton#btnYes {
    background-color: #10b981;
}
QPushButton#btnYes:hover { background-color: #34d399; }
QPushButton#btnNo {
    background-color: #ef4444;
}
QPushButton#btnNo:hover { background-color: #f87171; }
QPushButton#btnRestart {
    background-color: #a855f7;
    margin-top: 20px;
}
QPushButton#btnRestart:hover { background-color: #c084fc; }
"""

class NumberGuesserApp(QWidget):
    def __init__(self):
        super().__init__()
        self.initUI()
        self.start_game()

    def initUI(self):
        self.setWindowTitle('⭐ Mago de los Números ⭐')
        self.setMinimumSize(800, 650)
        self.setStyleSheet(stylesheet)
        
        self.layout = QVBoxLayout()
        self.layout.setAlignment(Qt.AlignCenter)
        self.setLayout(self.layout)

        # Encabezado
        self.title = QLabel("Mago de los Números")
        self.title.setObjectName("title")
        self.title.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.title)

        self.subtitle = QLabel("Piensa un número del 1 al 100. Contesta correctamente y leeré tu mente.")
        self.subtitle.setObjectName("subtitle")
        self.subtitle.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.subtitle)

        # Caja de la pregunta
        self.question_label = QLabel("¿Tu número aparece aquí abajo?")
        self.question_label.setObjectName("question")
        self.question_label.setAlignment(Qt.AlignCenter)
        self.layout.addWidget(self.question_label)

        # Caja de los números
        self.numbers_label = QLabel()
        self.numbers_label.setObjectName("numbers")
        self.numbers_label.setAlignment(Qt.AlignCenter)
        self.numbers_label.setWordWrap(True)
        self.layout.addWidget(self.numbers_label)

        # Botones
        self.buttons_layout = QHBoxLayout()
        self.buttons_layout.setAlignment(Qt.AlignCenter)

        self.btn_yes = QPushButton("¡Sí!")
        self.btn_yes.setObjectName("btnYes")
        self.btn_yes.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_yes.clicked.connect(self.answer_yes)
        
        self.btn_no = QPushButton("No")
        self.btn_no.setObjectName("btnNo")
        self.btn_no.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_no.clicked.connect(self.answer_no)

        self.buttons_layout.addWidget(self.btn_yes)
        self.buttons_layout.addWidget(self.btn_no)
        self.layout.addLayout(self.buttons_layout)

        # Botón Volver a Jugar
        self.btn_restart = QPushButton("🔄 Jugar de nuevo")
        self.btn_restart.setObjectName("btnRestart")
        self.btn_restart.setCursor(QCursor(Qt.PointingHandCursor))
        self.btn_restart.clicked.connect(self.start_game)
        self.btn_restart.hide()
        
        self.layout.addWidget(self.btn_restart, alignment=Qt.AlignCenter)

    def start_game(self):
        self.candidates = list(range(1, 101))
        
        # UI resets
        self.btn_yes.show()
        self.btn_no.show()
        self.btn_restart.hide()
        self.numbers_label.setStyleSheet("") # reset styles if changed
        
        self.next_turn()

    def next_turn(self):
        if len(self.candidates) == 1:
            self.show_win()
            return
        elif len(self.candidates) == 0:
            # Por si miente el usuario
            self.show_error()
            return
            
        # Para que parezca magia, barajamos y partimos a la mitad 
        # (al ser seleccionados aleatoriamente es más difícil que el usuario vea un patrón de "corte a la mitad" simple)
        random.shuffle(self.candidates)
        mitad = len(self.candidates) // 2
        self.shown_numbers = self.candidates[:mitad]
        
        # Mostramos los seleccionados pero en orden para fácil lectura
        ordenados = sorted(self.shown_numbers)
        
        # Formatear números en texto para la pantalla
        text_num = "  -  ".join(str(n) for n in ordenados)
        self.numbers_label.setText(text_num)
        
        # Cambiar el texto de progreso
        self.question_label.setText(f"De los posibles números que quedan... ¿Está el tuyo aquí?")

    def answer_yes(self):
        # Si dice que sí, el número está en la lista que le mostramos
        self.candidates = self.shown_numbers
        self.next_turn()

    def answer_no(self):
        # Si dice que no, el número NO está en la lista que le mostramos (está en la otra mitad)
        self.candidates = [x for x in self.candidates if x not in self.shown_numbers]
        self.next_turn()

    def show_win(self):
        self.btn_yes.hide()
        self.btn_no.hide()
        
        numero_magico = self.candidates[0]
        
        self.question_label.setText("🔮 ¡He leído tu mente! Tu número es el:")
        self.numbers_label.setText(f"<span style='font-size: 80px; color: #fbbf24;'>{numero_magico}</span>")
        self.numbers_label.setStyleSheet("background-color: transparent; border: none;") # quitar caja para que resalte
        
        self.btn_restart.show()

    def show_error(self):
        self.btn_yes.hide()
        self.btn_no.hide()
        
        self.question_label.setText("🤔 Mmmm... algo no cuadra.")
        self.numbers_label.setText("Te has contradicho o has mentido en alguna pregunta. ¡La magia requiere sinceridad!")
        self.numbers_label.setStyleSheet("color: #ef4444; font-size: 20px;")
        
        self.btn_restart.show()

if __name__ == '__main__':
    app = QApplication(sys.argv)
    ex = NumberGuesserApp()
    ex.show()
    sys.exit(app.exec_())
