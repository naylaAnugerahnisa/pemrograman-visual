"""
Aplikasi Form Biodata Mahasiswa
Nama: Nayla Anugerah Nisa
NIM: F1D02310020
"""

import sys
from PySide6.QtWidgets import (
    QApplication, QWidget, QLabel, QLineEdit,
    QPushButton, QVBoxLayout, QHBoxLayout,
    QComboBox, QMessageBox
)
from PySide6.QtCore import Qt


class MainWindow(QWidget):
    """Jendela utama aplikasi."""

    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_connections()

    def init_ui(self):

        self.setWindowTitle("Form Biodata Mahasiswa")
        self.resize(420, 420)
        self.setStyleSheet("""

        QWidget{
            background-color:#f5f7fa;
            font-family:Segoe UI;
            font-size:14px;
        }

        QLabel{
            font-weight:500;
        }

        QLineEdit, QComboBox{
            padding:8px;
            border:1px solid #cccccc;
            border-radius:10px;
            background:white;
        }

        QLineEdit:focus, QComboBox:focus{
            border:1px solid #3498db;
        }

        QPushButton{
            padding:8px;
            border-radius:10px;
            font-weight:bold;
        }

        QPushButton#tampil{
            background-color:#3498db;
            color:white;
        }

        QPushButton#tampil:hover{
            background-color:#2980b9;
        }

        QPushButton#reset{
            background-color:#e74c3c;
            color:white;
        }

        QPushButton#reset:hover{
            background-color:#c0392b;
        }

        """)

        self.label_nama = QLabel("Nama Lengkap:")
        self.input_nama = QLineEdit()
        self.input_nama.setPlaceholderText("Masukkan Nama Lengkap")

        self.label_nim = QLabel("NIM:")
        self.input_nim = QLineEdit()
        self.input_nim.setPlaceholderText("Masukkan NIM")

        self.label_kelas = QLabel("Kelas:")
        self.input_kelas = QLineEdit()
        self.input_kelas.setPlaceholderText("Contoh: TI-2A")

        self.label_jk = QLabel("Jenis Kelamin:")
        self.combo_jk = QComboBox()
        self.combo_jk.addItems(["", "Laki-laki", "Perempuan"])

        # button
        self.btn_tampilkan = QPushButton("Tampilkan")
        self.btn_tampilkan.setObjectName("tampil")

        self.btn_reset = QPushButton("Reset")
        self.btn_reset.setObjectName("reset")

        button_layout = QHBoxLayout()
        button_layout.addWidget(self.btn_tampilkan)
        button_layout.addWidget(self.btn_reset)

        # hasil
        self.label_hasil = QLabel("")
        self.label_hasil.setAlignment(Qt.AlignLeft)
        self.label_hasil.setStyleSheet("""
            background-color:#d4edda;
            padding:12px;
            border-left:6px solid #28a745;
            border-radius:10px;
        """)

        #layout
        layout = QVBoxLayout()

        layout.addWidget(self.label_nama)
        layout.addWidget(self.input_nama)

        layout.addWidget(self.label_nim)
        layout.addWidget(self.input_nim)

        layout.addWidget(self.label_kelas)
        layout.addWidget(self.input_kelas)

        layout.addWidget(self.label_jk)
        layout.addWidget(self.combo_jk)

        layout.addLayout(button_layout)

        layout.addWidget(self.label_hasil)

        self.setLayout(layout)

    def setup_connections(self):
        """Menghubungkan tombol dengan fungsi."""
        self.btn_tampilkan.clicked.connect(self.tampilkan_data)
        self.btn_reset.clicked.connect(self.reset_form)

    def tampilkan_data(self):

        nama = self.input_nama.text()
        nim = self.input_nim.text()
        kelas = self.input_kelas.text()
        jk = self.combo_jk.currentText()

        if nama == "" or nim == "" or kelas == "" or jk == "":
            QMessageBox.warning(self, "Peringatan", "Semua field harus diisi!")
            return

        hasil = (
            "DATA BIODATA\n\n"
            f"Nama: {nama}\n"
            f"NIM: {nim}\n"
            f"Kelas: {kelas}\n"
            f"Jenis Kelamin: {jk}"
        )

        self.label_hasil.setText(hasil)

    def reset_form(self):

        self.input_nama.clear()
        self.input_nim.clear()
        self.input_kelas.clear()
        self.combo_jk.setCurrentIndex(0)
        self.label_hasil.setText("")


def main():

    app = QApplication(sys.argv)

    window = MainWindow()
    window.show()

    sys.exit(app.exec())


if __name__ == "__main__":
    main()