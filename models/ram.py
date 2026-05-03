from .component import Component


class RAM(Component):
    def __init__(self, name, size, ddr, speed, stores, image=None):
        super().__init__(name, stores, image)  # 🔥 pass image
        self.size = size
        self.ddr = ddr
        self.speed = speed

    def get_info(self):
        return f"{self.name} | {self.size} | {self.ddr} | {self.speed}"


# 📦 RAM DATABASE (WITH IMAGES)

ram_list = [

    RAM(
        "16GB DDR4 3200MHz",
        "16GB",
        "DDR4",
        "3200MHz",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/team-elite-vulcan-z-16gb-2x8-3200mhz-and-3600mhz-gray-ddr4-high-thermal-conductive-adhesive-memory", "price": 3228, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/g-skill-ripjaws-v-16gb-dual-ddr4-3200mhz-cl16-f4-3200c16d-16gvkb", "price": 3825, "trusted": True},
            {"store": "Shopee Mall (ITW)", "url": "https://shopee.ph/Kingston-Fury-Beast-16GB-2x8GB-DDR4-3200MHz-Desktop-Memory-i.89762129.1362675713", "price": 4099, "trusted": True}
        ],
        "https://ph-live-01.slatic.net/p/8d8ca73a9944349d0bf440e8d8a15949.jpg"
    ),

    RAM(
        "32GB DDR4 3200MHz",
        "32GB",
        "DDR4",
        "3200MHz",
        [
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/t-force-delta-rgb-32gb-16gbx2-ddr4-3200-cl16", "price": 5450, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/g-skill-trident-z-rgb-32gb-ddr4-3600mhz-memory", "price": 6350, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/kingston-fury-beast-32gb-3200mhz-ddr4-memory", "price": 5200, "trusted": True}
        ],
        "https://easypc.com.ph/cdn/shop/files/Kingston_Fury_Beast_KF432C16BB_32gb-a_2048x.png?v=1696399128  "
    ),

    RAM(
        "16GB DDR5 5600MHz",
        "16GB",
        "DDR5",
        "5600MHz",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/kingston-fury-beast-16gb-ddr5-5600mhz-memory", "price": 4800, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/kingston-fury-beast-16gb-ddr5-memory", "price": 4780, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/kingston-fury-beast-16gb-ddr5", "price": 5200, "trusted": True}
        ],
        "https://encrypted-tbn2.gstatic.com/shopping?q=tbn:ANd9GcSczWjCOj5jqv1me8VsjDSKN6WVJLSvRLSLAz5uF1rETMeDT5K4KdjjLeFUbm_XkhPfzOCtWaZXznQU0zOWVfjpng4TI5fNYM_Qfz-Bh8KF2EXApxFkAhRN"
    ),

    RAM(
        "32GB DDR5 5600MHz",
        "32GB",
        "DDR5",
        "5600MHz",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/kingston-fury-beast-32gb-ddr5-5600mhz", "price": 6000, "trusted": True},
            {"store": "BlueArm (Verified)", "url": "https://bluearm.com.ph/products/g-skill-trident-z5-rgb-32gb-2x16gb-ddr5-5600-white", "price": 7480, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/g-skill-flare-x5-32gb-ddr5-memory", "price": 8195, "trusted": True}
        ],
        "https://encrypted-tbn2.gstatic.com/shopping?q=tbn:ANd9GcSy4L9h4XNj27B_4Z0zxrsQkxuvFBnTwNeJWkTweXm0wTpArdzjbzLBdsqvolq7ZoZ1lfgNsF6LtHkqFH0d6RxQa9pXQEkQHyckA8h9_yH_7IQ-TL02tCsgvA"
    )

]


# 🔍 HELPERS

def get_all_ram():
    return ram_list


def find_ram(name):
    for ram in ram_list:
        if ram.name == name:
            return ram
    return None