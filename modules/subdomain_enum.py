import subprocess


def enumerar_subdominios(dominio):

    print("\n[+] Enumerando subdominios\n")

    try:

        subprocess.run([
            "subfinder",
            "-d",
            dominio
        ])

    except:

        print("[!] subfinder no está instalado")
