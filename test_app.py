# test_app.py
import sys
from PySide6.QtWidgets import QApplication, QLabel, QWidget, QVBoxLayout

def test_gui():
    app = QApplication(sys.argv)
    
    window = QWidget()
    window.setWindowTitle("PySide6 Test")
    layout = QVBoxLayout()
    
    label = QLabel("PySide6 is working correctly!")
    layout.addWidget(label)
    
    window.setLayout(layout)
    window.show()
    
    return app.exec()

if __name__ == "__main__":
    sys.exit(test_gui())