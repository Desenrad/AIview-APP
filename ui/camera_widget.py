from PySide6.QtWidgets import QFrame, QLabel, QVBoxLayout
from PySide6.QtGui import QImage, QPixmap, QColor
from PySide6.QtCore import Qt, Signal
import logging
logger = logging.getLogger(__name__)

class CameraWidget(QFrame):
    def __init__(self, parent=None):
        logger.debug("Initializing CameraWidget")

class CameraWidget(QFrame):
    connection_status = Signal(str)
    
    def __init__(self, parent=None):
        super().__init__(parent)
        self._connected = False
        self.setup_ui()
        
    def setup_ui(self):
        self.setFrameStyle(QFrame.StyledPanel | QFrame.Raised)
        self.setStyleSheet("""
            background-color: #f0f0f0;
            border-radius: 8px;
        """)
        
        self.layout = QVBoxLayout(self)
        self.layout.setContentsMargins(0, 0, 0, 0)
        
        # Header with connection indicator
        self.header = QLabel("No Camera Connected")
        self.header.setStyleSheet("""
            QLabel {
                background-color: #e0e0e0;
                padding: 8px;
                font-weight: bold;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
            }
        """)
        self.layout.addWidget(self.header)
        
        # Video area with connection status overlay
        self.video_container = QFrame()
        self.video_container.setStyleSheet("background-color: black;")
        self.video_layout = QVBoxLayout(self.video_container)
        self.video_layout.setContentsMargins(0, 0, 0, 0)
        
        self.video_label = QLabel()
        self.video_label.setAlignment(Qt.AlignCenter)
        self.video_layout.addWidget(self.video_label)
        
        self.status_overlay = QLabel("Disconnected")
        self.status_overlay.setAlignment(Qt.AlignCenter)
        self.status_overlay.setStyleSheet("""
            QLabel {
                color: white;
                font-size: 24px;
                background-color: rgba(0, 0, 0, 150);
                padding: 20px;
            }
        """)
        self.video_layout.addWidget(self.status_overlay)
        
        self.layout.addWidget(self.video_container, 1)
        
        # Status bar
        self.status_bar = QLabel("Ready to connect")
        self.status_bar.setStyleSheet("""
            QLabel {
                background-color: #e0e0e0;
                padding: 4px;
                border-bottom-left-radius: 8px;
                border-bottom-right-radius: 8px;
            }
        """)
        self.layout.addWidget(self.status_bar)

    def update_frame(self, frame):
        try:
            if not self._connected:
                self._connected = True
                self.status_overlay.hide()
                self.header.setStyleSheet("""
                    QLabel {
                        background-color: #4CAF50;
                        color: white;
                        padding: 8px;
                        font-weight: bold;
                        border-top-left-radius: 8px;
                        border-top-right-radius: 8px;
                    }
                """)
            
            h, w, ch = frame.shape
            bytes_per_line = ch * w
            q_img = QImage(
                frame.data, w, h, bytes_per_line, 
                QImage.Format_RGB888
            )
            self.video_label.setPixmap(
                QPixmap.fromImage(q_img).scaled(
                    self.video_label.size(),
                    Qt.KeepAspectRatio,
                    Qt.SmoothTransformation
                )
            )
            self.status_bar.setText("Streaming")
            
        except Exception as e:
            self.handle_error(f"Frame processing error: {str(e)}")

    def handle_error(self, message):
        self._connected = False
        self.status_overlay.setText(message)
        self.status_overlay.show()
        self.header.setStyleSheet("""
            QLabel {
                background-color: #F44336;
                color: white;
                padding: 8px;
                font-weight: bold;
                border-top-left-radius: 8px;
                border-top-right-radius: 8px;
            }
        """)
        self.status_bar.setText(message)
        self.connection_status.emit(message)

    def set_camera_name(self, name):
        self.header.setText(name)