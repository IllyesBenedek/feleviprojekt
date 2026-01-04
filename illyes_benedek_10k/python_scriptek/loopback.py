import subprocess
import socket
import time
import platform

def create_loopback_interface():
    """Létrehoz egy pingelhető loopback interfészt"""
    try:
        # Windows esetén
        if platform.system() == "Windows":
            # Loopback interfész hozzáadása
            subprocess.run(["netsh", "interface", "ipv4", "add", "address", 
                          "Loopback", "127.0.0.2", "255.0.0.0"], check=True)
            
            print("Loopback interfész létrehozva: 127.0.0.2")
            
            # Tesztelés
            test_loopback("127.0.0.2")
        
        # Linux esetén
        elif platform.system() == "Linux":
            subprocess.run(["sudo", "ip", "addr", "add", "127.0.0.2/8", 
                          "dev", "lo"], check=True)
            
            print("Loopback interfész létrehozva: 127.0.0.2")
            
            # Tesztelés
            test_loopback("127.0.0.2")
            
    except subprocess.CalledProcessError as e:
        print(f"Hiba történt: {e}")
    except Exception as e:
        print(f"Váratlan hiba: {e}")

def test_loopback(ip_address):
    """Ping teszt a loopback interfészre"""
    try:
        # Socket teszt
        with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
            s.settimeout(2)
            try:
                s.bind((ip_address, 0))
                print(f"{ip_address} cím sikeresen bind-olva")
            except socket.error as e:
                print(f"Bind hiba: {e}")
        
        # Ping teszt (platformfüggő)
        if platform.system() == "Windows":
            result = subprocess.run(["ping", "-n", "2", ip_address], 
                                  capture_output=True, text=True)
        else:
            result = subprocess.run(["ping", "-c", "2", ip_address], 
                                  capture_output=True, text=True)
        
        if result.returncode == 0:
            print(f"Ping sikeres {ip_address} címre")
            print("Az interfész válaszol a ping kérésekre.")
        else:
            print(f"Ping sikertelen {ip_address} címre")
            
    except Exception as e:
        print(f"Tesztelési hiba: {e}")

if __name__ == "__main__":
    create_loopback_interface()