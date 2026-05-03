from .component import Component


class GPU(Component):
    def __init__(self, name, vram, brand, stores, image=None):
        super().__init__(name, stores, image)  # 🔥 pass image
        self.vram = vram
        self.brand = brand

    def get_info(self):
        return f"{self.name} | {self.vram} | {self.brand}"


# 📦 GPU DATABASE (VERIFIED COMPONENT IMAGES)

gpu_list = [
    GPU(
        "GTX 1660 Super",
        "6GB",
        "NVIDIA",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/msi-gtx-1660-super-ventus-xs-oc-videocard-6gb-192bit-gddr6", "price": 13299, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/msi-gtx-1660-super-ventus-xs-oc-graphics-card", "price": 13950, "trusted": True},
            {"store": "Shopee Mall (ITW)", "url": "https://shopee.ph/MSI-GTX-1660-SUPER-VENTUS-XS-OC-6GB-GDDR6-Graphics-Card-i.89762129.5638129034", "price": 14250, "trusted": True}
        ],
        "https://tpucdn.com/gpu-specs/images/b/7413-front.jpg"
    ),

    GPU(
        "RTX 3060",
        "12GB",
        "NVIDIA",
        [
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/msi-rtx-3060-ventus-2x-oc-12gb-graphics-card", "price": 17950, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/gigabyte-geforce-rtx-3060-gaming-oc-12g-v2-gddr6-graphics-card", "price": 18895, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/galax-rtx-3060-1-click-oc-12gb-192bit-gddr6-videocard", "price": 19000, "trusted": True}
        ],
        "https://tpucdn.com/gpu-specs/images/b/8844-front.jpg"
    ),

    GPU(
        "RTX 4060",
        "8GB",
        "NVIDIA",
        [
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/gigabyte-rtx-4060-windforce-oc-8gb-graphics-card", "price": 19950, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/galax-rtx-4060-8gb-1-click-oc-2x-v2-dual-fan-46nsl8md9nxv-128-bit-gddr6-videocard", "price": 20625, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/asus-dual-geforce-rtx-4060-oc-edition-8gb-gddr6-graphics-card", "price": 21495, "trusted": True}
        ],
        "https://tpucdn.com/gpu-specs/images/b/11310-front.jpg"
    ),

    GPU(
        "RTX 4070 SUPER",
        "12GB",
        "NVIDIA",
        [
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/gigabyte-rtx-4070-super-windforce-oc-12gb-graphics-card", "price": 42500, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/asus-dual-nvidia-geforce-rtx-4070-super-oc-edition-dual-rtx4070s-o12g-12gb-192bit-gddr6-videocard", "price": 46250, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/msi-geforce-rtx-4070-super-12g-gaming-x-slim-graphics-card", "price": 47995, "trusted": True}
        ],
        "https://tpucdn.com/gpu-specs/images/b/11732-front.jpg"
    ),

    GPU(
        "RTX 4080 SUPER",
        "16GB",
        "NVIDIA",
        [
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/gigabyte-geforce-rtx-4080-super-windforce-16gb-256-bit-gddr6x-videocard", "price": 69205, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/zotac-rtx-4080-super-trinity-oc-white-edition-16gb-graphics-card", "price": 71500, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/asus-tuf-gaming-geforce-rtx-4080-super-16gb-gddr6x-graphics-card", "price": 76995, "trusted": True}
        ],
        "https://i5.walmartimages.com/seo/NVIDIA-GeForce-RTX-4080-SUPER-Founders-Edition-Graphics-Card-16GB-GDDR6X-Titanium-and-Black_da65504f-75b9-4f57-a7b0-ff32904af987.9a7ac467cdb2621dd467a2e6a8acdb02.jpeg"
    ),

    GPU(
        "RX 6600",
        "8GB",
        "AMD",
        [
            {"store": "Shopee Mall (ITW)", "url": "https://shopee.ph/ASRock-AMD-Radeon-RX-6600-Challenger-D-8GB-GDDR6-Graphics-Card-i.89762129.11756534572", "price": 13199, "trusted": True},
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/gigabyte-rx-6600-eagle-8gb-graphics-card", "price": 13450, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/asrock-amd-radeon-rx-6600-challenger-8gb-gddr6-graphics-card-white", "price": 13995, "trusted": True}
        ],
        "https://tpucdn.com/gpu-specs/images/b/9338-front.jpg"
    ),

    GPU(
        "RX 7700 XT",
        "12GB",
        "AMD",
        [
            {"store": "Dynaquest", "url": "https://dynaquestpc.com/products/gigabyte-rx-7700-xt-gaming-oc-12gb-graphics-card", "price": 28950, "trusted": True},
            {"store": "Datablitz", "url": "https://ecommerce.datablitz.com.ph/products/sapphire-pulse-amd-radeon-rx-7700-xt-12gb-gddr6-graphics-card", "price": 29995, "trusted": True},
            {"store": "EasyPC", "url": "https://easypc.com.ph/products/sapphire-pure-rx-7700-xt-gaming-oc-12gb-192bit-gddr6-videocard", "price": 30530, "trusted": True}
        ],
        "https://netcodex.ph/wp-content/uploads/2024/09/Sapphire-NITRO-AMD-Radeon-RX-7700-XT-12GB-Graphics-Card-7-600x526.jpg.webp"
    )
]


# 🔍 HELPERS

def get_all_gpus():
    return gpu_list


def find_gpu(name):
    for gpu in gpu_list:
        if gpu.name == name:
            return gpu
    return None