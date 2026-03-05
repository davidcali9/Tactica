import subprocess


def run_nmap_scan(target):

    print("[+] Iniciando escaneo con Nmap...\n")

    command = [
        "nmap",
        "-sC",
        "-sV",
        "-oX",
        "-",
        target
    ]

    try:

        result = subprocess.run(
            command,
            capture_output=True,
            text=True
        )

        return result.stdout

    except Exception as e:

        print(f"[!] Error ejecutando Nmap: {e}")

        return None
