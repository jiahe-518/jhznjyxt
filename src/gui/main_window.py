"""GUI main window"""
import sys
from pathlib import Path
from PyQt5.QtWidgets import QApplication, QMainWindow, QWidget, QVBoxLayout
from PyQt5.QtCore import Qt

sys.path.insert(0, str(Path(__file__).parent.parent))

class IntelligentValidationSystem(QMainWindow):
    def __init__(self):
        super().__init__()
        self.init_ui()
    
    def init_ui(self):
        self.setWindowTitle("Intelligent Validation System")
        self.setGeometry(100, 100, 800, 600)
        widget = QWidget()
        self.setCentralWidget(widget)
        layout = QVBoxLayout(widget)
        label = QLabel("GUI Module Loaded Successfully")
        layout.addWidget(label)

def main():
    app = QApplication(sys.argv)
    window = IntelligentValidationSystem()
    window.show()
    sys.exit(app.exec_())

if __name__ == "__main__":
    main()
