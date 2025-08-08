import cv2
import threading
import time
import logging
from PySide6.QtCore import QObject, Signal, Slot

logger = logging.getLogger(__name__)

class StreamManager(QObject):
    frame_ready = Signal(object)
    error_occurred = Signal(str)
    status_update = Signal(str)

    def __init__(self):
        super().__init__()
        self.capture = None
        self._running = False
        self._thread = None
        self._retry_count = 0
        self.max_retries = 3

    @Slot()
    def start_stream(self, rtsp_url):
        """Start RTSP stream with Foscam-specific fixes"""
        # Fix common Foscam URL issues
        rtsp_url = self._fix_foscam_url(rtsp_url)
        logger.info(f"Starting stream: {rtsp_url}")
        
        # Start the stream
        self.stop_stream()
        self._running = True
        self._thread = threading.Thread(
            target=self._stream_worker,
            args=(rtsp_url,),
            daemon=True
        )
        self._thread.start()
        self.status_update.emit("Connecting to stream...")
    
    def _fix_foscam_url(self, url):
        """Apply Foscam-specific URL fixes"""
        # Fix ampersand encoding
        url = url.replace("&amp;", "&")
        
        # Add credentials if missing
        if "@" not in url and "://" in url:
            parts = url.split("://")
            # Use placeholder credentials that will be replaced
            return f"{parts[0]}://username:password@{parts[1]}"
        
        # Add TCP transport for Foscam
        if "foscam" in url.lower() or "livestream" in url:
            if "?" not in url:
                url += "?tcp"
            elif "tcp" not in url:
                url += "&tcp"
        
        return url
    
    def _stream_worker(self, rtsp_url):
        """Worker thread for video capture"""
        # Foscam often needs TCP transport
        if "foscam" in rtsp_url.lower() or "livestream" in rtsp_url:
            if "?" not in rtsp_url:
                rtsp_url += "?tcp"
            elif "tcp" not in rtsp_url:
                rtsp_url += "&tcp"
        
        logger.debug(f"Stream worker started: {rtsp_url}")
        
        while self._running and self._retry_count < self.max_retries:
            try:
                self.status_update.emit(f"Attempting connection (try {self._retry_count + 1})")
                
                # Use FFmpeg backend for better compatibility
                self.capture = cv2.VideoCapture(rtsp_url, cv2.CAP_FFMPEG)
                
                if not self.capture.isOpened():
                    raise RuntimeError(f"Failed to open stream: {rtsp_url}")
                
                self.status_update.emit("Stream connected")
                self._retry_count = 0
                
                while self._running:
                    ret, frame = self.capture.read()
                    if not ret:
                        self.error_occurred.emit("Stream disconnected")
                        break
                    
                    # Convert to RGB (OpenCV uses BGR)
                    frame_rgb = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
                    self.frame_ready.emit(frame_rgb)
                    
                    # Maintain frame rate
                    time.sleep(0.03)  # ~30 FPS
                    
            except Exception as e:
                error_msg = f"Stream error: {str(e)}"
                logger.error(error_msg)
                self.error_occurred.emit(error_msg)
                self._retry_count += 1
                if self._retry_count < self.max_retries:
                    logger.info(f"Retrying in 2 seconds (attempt {self._retry_count+1}/{self.max_retries})")
                    time.sleep(2)  # Wait before retry
            finally:
                if self.capture:
                    self.capture.release()
                    self.capture = None

        if self._retry_count >= self.max_retries:
            error_msg = f"Max retries ({self.max_retries}) exceeded"
            logger.error(error_msg)
            self.error_occurred.emit(error_msg)

    def stop_stream(self):
        """Stop running stream"""
        self._running = False
        if self._thread and self._thread.is_alive():
            self._thread.join(timeout=2.0)
        self._thread = None
        logger.info("Stream stopped")