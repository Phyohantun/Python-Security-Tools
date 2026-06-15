import socket
import random


def scan_port(ip,port):
    try:
        s = socket.socket(socket.AF_INET,socket.SOCK_STREAM)

        s.settimeout(1.0)

        result = s.connect_ex((ip,port))

        if result == 0:
            print(f"port number {port} is open")
        s.close()

    except:
        pass

target_ip = input("Please input the ip of the target: ")

port_list = list(range(1,100))

random.shuffle(port_list)

for port in port_list:
    scan_port(target_ip,port)

print("Scanned successfully")
