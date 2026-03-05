import xml.etree.ElementTree as ET


def parse_nmap_xml(xml_data):

    puertos = []

    try:

        root = ET.fromstring(xml_data)

        for host in root.findall("host"):

            for port in host.findall(".//port"):

                estado = port.find("state").get("state")

                if estado != "open":
                    continue

                port_id = int(port.get("portid"))

                servicio = "desconocido"

                service_tag = port.find("service")

                if service_tag is not None:
                    servicio = service_tag.get("name")

                puertos.append({
                    "port": port_id,
                    "service": servicio
                })

        return puertos

    except Exception as e:

        print(f"[!] Error parseando XML: {e}")

        return []
