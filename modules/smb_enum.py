import subprocess


def ejecutar_smb_enum(target):

    print("\n[+] Enumerando SMB\n")

    try:

        subprocess.run(["enum4linux", "-a", target])

    except:

        print("[!] enum4linux no está instalado")
