# debug.py
import sys
import traceback
import logging
from PySide6.QtWidgets import QApplication, QMessageBox

def main():
    # Configure logging
    logging.basicConfig(
        filename='app_debug.log',
        level=logging.DEBUG,
        format='%(asctime)s - %(levelname)s - %(message)s'
    )
    
    try:
        logging.info("Starting application")
        from main import CameraApp
        
        app = QApplication(sys.argv)
        window = CameraApp()
        window.show()
        logging.info("Application started successfully")
        return app.exec()
        
    except Exception as e:
        error_msg = f"CRITICAL ERROR: {str(e)}\n\n{traceback.format_exc()}"
        logging.critical(error_msg)
        
        # Show error even if Qt might not be fully initialized
        try:
            QMessageBox.critical(
                None,
                "Fatal Error",
                f"Application failed to start:\n\n{error_msg}",
                QMessageBox.Ok
            )
        except:
            print(error_msg)
        
        return 1

if __name__ == "__main__":
    sys.exit(main())