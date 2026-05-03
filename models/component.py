class Component:
    def __init__(self, name, stores, image=None):
        self.name = name
        self.stores = stores  # list of store dictionaries
        self.image = image    # 🔥 NEW (for component images)

    def get_name(self):
        return self.name

    def get_stores(self):
        return self.stores

    def get_cheapest(self):
        if not self.stores:
            return None
        return min(self.stores, key=lambda x: x["price"])

    def get_store_links(self):
        return [store["url"] for store in self.stores]

    def get_store_names(self):
        return [store["store"] for store in self.stores]

    # 🔥 OPTIONAL (nice helper)
    def get_image(self):
        return self.image