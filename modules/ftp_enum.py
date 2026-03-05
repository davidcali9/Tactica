import subprocess


def ejecutar_ftp_enum(target):

    print("\n[+] Analizando FTP\n")

    try:

        subprocess.run(["nmap", "-p21", "--script", "ftp-anon", target])

    except:

        print("[!] Error ejecutando script FTP")
