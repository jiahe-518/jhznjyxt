"""GUI main window"""
import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout, QLabel
from PyQt5.QtCore import Qt
from PyQt5.QtGui import QFont

sys.path.insert(0, str(Path(__file__).parent.parent))

class IntelligentValidationSystem(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
        self.setup_system()
    
    def init_ui(self):
        self.setWindowTitle("Intelligent Validation System")
        self.setGeometry(100, 100, 900, 700)
        widget = QWidget()
        self.setCentralWidget(widget)
        layout = QVBoxLayout(widget)
        
        title = QLabel("Intelligent Validation System")
        title.setFont(QFont("Arial", 20, QFont.Bold))
        title.setAlignment(Qt.AlignCenter)
        layout.addWidget(title)
        
        desc = QLabel("Property Certificate OCR + Pre-Evaluation Report Analysis")
        desc.setFont(QFont("Arial", 12))
        desc.setAlignment(Qt.AlignCenter)
        layout.addWidget(desc)
        
        self.status_label = QLabel("System initializing...")
        status_font = QFont("Arial", 10)
        status_font.setItalic(True)
        self.status_label.setFont(status_font)
        self.status_label.setAlignment(Qt.AlignCenter)
        layout.addWidget(self.status_label)
        
        layout.addStretch()
    
    def setup_system(self):
        self.status_label.setText("System Ready - Install Tesseract OCR for full functionality")

def main():
    app = QApplication(sys.argv)
    app.setStyle("Fusion")
    window = IntelligentValidationSystem()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
