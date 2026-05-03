from .component import Component


class PSU(Component):
    def __init__(self, name, wattage, rating, stores, image=None):
        super().__init__(name, stores, image)  # 🔥 pass image
        self.wattage = wattage
        self.rating = rating

    def get_info(self):
        return f"{self.name} | {self.wattage} | {self.rating}"


# 📦 PSU DATABASE (WITH IMAGES)

psu_list = [

    PSU(
        "550W 80+ Bronze PSU",
        "550W",
        "80+ Bronze",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/msi-mag-a550bn-550watts-80-non-modular-power-supply-bronze", "price": 2862, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/deepcool-pl550d-550w-80-bronze-native-atx-3-0-direct-power-supply", "price": 2750, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/fsp-hv-pro-550-80-bronze-550w-power-supply-fsp550-51aac", "price": 2540, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/etyumretu_1024x.jpg?v=1744160365"
    ),

    PSU(
        "650W 80+ Bronze PSU",
        "650W",
        "80+ Bronze",
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/msi-mag-a650bn-650w-80-bronze-non-modular-power-supply", "price": 2950, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/corsair-cx650-650-watts-80-plus-bronze-power-supply", "price": 3185, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/asus-prime-650w-80-bronze-power-supply-prime-650b-black", "price": 3395, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/1024_10_11f67050-7576-4a10-a8dd-4305da0d0faa.jpg?v=1708154443"
    ),

    PSU(
        "750W 80+ Gold PSU",
        "750W",
        "80+ Gold",
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/asus-prime-750w-80-gold-power-supply", "price": 5995, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/seasonic-core-gx-750-gold-v2-750w-atx3-0-80-fully-modular-psu-srp-cgx751-a5a32sf", "price": 5580, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/gigabyte-p750gm-750w-80-plus-gold-certified-fully-modular-power-supply", "price": 5195, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/products/fwebp_43_9cc2c720-2252-418d-88c9-fc3c59318dfd_800x.jpg?v=1759744201"
    ),

    PSU(
        "850W 80+ Gold PSU",
        "850W",
        "80+ Gold",
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/asus-prime-850w-80-gold-power-supply", "price": 7350, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/phanteks-ampgh-850-gold-atx3-1-pcie-5-1-full-modular-white-power-supply-ph-p850gh-wt01", "price": 6055, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/msi-mag-a850gl-pcie5-850w-80-gold-full-modular-psu", "price": 6175, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/fwebp_46_71f2b50e-f53e-4196-b862-8196b9b5dc3a_1024x.jpg?v=1709541830"
    )

]


# 🔍 HELPERS

def get_all_psu():
    return psu_list


def find_psu(name):
    for psu in psu_list:
        if name.lower() in psu.name.lower():
            return psu
    return None