import subprocess


def ejecutar_nuclei(target):

    print("\n[+] Buscando vulnerabilidades con Nuclei\n")

    try:

        subprocess.run([
            "nuclei",
            "-u",
            target
        ])

    except:

        print("[!] nuclei no está instalado")
