from models.cpu import get_all_cpus
from models.gpu import get_all_gpus
from models.ram import get_all_ram
from models.motherboard import get_all_motherboards
from models.storage import get_all_storage
from models.psu import get_all_psu


# 🔍 SIMPLE COMPATIBILITY CHECK

def check_compatibility(cpu, motherboard, ram):
    issues = []

    # CPU ↔ Motherboard
    if cpu.socket != motherboard.socket:
        issues.append("❌ CPU and Motherboard socket not compatible")

    # RAM ↔ Motherboard
    if ram.ddr != motherboard.ddr:
        issues.append("❌ RAM type not compatible with Motherboard")

    if not issues:
        return "✅ Build is compatible"

    return "\n".join(issues)


# 🧪 DEMO BUILD

def demo_build():
    cpu = get_all_cpus()[0]
    gpu = get_all_gpus()[0]
    ram = get_all_ram()[0]
    motherboard = get_all_motherboards()[0]
    storage = get_all_storage()[0]
    psu = get_all_psu()[0]

    print("===== PC BUILD =====")
    print(cpu.get_info())
    print(gpu.get_info())
    print(ram.get_info())
    print(motherboard.get_info())
    print(storage.get_info())
    print(psu.get_info())

    print("\n===== COMPATIBILITY =====")
    print(check_compatibility(cpu, motherboard, ram))

    print("\n===== PRICE ESTIMATE =====")
    total = (
        cpu.get_cheapest()["price"] +
        gpu.get_cheapest()["price"] +
        ram.get_cheapest()["price"] +
        motherboard.get_cheapest()["price"] +
        storage.get_cheapest()["price"] +
        psu.get_cheapest()["price"]
    )

    print(f"Estimated Total: ₱{total}")


# 🚀 RUN

if __name__ == "__main__":
    demo_build()