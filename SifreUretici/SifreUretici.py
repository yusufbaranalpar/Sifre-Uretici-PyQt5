import string
import secrets
import sys 
from PyQt5.QtWidgets import QApplication, QMainWindow, QMessageBox
from ui_sifre_uretici import Ui_MainWindow
from PyQt5.QtGui import QIcon
class SifreUreticiApp(QMainWindow):
    def __init__(self):
       super(SifreUreticiApp, self).__init__()
       self.ui = Ui_MainWindow()
       self.ui.setupUi(self)
       self.setWindowTitle("Şifre Üretici ve Güç Analizörü")
       self.setWindowIcon(QIcon("kilit.png"))
       self.setStyleSheet("""
            QMainWindow {
                background-color: #f0f4f8;
            }
            QLabel, QCheckBox {
                color: #1e293b;
                font-size: 13px;
            }
            QLineEdit, QSpinBox {
                background-color: #ffffff;
                color: #0f172a;
                border: 1px solid #cbd5e1;
                border-radius: 5px;
                padding: 4px;
                font-weight: bold;
            }
            QPushButton {
                background-color: #0284c7;
                color: white;
                border-radius: 6px;
                padding: 6px;
                font-weight: bold;
            }
            QPushButton:hover {
                background-color: #0369a1;
            }
        """)
       self.ui.btnUret.clicked.connect(self.sifre_uret)
       self.ui.btnKopyala.clicked.connect(self.panoya_kopyala)
       self.ui.txt_sifre.textChanged.connect(self.guc_analiz_et)
    def sifre_uret(self):
        uzunluk = self.ui.spin_uzunluk.value()
        havuz = ""
        if self.ui.chk_buyuk.isChecked():
              havuz += string.ascii_uppercase
        if self.ui.chk_kucuk.isChecked():
              havuz += string.ascii_lowercase
        if self.ui.chk_rakam.isChecked():
              havuz += string.digits
        if self.ui.chk_sembol.isChecked():
              havuz += "!@#$%^&*()-_=+[]{}|;:,.<>?"
        if not havuz:
              QMessageBox.warning(self, "Uyarı", "En az bir seçenek işaretleyin!")
              return
        yeni_sifre = "".join(secrets.choice(havuz) for _ in range(uzunluk))
        self.ui.txt_sifre.setText(yeni_sifre)
    def panoya_kopyala(self):
        sifre = self.ui.txt_sifre.text()
        if sifre:
            QApplication.clipboard().setText(sifre)
            # QMessageBox.information(self, "Bilgi", "Şifre panoya kopyalandı!")
        else:
            QMessageBox.warning(self, "Uyarı", "Kopyalanacak bir şifre yok!")
    def guc_analiz_et(self):
        sifre = self.ui.txt_sifre.text()
        if not sifre:
           self.ui.bar_guc.setValue(0)
           self.ui.lbl_durum.setText("Durum: Bekleniyor")
           self.ui.bar_guc.setStyleSheet("")
           return
        puan = 0
        if len(sifre) >= 8:  puan += 20

        if len(sifre) >= 12: puan += 20

        if len(sifre) >= 16: puan += 10

        if any(c.isupper() for c in sifre):
            puan += 12

        if any(c.islower() for c in sifre):
            puan += 13

        if any(c.isdigit() for c in sifre):
            puan += 12

        if any(c in "!@#$%^&*()-_=+[]{}|;:,.<>?" for c in sifre):
            puan += 13

        self.ui.bar_guc.setValue(puan)
        if puan >= 80:
            self.ui.lbl_durum.setText("Durum: Güçlü")
            self.ui.bar_guc.setStyleSheet("QProgressBar::chunk { background-color: #27ae60; }")
        elif puan >= 60:
            self.ui.lbl_durum.setText("Durum: Orta")
            self.ui.bar_guc.setStyleSheet("QProgressBar::chunk { background-color: #f39c12; }")
        else:
            self.ui.lbl_durum.setText("Durum: Zayıf")
            self.ui.bar_guc.setStyleSheet("QProgressBar::chunk { background-color: #e74c3c; }")

if  __name__ == "__main__":
    app = QApplication(sys.argv)
    window = SifreUreticiApp()
    window.show()
    sys.exit(app.exec_())