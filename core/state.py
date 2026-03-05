class PentestState:

    def __init__(self, target):

        self.target = target

        self.open_ports = []
        self.services = {}

        self.modules_executed = []
        self.findings = []

    def add_port(self, port, service=None):

        if port not in self.open_ports:
            self.open_ports.append(port)

        if service:
            self.services[port] = service

    def get_ports(self):
        return self.open_ports

    def get_services(self):
        return self.services

    def mark_module(self, module):

        if module not in self.modules_executed:
            self.modules_executed.append(module)

    def add_finding(self, finding):

        self.findings.append(finding)

    def summary(self):

        return {
            "objetivo": self.target,
            "puertos": self.open_ports,
            "servicios": self.services,
            "modulos_ejecutados": self.modules_executed,
            "hallazgos": self.findings
        }
