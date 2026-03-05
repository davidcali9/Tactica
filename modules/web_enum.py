import subprocess


def ejecutar_web_enum(target):

    print("\n[+] Iniciando enumeración web\n")

    try:

        subprocess.run(["whatweb", target])

    except:

        print("[!] WhatWeb no está instalado")

    try:

        subprocess.run(["nikto", "-h", target])

    except:

        print("[!] Nikto no está instalado")
