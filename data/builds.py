from models.cpu import find_cpu
from models.gpu import find_gpu
from models.ram import find_ram
from models.motherboard import find_motherboard
from models.storage import find_storage
from models.psu import find_psu
from models.case import find_case


class Build:
    def __init__(self, name, cpu, gpu, ram, motherboard, storage, psu, case, cooling, image):
        self.name = name
        self.cpu = cpu
        self.gpu = gpu
        self.ram = ram
        self.motherboard = motherboard
        self.storage = storage
        self.psu = psu
        self.case = case
        self.cooling = cooling
        self.image = image

    def is_valid(self):
        return all([
            self.cpu,
            self.gpu,
            self.ram,
            self.motherboard,
            self.storage,
            self.psu,
            self.case
        ])

    def get_total_price(self):
        if not self.is_valid():
            return 0

        parts = [
            self.cpu,
            self.gpu,
            self.ram,
            self.motherboard,
            self.storage,
            self.psu,
            self.case
        ]

        total = 0
        for part in parts:
            cheapest = part.get_cheapest()
            if cheapest:
                total += cheapest.get("price", 0)

        return total


# 📦 BUILDS

# 📦 BUILDS

builds = [

    Build(
        "Starter Build",
        find_cpu("Ryzen 5 5600"),
        find_gpu("GTX 1660 Super"),
        find_ram("16GB DDR4 3200MHz"),
        find_motherboard("B450"),
        find_storage("500GB SATA SSD"),
        find_psu("550W 80+ Bronze PSU"),
        find_case("Nexus Air"),
        "Stock Cooler",   # 🔥 MATCHES YOUR LIST
        "images/builds/starter.png"
    ),

    Build(
        "Gamer Build",
        find_cpu("Ryzen 5 7600"),
        find_gpu("RTX 4060"),
        find_ram("16GB DDR5 5600MHz"),
        find_motherboard("B650"),
        find_storage("1TB NVMe SSD"),
        find_psu("650W 80+ Bronze PSU"),
        find_case("Q300L"),
        "Air Cooler (Tower)",   # 🔥 better than stock
        "images/builds/gamer.png"
    ),

    Build(
        "Pro Build",
        find_cpu("Intel i5-13400F"),
        find_gpu("RTX 4070 SUPER"),
        find_ram("32GB DDR5 5600MHz"),
        find_motherboard("B760"),
        find_storage("1TB NVMe SSD"),
        find_psu("750W 80+ Gold PSU"),
        find_case("H510"),
        "240mm AIO Liquid Cooler",   # 🔥 mid-high cooling
        "images/builds/pro.png"
    ),

    Build(
        "Elite Build",
        find_cpu("Intel i7-14700K"),
        find_gpu("RTX 4080 SUPER"),
        find_ram("32GB DDR5 5600MHz"),
        find_motherboard("Z790"),
        find_storage("2TB NVMe SSD"),
        find_psu("850W 80+ Gold PSU"),
        find_case("Lancool 216"),
        "360mm AIO Liquid Cooler",   # 🔥 high-end cooling
        "images/builds/elite.png"
    )

]


def get_all_builds():
    return builds