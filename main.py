import sys
import traceback
from PySide6.QtWidgets import (QApplication, QMainWindow, QMessageBox, 
                              QInputDialog, QLineEdit)
from PySide6.QtCore import Qt
from ui.main_window import Ui_MainWindow
from core.onvif_manager import OnvifManager
from core.stream_manager import StreamManager
from ui.camera_widget import CameraWidget
from PySide6.QtWidgets import QTextEdit, QDialog, QVBoxLayout, QPushButton

class ErrorDialog(QDialog):
    def __init__(self, title, message, parent=None):
        super().__init__(parent)
        self.setWindowTitle(title)
        self.setMinimumSize(600, 400)
        
        layout = QVBoxLayout()
        
        self.text_area = QTextEdit()
        self.text_area.setPlainText(message)
        self.text_area.setReadOnly(True)
        
        copy_btn = QPushButton("Copy to Clipboard")
        copy_btn.clicked.connect(self.copy_text)
        
        layout.addWidget(self.text_area)
        layout.addWidget(copy_btn)
        self.setLayout(layout)
    
    def copy_text(self):
        QApplication.clipboard().setText(self.text_area.toPlainText())

# Then replace show_error with:
def show_error(self, title, error):
    error_msg = f"{title}\n\n{error}\n\n{traceback.format_exc()}"
    logging.error(error_msg)
    dialog = ErrorDialog(title, error_msg, self)
    dialog.exec()

class CameraApp(QMainWindow):
    def __init__(self):
        try:
            super().__init__()
            self.ui = Ui_MainWindow()
            self.ui.setupUi(self)
            
            # Initialize managers
            self.onvif = OnvifManager()
            self.stream_managers = {}  # Track streams by camera IP
            
            # Setup camera widget
            self.camera_widget = CameraWidget()
            self.ui.cameraLayout.addWidget(self.camera_widget)
            
            # Connect signals
            self.ui.btnDiscover.clicked.connect(self.safe_discover_cameras)
            self.ui.btnConnect.clicked.connect(self.safe_connect_to_camera)
            
        except Exception as e:
            self.show_critical_error("Application initialization failed", e)
            sys.exit(1)

    def safe_discover_cameras(self):
        """Wrapper with error handling for discovery"""
        try:
            self._discover_cameras()
        except Exception as e:
            self.show_error("Camera Discovery Failed", e)

    def _discover_cameras(self):
        """Actual camera discovery implementation"""
        self.ui.cameraList.clear()
        devices = self.onvif.discover_cameras()
        
        if not devices:
            self.ui.statusbar.showMessage("No cameras found", 3000)
            return
            
        for device in devices:
            self.ui.cameraList.addItem(f"Camera @ {device['ip']}")
        self.ui.statusbar.showMessage(f"Found {len(devices)} cameras", 3000)

    def safe_connect_to_camera(self):
        """Wrapper with error handling for connection"""
        try:
            self._connect_to_camera()
        except Exception as e:
            self.show_error("Camera Connection Failed", e)

    def _connect_to_camera(self):
        """Actual camera connection implementation"""
        selected = self.ui.cameraList.currentItem()
        if not selected:
            raise ValueError("No camera selected")
            
        ip = selected.text().split("@")[-1].strip()
        creds = self._get_credentials(ip)
        if not creds:
            return
            
        # Connect via ONVIF
        camera = self.onvif.connect_camera(ip, creds['username'], creds['password'])
        if not camera:
            raise ConnectionError("Failed to connect to camera")
            
        # Setup stream
        stream_mgr = StreamManager()
        stream_mgr.frame_ready.connect(self.camera_widget.update_frame)
        stream_mgr.start_stream(camera['stream_uri'])
        
        # Store reference and update UI
        self.stream_managers[ip] = stream_mgr
        self.camera_widget.set_camera_name(f"Live: {ip}")
        self.ui.statusbar.showMessage(f"Streaming from {ip}", 3000)

    def _get_credentials(self, ip):
        """Get camera credentials via dialog"""
        username, ok1 = QInputDialog.getText(
            self, "Login", f"Username for {ip}:", 
            text="admin"
        )
        if not ok1:
            return None
            
        password, ok2 = QInputDialog.getText(
            self, "Login", "Password:", 
            echo=QLineEdit.Password,
            text="admin"
        )
        return {'username': username, 'password': password} if ok2 else None

    def show_error(self, title, error):
        """Show user-friendly error dialog"""
        QMessageBox.warning(
            self,
            title,
            f"{str(error)}\n\nTechnical details:\n{traceback.format_exc()}",
            QMessageBox.Ok
        )

    def show_critical_error(self, title, error):
        """Show critical error dialog and exit"""
        QMessageBox.critical(
            None,
            title,
            f"Fatal Error: {str(error)}\n\n{traceback.format_exc()}",
            QMessageBox.Ok
        )

if __name__ == "__main__":
    try:
        app = QApplication(sys.argv)
        window = CameraApp()
        window.show()
        sys.exit(app.exec())
    except Exception as e:
        QMessageBox.critical(
            None,
            "Fatal Application Error",
            f"The application crashed:\n\n{str(e)}\n\n{traceback.format_exc()}",
            QMessageBox.Ok
        )
        sys.exit(1)