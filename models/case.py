from .component import Component


class Case(Component):
    def __init__(self, name, form_factor_support, stores, image=None):
        super().__init__(name, stores, image)  # 🔥 pass image
        self.form_factor_support = form_factor_support  # list (ATX, Micro-ATX, etc.)

    def get_info(self):
        return f"{self.name} | Supports: {', '.join(self.form_factor_support)}"


# 📦 CASE DATABASE (WITH IMAGES)

case_list = [

    Case(
        "Tecware Nexus Air M2",
        ["ATX", "Micro-ATX", "Mini-ITX"],
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/tecware-nexus-air-m2", "price": 2100, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/tecware-nexus-air-m2", "price": 2250, "trusted": True},
            {"store": "Shopee Mall", "url": "https://shopee.ph/", "price": 2300, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/files/fbbfdbfd.jpg?v=1725001921"
    ),

    Case(
        "Cooler Master Q300L",
        ["Micro-ATX", "Mini-ITX"],
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/cooler-master-q300l", "price": 2800, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/cooler-master-q300l", "price": 2950, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/cooler-master-q300l", "price": 3100, "trusted": True}
        ],
        "https://bermorzone.com.ph/wp-content/uploads/2019/08/71wQRkRxzLL._SL1200_-1.jpg"
    ),

    Case(
        "NZXT H510",
        ["ATX", "Micro-ATX", "Mini-ITX"],
        [
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/nzxt-h510", "price": 4200, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/nzxt-h510", "price": 4500, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/nzxt-h510", "price": 4700, "trusted": True}
        ],
        "https://ecommerce.datablitz.com.ph/cdn/shop/products/1632172824-h510flowblack-2_800x.jpg?v=1676878463"
    ),

    Case(
        "Lian Li Lancool 216",
        ["ATX", "Micro-ATX", "Mini-ITX"],
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/lian-li-lancool-216", "price": 5200, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/lian-li-lancool-216", "price": 5400, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/lian-li-lancool-216", "price": 5600, "trusted": True}
        ],
        "https://lian-li.com/wp-content/uploads/2022/11/216_1031-025.jpg"
    )

]


# 🔍 HELPERS

def get_all_cases():
    return case_list


def find_case(name):
    for case in case_list:
        if name.lower() in case.name.lower():
            return case
    return None