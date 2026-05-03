from .component import Component


class Storage(Component):
    def __init__(self, name, type, capacity, interface, stores, image=None):
        super().__init__(name, stores, image)  # 🔥 pass image
        self.type = type            # SSD / HDD
        self.capacity = capacity    # e.g. 1TB
        self.interface = interface  # SATA / NVMe

    def get_info(self):
        return f"{self.name} | {self.type} | {self.capacity} | {self.interface}"


# 📦 STORAGE DATABASE (WITH IMAGES)

storage_list = [

    Storage(
        "500GB SATA SSD",
        "SSD",
        "500GB",
        "SATA",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/search?q=500GB+SATA+SSD", "price": 3150, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/search?q=500GB+SATA+SSD", "price": 3320, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/search?q=500GB+SATA+SSD", "price": 3350, "trusted": True}
        ],
        "https://www.itech.ph/wp-content/uploads/2025/10/wd-green-500gb-2-5-sata-ssd-_wds500g5g0a-00cpt0_-1-2.jpg"
    ),

    Storage(
        "1TB SATA SSD",
        "SSD",
        "1TB",
        "SATA",
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/search?q=1TB+SATA+SSD", "price": 5550, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/search?q=1TB+SATA+SSD", "price": 5850, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/search?q=1TB+SATA+SSD", "price": 5700, "trusted": True}
        ],
        "https://ph.element14.com/productimages/large/en_GB/CS35564-502.jpg"
    ),

    Storage(
        "1TB NVMe SSD",
        "SSD",
        "1TB",
        "NVMe",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/search?q=1TB+NVMe+SSD", "price": 4535, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/search?q=1TB+NVMe+SSD", "price": 4850, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/search?q=1TB+NVMe+SSD", "price": 4790, "trusted": True}
        ],
        "https://easypc.com.ph/cdn/shop/files/KingstonNV31TBPCIe4.0M.2NVMESolidStateDrive_2_2048x.png?v=1732689334"
    ),

    Storage(
        "2TB NVMe SSD",
        "SSD",
        "2TB",
        "NVMe",
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/search?q=2TB+NVMe+SSD", "price": 12595, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/search?q=2TB+NVMe+SSD", "price": 12850, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/search?q=2TB+NVMe+SSD", "price": 12700, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/DSACXFD_1024x.jpg?v=1705735991"
    )

]


# 🔍 HELPERS

def get_all_storage():
    return storage_list


def find_storage(name):
    for storage in storage_list:
        if name.lower() in storage.name.lower():
            return storage
    return None