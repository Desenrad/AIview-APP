import socket
import logging
from onvif import ONVIFCamera
logger = logging.getLogger(__name__)
from zeep.exceptions import Fault

class OnvifManager:
    def __init__(self):
        logger.debug("Initializing OnvifManager")
        # ... rest of code ...
    
    def discover_cameras(self, timeout=2):
        logger.info("Starting camera discovery")

class OnvifManager:
    def __init__(self):
        self.cameras = []
    
    def discover_cameras(self, timeout=2):
        """Find ONVIF cameras on local network"""
        self.cameras = []
        devices = []
        
        # Create discovery socket
        sock = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
        sock.setsockopt(socket.SOL_SOCKET, socket.SO_BROADCAST, 1)
        sock.settimeout(timeout)
        
        # Send discovery probe
        probe = (
            '<?xml version="1.0" encoding="UTF-8"?>'
            '<e:Envelope xmlns:e="http://www.w3.org/2003/05/soap-envelope"'
            ' xmlns:w="http://schemas.xmlsoap.org/ws/2004/08/addressing"'
            ' xmlns:d="http://schemas.xmlsoap.org/ws/2005/04/discovery">'
            '<e:Header><w:MessageID>uuid:{}</w:MessageID>'
            '<w:To e:mustUnderstand="true">urn:schemas-xmlsoap-org:ws:2005:04:discovery</w:To>'
            '<w:Action>http://schemas.xmlsoap.org/ws/2005/04/discovery/Probe</w:Action>'
            '</e:Header><e:Body><d:Probe/></e:Body></e:Envelope>'
        ).format("00000000-0000-0000-0000-000000000000")
        
        # Broadcast and listen for responses
        sock.sendto(probe.encode(), ('239.255.255.250', 3702))
        try:
            while True:
                data, addr = sock.recvfrom(4096)
                if b'ONVIF' in data:
                    devices.append({
                        'ip': addr[0],
                        'response': data.decode()
                    })
        except socket.timeout:
            pass
        finally:
            sock.close()
        
        return devices

    def connect_camera(self, ip, username, password):
        """Connect to ONVIF camera"""
        try:
            # Create ONVIF camera object
            cam = ONVIFCamera(
                ip, 
                80,  # Default ONVIF port
                username,
                password,
                no_cache=True
            )
            
            # Get media service for streams
            media_service = cam.create_media_service()
            profiles = media_service.GetProfiles()
            
            return {
                'device': cam,
                'profiles': profiles,
                'stream_uri': media_service.GetStreamUri({
                    'StreamSetup': {'Stream': 'RTP-Unicast', 'Transport': 'RTSP'},
                    'ProfileToken': profiles[0].token
                })
            }
        except Fault as e:
            print(f"Connection error: {e}")
            return None