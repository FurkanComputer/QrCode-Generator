import io
import os
import re
import sys
import pyqrcode
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont, QPixmap
from PyQt5.QtWidgets import (
    QApplication,
    QComboBox,
    QFileDialog,
    QFrame,
    QHBoxLayout,
    QLabel,
    QMessageBox,
    QProgressBar,
    QPushButton,
    QTextEdit,
    QVBoxLayout,
    QWidget,
)


class ModernQRStudio(QWidget):
    def __init__(self):
        super().__init__()
        self.init_ui()

    def init_ui(self):
        self.setWindowTitle("QR Studio — Akıllı QR Kod Üretici")
        self.setFixedSize(780, 480)
        self.setStyleSheet("""
            QWidget {
                background-color: #f1f5f9;
                font-family: 'Segoe UI', sans-serif;
                color: #1e293b;
            }
            QFrame#Card {
                background-color: #ffffff;
                border-radius: 12px;
                border: 1px solid #e2e8f0;
            }
            QTextEdit {
                background-color: #f8fafc;
                border: 1.5px solid #cbd5e1;
                border-radius: 8px;
                padding: 10px;
                font-size: 13px;
                color: #0f172a;
            }
            QTextEdit:focus {
                border: 1.5px solid #2563eb;
                background-color: #ffffff;
            }
            QComboBox {
                background-color: #f8fafc;
                border: 1.5px solid #cbd5e1;
                border-radius: 6px;
                padding: 5px 10px;
                font-size: 12px;
                font-weight: 600;
            }
            QPushButton#PrimaryBtn {
                background-color: #2563eb;
                color: #ffffff;
                border: none;
                border-radius: 8px;
                padding: 11px;
                font-size: 13px;
                font-weight: bold;
            }
            QPushButton#PrimaryBtn:hover {
                background-color: #1d4ed8;
            }
            QPushButton#PrimaryBtn:pressed {
                background-color: #1e40af;
            }
            QPushButton#SecondaryBtn {
                background-color: #f1f5f9;
                color: #475569;
                border: 1px solid #cbd5e1;
                border-radius: 8px;
                padding: 11px 14px;
                font-size: 13px;
                font-weight: 600;
            }
            QPushButton#SecondaryBtn:hover {
                background-color: #e2e8f0;
                color: #0f172a;
            }
            QProgressBar {
                border: none;
                border-radius: 6px;
                text-align: center;
                background-color: #e2e8f0;
                height: 18px;
                font-size: 11px;
                font-weight: bold;
                color: #1e293b;
            }
            QProgressBar::chunk {
                background-color: #10b981;
                border-radius: 6px;
            }
        """)

        main_layout = QHBoxLayout()
        main_layout.setContentsMargins(20, 20, 20, 20)
        main_layout.setSpacing(18)

        # ================= SOL PANEL (Giriş ve Kontroller) =================
        left_card = QFrame()
        left_card.setObjectName("Card")
        left_layout = QVBoxLayout(left_card)
        left_layout.setContentsMargins(20, 20, 20, 20)
        left_layout.setSpacing(12)

        # Üst Başlık ve Mod Rozeti
        header_row = QHBoxLayout()
        title_label = QLabel("QR Studio")
        title_label.setFont(QFont("Segoe UI", 16, QFont.Bold))
        header_row.addWidget(title_label)

        self.mode_badge = QLabel("Tekli Mod")
        self.mode_badge.setAlignment(Qt.AlignCenter)
        self.mode_badge.setStyleSheet("""
            background-color: #dbeafe;
            color: #1e40af;
            border-radius: 10px;
            padding: 3px 10px;
            font-size: 11px;
            font-weight: bold;
        """)
        header_row.addStretch()
        header_row.addWidget(self.mode_badge)
        left_layout.addLayout(header_row)

        desc_label = QLabel("Tek bir bağlantı girin veya toplu üretim için her satıra bir URL yazın:")
        desc_label.setStyleSheet("color: #64748b; font-size: 12px;")
        left_layout.addWidget(desc_label)

        # URL Giriş Alanı
        self.url_text = QTextEdit()
        self.url_text.setPlaceholderText("https://furkanyazilim.com")
        self.url_text.textChanged.connect(self.on_text_changed)
        left_layout.addWidget(self.url_text)

        # Ayarlar Satırı (Çözünürlük / Boyut Seçimi)
        settings_row = QHBoxLayout()
        scale_lbl = QLabel("Çıktı Kalitesi (Scale):")
        scale_lbl.setStyleSheet("font-size: 12px; font-weight: 600; color: #475569;")
        self.scale_combo = QComboBox()
        self.scale_combo.addItems(["Standart (6x)", "Yüksek (10x)", "Ultra (14x)"])
        settings_row.addWidget(scale_lbl)
        settings_row.addStretch()
        settings_row.addWidget(self.scale_combo)
        left_layout.addLayout(settings_row)

        # Aksiyon Butonları
        btn_row = QHBoxLayout()
        btn_row.setSpacing(10)

        self.clear_btn = QPushButton("Temizle")
        self.clear_btn.setObjectName("SecondaryBtn")
        self.clear_btn.setCursor(Qt.PointingHandCursor)
        self.clear_btn.clicked.connect(self.clear_all)

        self.generate_btn = QPushButton("QR Kodu Kaydet")
        self.generate_btn.setObjectName("PrimaryBtn")
        self.generate_btn.setCursor(Qt.PointingHandCursor)
        self.generate_btn.clicked.connect(self.generate_qr_code)

        btn_row.addWidget(self.clear_btn)
        btn_row.addWidget(self.generate_btn, stretch=1)
        left_layout.addLayout(btn_row)

        # İlerleme Çubuğu ve Durum
        self.progress_bar = QProgressBar()
        self.progress_bar.setValue(0)
        left_layout.addWidget(self.progress_bar)

        self.situation_label = QLabel("Hazır — Metin veya URL bekleniyor")
        self.situation_label.setStyleSheet("color: #64748b; font-size: 11px; font-weight: 600;")
        left_layout.addWidget(self.situation_label)

        # ================= SAĞ PANEL (Canlı Önizleme Kartı) =================
        right_card = QFrame()
        right_card.setObjectName("Card")
        right_card.setFixedWidth(280)
        right_layout = QVBoxLayout(right_card)
        right_layout.setContentsMargins(20, 20, 20, 20)
        right_layout.setSpacing(12)

        preview_title = QLabel("Canlı Önizleme")
        preview_title.setFont(QFont("Segoe UI", 13, QFont.Bold))
        preview_title.setAlignment(Qt.AlignCenter)
        right_layout.addWidget(preview_title)

        # QR Görsel Alanı
        self.preview_box = QLabel("Önizleme için\nsol alana yazın")
        self.preview_box.setFixedSize(220, 220)
        self.preview_box.setAlignment(Qt.AlignCenter)
        self.preview_box.setStyleSheet("""
            background-color: #f8fafc;
            border: 2px dashed #cbd5e1;
            border-radius: 10px;
            color: #94a3b8;
            font-size: 12px;
        """)
        right_layout.addWidget(self.preview_box, alignment=Qt.AlignCenter)

        self.preview_info = QLabel("İlk satırdaki veri anlık gösterilir")
        self.preview_info.setAlignment(Qt.AlignCenter)
        self.preview_info.setWordWrap(True)
        self.preview_info.setStyleSheet("color: #64748b; font-size: 11px;")
        right_layout.addWidget(self.preview_info)
        right_layout.addStretch()

        main_layout.addWidget(left_card, stretch=1)
        main_layout.addWidget(right_card)
        self.setLayout(main_layout)

    def get_urls(self):
        raw = self.url_text.toPlainText().strip()
        return [line.strip() for line in raw.splitlines() if line.strip()]

    def get_selected_scale(self):
        text = self.scale_combo.currentText()
        if "10x" in text:
            return 10
        if "14x" in text:
            return 14
        return 6

    def on_text_changed(self):
        urls = self.get_urls()
        count = len(urls)

        # Dinamik Mod ve Buton Güncellemesi (UX Geri Bildirimi)
        if count <= 1:
            self.mode_badge.setText("Tekli Mod")
            self.mode_badge.setStyleSheet("""
                background-color: #dbeafe; color: #1e40af;
                border-radius: 10px; padding: 3px 10px; font-size: 11px; font-weight: bold;
            """)
            self.generate_btn.setText("QR Kodu Kaydet")
        else:
            self.mode_badge.setText(f"Toplu Mod ({count} Adet)")
            self.mode_badge.setStyleSheet("""
                background-color: #fef3c7; color: #b45309;
                border-radius: 10px; padding: 3px 10px; font-size: 11px; font-weight: bold;
            """)
            self.generate_btn.setText(f"{count} Adet QR Kodu Klasöre Kaydet")

        # Canlı Önizleme Güncellemesi (Bellek içi PNG Buffer)
        if count >= 1:
            try:
                qr = pyqrcode.create(urls[0])
                buffer = io.BytesIO()
                qr.png(buffer, scale=5)
                pixmap = QPixmap()
                pixmap.loadFromData(buffer.getvalue())
                scaled_pixmap = pixmap.scaled(200, 200, Qt.KeepAspectRatio, Qt.SmoothTransformation)
                self.preview_box.setPixmap(scaled_pixmap)
                self.preview_box.setStyleSheet("""
                    background-color: #ffffff;
                    border: 1.5px solid #cbd5e1;
                    border-radius: 10px;
                """)
                short_text = urls[0][:32] + "..." if len(urls[0]) > 32 else urls[0]
                self.preview_info.setText(f"Önizlenen: {short_text}")
            except Exception:
                pass
        else:
            self.preview_box.clear()
            self.preview_box.setText("Önizleme için\nsol alana yazın")
            self.preview_box.setStyleSheet("""
background-color: #f8fafc;
border: 2px dashed #cbd5e1;
border-radius: 10px;
color: #94a3b8;
font-size: 12px;""")
        self.preview_info.setText("İlk satırdaki veri anlık gösterilir")

    def clear_all(self):
        self.url_text.clear()
        self.progress_bar.setValue(0)
        self.situation_label.setText("Temizlendi — Yeni giriş bekleniyor")
        self.situation_label.setStyleSheet(
            "color: #64748b; font-size: 11px; font-weight: 600;"
        )

    def sanitize_filename(self, text, index):
        clean = re.sub(r"https?://(www\.)?", "", text)
        clean = re.sub(r"[^a-zA-Z0-9_-]", "", clean)[:25].strip()
        return f"{index}_{clean}.png" if clean else f"qr_code_{index}.png"

    def generate_qr_code(self):
        urls = self.get_urls()
        if not urls:
            QMessageBox.warning(
                self, "Eksik Bilgi", "Lütfen en az bir URL veya metin girin!"
            )
            return

        scale = self.get_selected_scale()
        self.progress_bar.setValue(0)
        QApplication.processEvents()

        if len(urls) == 1:
            self.progress_bar.setMaximum(100)
            self.progress_bar.setValue(40)
            QApplication.processEvents()
            default_name = self.sanitize_filename(urls[0], 1)
            file_path, _ = QFileDialog.getSaveFileName(
                self, "QR Kodu Kaydet", default_name, "PNG Dosyaları (*.png)"
            )
            if not file_path:
                self.progress_bar.setValue(0)
                self.situation_label.setText("İşlem kullanıcı tarafından iptal edildi.")
                self.situation_label.setStyleSheet(
                    "color: #dc2626; font-size: 11px; font-weight: 600;"
                )
                return

            try:
                pyqrcode.create(urls[0]).png(file_path, scale=scale)
            except (OSError, ValueError) as exc:
                QMessageBox.critical(
                    self, "Kaydetme Hatası", f"QR kod kaydedilemedi:\n{exc}"
                )
                self.progress_bar.setValue(0)
                return

            self.progress_bar.setValue(100)
            self.situation_label.setText("✓ QR kod başarıyla kaydedildi!")
            self.situation_label.setStyleSheet(
                "color: #059669; font-size: 11px; font-weight: bold;"
            )
            return

        folder_path = QFileDialog.getExistingDirectory(
            self, "QR Kodların Kaydedileceği Klasörü Seçin"
        )
        if not folder_path:
            self.situation_label.setText("Klasör seçimi iptal edildi.")
            self.situation_label.setStyleSheet(
                "color: #dc2626; font-size: 11px; font-weight: 600;"
            )
            return

        self.progress_bar.setMaximum(len(urls))
        for index, url in enumerate(urls, start=1):
            file_name = self.sanitize_filename(url, index)
            file_path = os.path.join(folder_path, file_name)
            try:
                pyqrcode.create(url).png(file_path, scale=scale)
            except (OSError, ValueError) as exc:
                QMessageBox.critical(
                    self,
                    "Kaydetme Hatası",
                    f"{file_name} kaydedilemedi:\n{exc}",
                )
                self.progress_bar.setValue(index - 1)
                return

            self.progress_bar.setValue(index)
            self.situation_label.setText(
                f"Üretiliyor: {index} / {len(urls)} ({file_name})"
            )
            self.situation_label.setStyleSheet(
                "color: #2563eb; font-size: 11px; font-weight: bold;"
            )
            QApplication.processEvents()

        self.situation_label.setText(
            f"✓ Toplam {len(urls)} adet QR kod klasöre kaydedildi!"
        )
        self.situation_label.setStyleSheet(
            "color: #059669; font-size: 11px; font-weight: bold;"
        )


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = ModernQRStudio()
    window.show()
    sys.exit(app.exec_())