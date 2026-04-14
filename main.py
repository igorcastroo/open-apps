from PyQt6.QtWidgets import QApplication, QWidget
import sys

app = QApplication(sys.argv)

janela = QWidget()
janela.setWindowTitle("Teste")
janela.resize(300, 200)
janela.show()

sys.exit(app.exec())