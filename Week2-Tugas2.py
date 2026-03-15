"""
Aplikasi Konversi Suhu
Nama: Nayla Anugerah Nisa
NIM: F1D02310020
"""

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QMessageBox
)
from PySide6.QtCore import Qt


class MainWindow(QWidget):

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_connections()

    def init_ui(self):

        self.setWindowTitle("Konversi Suhu")
        self.resize(450, 350)

        # ===== STYLE =====
        self.setStyleSheet("""

        QWidget{
            background-color:#f4f6f8;
            font-family:Segoe UI;
            font-size:14px;
        }

        QLabel#judul{
            background-color:#3c8dbc;
            color:white;
            font-size:18px;
            font-weight:bold;
            padding:10px;
            border-radius:10px;
        }

        QLineEdit{
            padding:10px;
            border:1px solid #4caf50;
            border-radius:8px;
            background:#e8f5e9;
        }

        QPushButton{
            background-color:#3c8dbc;
            color:white;
            padding:10px;
            border-radius:8px;
            font-weight:bold;
        }

        QPushButton:hover{
            background-color:#2e6fa3;
        }

        QLabel#hasil{
            background-color:#d6e6f5;
            padding:12px;
            border-left:5px solid #1b4f72;
            border-radius:8px;
        }

        """)

        # judul
        self.judul = QLabel("KONVERSI SUHU")
        self.judul.setObjectName("judul")
        self.judul.setAlignment(Qt.AlignCenter)

        # input
        self.label_input = QLabel("Masukkan Suhu (Celsius):")
        self.input_suhu = QLineEdit()
        self.input_suhu.setPlaceholderText("Masukkan suhu")

        # button
        self.btn_f = QPushButton("Fahrenheit")
        self.btn_k = QPushButton("Kelvin")
        self.btn_r = QPushButton("Reamur")

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_f)
        button_layout.addWidget(self.btn_k)
        button_layout.addWidget(self.btn_r)

        #hasil konersi
        self.label_hasil = QLabel("Hasil Konversi:")
        self.label_hasil.setObjectName("hasil")

        # layout
        layout = QVBoxLayout()

        layout.addWidget(self.judul)
        layout.addSpacing(10)

        layout.addWidget(self.label_input)
        layout.addWidget(self.input_suhu)

        layout.addSpacing(10)

        layout.addLayout(button_layout)

        layout.addSpacing(10)

        layout.addWidget(self.label_hasil)

        self.setLayout(layout)

    def setup_connections(self):

        self.btn_f.clicked.connect(self.konversi_fahrenheit)
        self.btn_k.clicked.connect(self.konversi_kelvin)
        self.btn_r.clicked.connect(self.konversi_reamur)

    # validasi
    def get_input(self):

        try:
            celsius = float(self.input_suhu.text())
            return celsius
        except:
            QMessageBox.warning(self, "Error", "Input harus berupa angka!")
            return None

    # konversi
    def konversi_fahrenheit(self):

        c = self.get_input()
        if c is None:
            return

        hasil = (c * 9/5) + 32
        self.label_hasil.setText(
            f"Hasil Konversi:\n\n{c:.2f} Celsius = {hasil:.2f} Fahrenheit"
        )

    def konversi_kelvin(self):

        c = self.get_input()
        if c is None:
            return

        hasil = c + 273.15
        self.label_hasil.setText(
            f"Hasil Konversi:\n\n{c:.2f} Celsius = {hasil:.2f} Kelvin"
        )

    def konversi_reamur(self):

        c = self.get_input()
        if c is None:
            return

        hasil = c * 4/5
        self.label_hasil.setText(
            f"Hasil Konversi:\n\n{c:.2f} Celsius = {hasil:.2f} Reamur"
        )


def main():

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()