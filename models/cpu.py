from .component import Component


class CPU(Component):
    def __init__(self, name, socket, cores, threads, stores, image=None):
        super().__init__(name, stores, image)  # 🔥 pass image to base class
        self.socket = socket
        self.cores = cores
        self.threads = threads

    def get_info(self):
        return f"{self.name} | {self.socket} | {self.cores}C/{self.threads}T"


# 📦 CPU DATABASE

cpu_list = [

    CPU(
        "Ryzen 5 5600",
        "AM4",
        6,
        12,
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/amd-ryzen-5-5600-processor-tray", "price": 6650, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/amd-ryzen-5-5600-processor-4-40ghz-6-core-tray", "price": 7400, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/amd-ryzen-5-5600-processor-socket-am4", "price": 7200, "trusted": True}
        ],
        "https://m.media-amazon.com/images/I/61vGQNUEsGL._AC_SL1500_.jpg"
    ),

    CPU(
        "Ryzen 5 3600",
        "AM4",
        6,
        12,
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/amd-ryzen-5-3600-processor", "price": 6000, "trusted": True},
            {"store": "Lazada Mall", "url": "https://www.lazada.com.ph/", "price": 6200, "trusted": True},
            {"store": "Shopee Mall", "url": "https://shopee.ph/", "price": 6500, "trusted": True}
        ],
        "https://media.rueducommerce.fr/rd/products/544/5441f83acf158d02014c414a754ac1269ce9abaa.png"
    ),

    CPU(
        "Ryzen 5 7600",
        "AM5",
        6,
        12,
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/amd-ryzen-5-7600-processor", "price": 13000, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/amd-ryzen-5-7600-processor", "price": 12900, "trusted": True},
            {"store": "Shopee Mall", "url": "https://shopee.ph/", "price": 13200, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/tnfhmgh_800x.jpg?v=1769647306"
    ),

    CPU(
        "Ryzen 7 7800X3D",
        "AM5",
        8,
        16,
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/amd-ryzen-7-7800x3d-processor", "price": 27000, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/amd-ryzen-7-7800x3d-processor", "price": 28500, "trusted": True},
            {"store": "Shopee Mall", "url": "https://shopee.ph/", "price": 27500, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/fhgnfhm_1024x.jpg?v=1769647016"
    ),

    CPU(
        "Intel i3-12100F",
        "LGA1700",
        4,
        8,
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/intel-core-i3-12100", "price": 6000, "trusted": True},
            {"store": "Lazada Mall", "url": "https://www.lazada.com.ph/", "price": 6200, "trusted": True},
            {"store": "Shopee Mall", "url": "https://shopee.ph/", "price": 6300, "trusted": True}
        ],
        "https://www.makotekcomputers.com/cdn/shop/files/INTEL-CORE-I3-12100F-4-CORES-4-P-CORES-0-E-CORES-8-THREADS-12MB-CACHE-4_30-GHZ-LGA-1700-BOX-TYPE-12-MONTHS-WARRANTY-DESKTOP-PROCESSOR.jpg?v=1715126558&width=535https://m.media-amazon.com/images/I/61+ZzFJm2bL._AC_SL1500_.jpg"
    ),

    CPU(
        "Intel i5-13400F",
        "LGA1700",
        10,
        16,
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/intel-core-i5-13400f-processor", "price": 11000, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/intel-core-i5-13400f-processor", "price": 11300, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/intel-core-i5-13400f", "price": 11400, "trusted": True}
        ],
        "https://media.arvutitark.ee/SJzGnBgVYfno8VinBdcutpczmEM=/trim/fit-in/800x800/filters:format(webp)/https%3A%2F%2Fcms.arvutitark.ee%2Fstorage%2Fmedia-hub-olev%2F2023%2F10%2F473522%2Fhpit-789_hpit_789_01.jpg"
    ),

    CPU(
        "Intel i7-14700K",
        "LGA1700",
        20,
        28,
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/intel-core-i7-14700k-processor", "price": 24700, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/intel-core-i7-14700k-processor", "price": 24900, "trusted": True},
            {"store": "Shopee Mall", "url": "https://shopee.ph/", "price": 26000, "trusted": True}
        ],
        "https://shop.villman.com/cdn/shop/files/S1_e9a8628b-5271-4f1c-a528-f494916cc234_800x.jpg?v=1715074096"
    )

]


# 🔍 HELPERS

def get_all_cpus():
    return cpu_list


def get_cpu_by_socket(socket):
    return [cpu for cpu in cpu_list if cpu.socket == socket]


def find_cpu(name):
    for cpu in cpu_list:
        if cpu.name == name:
            return cpu
    return None