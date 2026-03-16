import socket

def scan_port(target, port,settimeout=1):
    try:
        sock = socket.socket()
        sock.settimeout(settimeout)
        result = sock.connect_ex((target, port))
        sock.close()

        if result == 0:
            return True
        else:
            return False
    except:
        return False