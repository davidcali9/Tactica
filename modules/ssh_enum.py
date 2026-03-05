import subprocess


def ejecutar_ssh_enum(target):

    print("\n[+] Analizando servicio SSH\n")

    try:

        subprocess.run(["ssh-audit", target])

    except:

        print("[!] ssh-audit no está instalado")
