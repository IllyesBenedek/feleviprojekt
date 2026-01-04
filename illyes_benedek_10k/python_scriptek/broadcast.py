import ipaddress

def calculate_broadcast_address(network_address):
    """
    Kiszámolja a hálózat broadcast címét
    
    Args:
        network_address: Hálózati cím CIDR formátumban (pl: '192.168.1.0/24')
    
    Returns:
        Broadcast cím string formátumban
    """
    try:
        # Hálózati cím létrehozása
        network = ipaddress.ip_network(network_address, strict=False)
        
        # Broadcast cím kinyerése
        broadcast_address = str(network.broadcast_address)
        
        print(f"Hálózati cím: {network_address}")
        print(f"Network cím: {network.network_address}")
        print(f"Broadcast cím: {broadcast_address}")
        print(f"Alhálózat maszk: {network.netmask}")
        print(f"Használható címek száma: {network.num_addresses - 2}")
        
        return broadcast_address
        
    except ValueError as e:
        print(f"Hibás címformátum: {e}")
        return None

def calculate_broadcast_manual(ip_with_mask):
    """
    Manuális broadcast számítás bitműveletekkel
    """
    try:
        # Cím és maszk szétválasztása
        if '/' in ip_with_mask:
            ip_str, mask_str = ip_with_mask.split('/')
            mask = int(mask_str)
        else:
            # Ha nincs maszk megadva, feltételezzük /24-et
            ip_str = ip_with_mask
            mask = 24
        
        # IP cím átalakítása egészekké
        ip_parts = list(map(int, ip_str.split('.')))
        ip_int = (ip_parts[0] << 24) | (ip_parts[1] << 16) | (ip_parts[2] << 8) | ip_parts[3]
        
        # Hálózati maszk számítása
        network_mask = (0xFFFFFFFF << (32 - mask)) & 0xFFFFFFFF
        
        # Broadcast cím számítása
        broadcast_int = ip_int | (~network_mask & 0xFFFFFFFF)
        
        # Visszaalakítás stringgé
        broadcast_parts = [
            (broadcast_int >> 24) & 0xFF,
            (broadcast_int >> 16) & 0xFF,
            (broadcast_int >> 8) & 0xFF,
            broadcast_int & 0xFF
        ]
        
        broadcast_address = '.'.join(map(str, broadcast_parts))
        
        print(f"\nManuális számítás:")
        print(f"IP cím: {ip_str}")
        print(f"Maszk: /{mask}")
        print(f"Broadcast cím: {broadcast_address}")
        
        return broadcast_address
        
    except Exception as e:
        print(f"Hiba a manuális számításban: {e}")
        return None

# Példa használat
if __name__ == "__main__":
    # Teszt címek
    test_addresses = [
        "192.168.1.0/24",
        "10.0.0.0/8",
        "172.16.0.0/16",
        "192.168.10.64/26"
    ]
    
    print("Broadcast cím számítás\n" + "="*40)
    
    for address in test_addresses:
        print(f"\n{'='*40}")
        calculate_broadcast_address(address)
    
    # Manuális számítás példa
    print(f"\n{'='*40}")
    calculate_broadcast_manual("192.168.1.0/24")