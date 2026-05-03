from .component import Component


class Motherboard(Component):
    def __init__(self, name, socket, ddr, form_factor, stores, image=None):
        super().__init__(name, stores, image)  # 🔥 pass image
        self.socket = socket
        self.ddr = ddr
        self.form_factor = form_factor

    def get_info(self):
        return f"{self.name} | {self.socket} | {self.ddr} | {self.form_factor}"


# 📦 MOTHERBOARD DATABASE (WITH IMAGES)

motherboard_list = [

    Motherboard(
        "MSI B450 Tomahawk Max II",
        "AM4",
        "DDR4",
        "ATX",
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/msi-b450-tomahawk-max-ii-amd-motherboard", "price": 5750, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/msi-b450m-a-pro-max-ii-socket-am4-ddr4-motherboard", "price": 3161, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/gigabyte-b450m-ds3h-v2-am4-motherboard", "price": 3840, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/products/1024_47.jpg?v=1676878225"
    ),

    Motherboard(
        "ASUS Prime B550M-A WiFi II",
        "AM4",
        "DDR4",
        "Micro-ATX",
        [
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/asus-prime-b550m-a-wifi-ii-am4-motherboard", "price": 6170, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/msi-mag-b550m-pro-vdh-wifi-matx-am4-ddr4-gaming-motherboard", "price": 6322, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/gigabyte-b550m-ds3h-ac-am4-motherboard", "price": 5995, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/products/fwebp_7_fb1c2411-aaef-494e-b3fd-e1d3e8b69a00_800x.jpg?v=1676879506"
    ),

    Motherboard(
        "Gigabyte B650 Aorus Elite AX",
        "AM5",
        "DDR5",
        "ATX",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/gigabyte-b650-aorus-elite-ax-am5-ddr5-motherboard", "price": 14485, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/gigabyte-b650m-aorus-elite-ax-am5-motherboard", "price": 10750, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/msi-mag-b650-tomahawk-wifi-motherboard", "price": 13950, "trusted": True}
        ],
        "https://gameone.ph/media/catalog/product/mpiowebpcache/d378a0f20f83637cdb1392af8dc032a2/g/i/gigabyte-aorus-b650a-elite-ax-v2-am5-motherboard-cover1.webp"
    ),

    Motherboard(
        "MSI B760 Gaming Plus WiFi",
        "LGA1700",
        "DDR5",
        "ATX",
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/msi-b760-gaming-plus-wifi-ddr5-intel-motherboard", "price": 11195, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/asus-prime-b760m-k-d5-matx-lga-1700-motherboard", "price": 6980, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/gigabyte-b760m-ds3h-ax-ddr5-lga1700-motherboard", "price": 8450, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/1024_7_f75a1ef6-ec23-435f-adab-6ffb861822ea_800x.jpg?v=1745977093"
    ),

    Motherboard(
        "MSI Pro Z790-A MAX WiFi",
        "LGA1700",
        "DDR5",
        "ATX",
        [
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/msi-pro-z790-a-max-wifi-4-ddr5-lga-1700-motherboard", "price": 17240, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/asus-prime-z790-p-wifi-ddr5-lga1700-motherboard", "price": 15450, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/gigabyte-z790-ud-ac-lga1700-ddr5-motherboard", "price": 13995, "trusted": True}
        ],
        "https://m.media-amazon.com/images/I/81kOcjOhk9L.jpg"
    )

]


# 🔍 HELPERS

def get_all_motherboards():
    return motherboard_list


def find_motherboard(name):
    for mb in motherboard_list:
        if name.lower() in mb.name.lower():
            return mb
    return None