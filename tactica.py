import argparse

from core.state import PentestState
from core.scanner import run_nmap_scan
from core.parser import parse_nmap_xml
from core.decision_engine import analizar_servicios

from utils.output import banner


def main():

    parser = argparse.ArgumentParser(
        description="Tactica - Framework de Pentesting Basado en Decisiones"
    )

    parser.add_argument(
        "-t",
        "--target",
        required=True,
        help="IP o dominio objetivo"
    )

    args = parser.parse_args()

    banner()

    print(f"[+] Objetivo seleccionado: {args.target}\n")

    estado = PentestState(args.target)

    # Escaneo inicial
    xml_data = run_nmap_scan(args.target)

    if not xml_data:
        print("[!] Error durante el escaneo")
        return

    resultados = parse_nmap_xml(xml_data)

    print("\n[+] Puertos abiertos detectados:\n")

    for entrada in resultados:

        puerto = entrada["port"]
        servicio = entrada["service"]

        print(f"  - {puerto}/tcp -> {servicio}")

        estado.add_port(puerto, servicio)

    print("\n[+] Resumen del escaneo\n")

    print(estado.summary())

    # Motor de decisiones
    analizar_servicios(estado)


if __name__ == "__main__":
    main()
