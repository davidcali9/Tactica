import subprocess


def ejecutar_web_fuzz(target):

    print("\n[+] Iniciando fuzzing de directorios web\n")

    try:

        subprocess.run([
            "ffuf",
            "-u",
            f"http://{target}/FUZZ",
            "-w",
            "/usr/share/wordlists/dirb/common.txt"
        ])

    except:

        print("[!] ffuf no está instalado")
