from modules.web_enum import ejecutar_web_enum
from modules.web_fuzz import ejecutar_web_fuzz
from modules.nuclei_scan import ejecutar_nuclei

from modules.ssh_enum import ejecutar_ssh_enum
from modules.smb_enum import ejecutar_smb_enum
from modules.ftp_enum import ejecutar_ftp_enum

from modules.bruteforce import ejecutar_bruteforce_ssh
from modules.subdomain_enum import enumerar_subdominios


def analizar_servicios(estado):

    print("\n[+] Analizando superficie de ataque...\n")

    servicios = estado.get_services()

    target = estado.target

    if "." in target:
        enumerar_subdominios(target)

    for puerto, servicio in servicios.items():

        if servicio in ["http", "https"]:

            print(f"\n[!] Servicio web detectado en puerto {puerto}")

            ejecutar_web_enum(target)

            ejecutar_web_fuzz(target)

            ejecutar_nuclei(target)

        elif servicio == "ssh":

            print(f"\n[!] SSH detectado en puerto {puerto}")

            ejecutar_ssh_enum(target)

            opcion = input("¿Intentar fuerza bruta SSH? (s/n): ")

            if opcion.lower() == "s":

                ejecutar_bruteforce_ssh(target)

        elif servicio in ["microsoft-ds", "smb"]:

            print(f"\n[!] SMB detectado en puerto {puerto}")

            ejecutar_smb_enum(target)

        elif servicio == "ftp":

            print(f"\n[!] FTP detectado en puerto {puerto}")

            ejecutar_ftp_enum(target)

        else:

            print(f"[i] Servicio detectado: {servicio} en puerto {puerto}")
