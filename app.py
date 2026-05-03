from flask import Flask, render_template, request, session, redirect, url_for, flash

from models.cpu import get_all_cpus, find_cpu
from models.gpu import get_all_gpus, find_gpu
from models.ram import get_all_ram, find_ram
from models.motherboard import get_all_motherboards, find_motherboard
from models.storage import get_all_storage, find_storage
from models.psu import get_all_psu, find_psu
from models.case import get_all_cases, find_case

from data.builds import get_all_builds
from data.users import create_user, validate_user, add_build_to_user, get_user_builds, delete_build, update_build, duplicate_build

app = Flask(__name__)
app.secret_key = "secret123"


# 🔥 COOLING OPTIONS
cooling_options = [
    "Stock Cooler",
    "Air Cooler (Tower)",
    "240mm AIO Liquid Cooler",
    "360mm AIO Liquid Cooler"
]


# 🔍 COMPATIBILITY
def check_compatibility(cpu, motherboard, ram, gpu, case, psu, cooling):
    errors = []
    warnings = []

    # CPU ↔ Motherboard
    if cpu and motherboard:
        if cpu.socket != motherboard.socket:
            errors.append("CPU socket does not match motherboard")

    # RAM ↔ Motherboard
    if ram and motherboard:
        if ram.ddr != motherboard.ddr:
            errors.append("RAM type not supported by motherboard")

    # Case ↔ Motherboard
    if case and motherboard:
        if motherboard.form_factor not in case.form_factor_support:
            errors.append("Motherboard may not fit inside case")

    # Cooling vs CPU
    if cpu and cooling:
        if "i7-14700K" in cpu.name and "Stock" in cooling:
            errors.append("High-end CPU requires better cooling (AIO recommended)")
        elif "Ryzen 5 7600" in cpu.name and "Stock" in cooling:
            warnings.append("Stock cooler is okay, but better cooling is recommended")

    # GPU ↔ PSU (basic power check)
    if gpu and psu:
        if "4080" in gpu.name and "750W" in psu.name:
            warnings.append("PSU may be insufficient for RTX 4080 (850W recommended)")
        elif "4070" in gpu.name and "550W" in psu.name:
            warnings.append("PSU may be too low for RTX 4070")

    return {
        "valid": len(errors) == 0,
        "errors": errors,
        "warnings": warnings
    }


# 💰 PRICE CALCULATION
def calculate_total(parts):
    total = 0
    for part in parts:
        if part:
            cheapest = part.get_cheapest()
            if cheapest:
                total += cheapest.get("price", 0)
    return total


# 🏠 HOME
@app.route("/", methods=["GET", "POST"])
def home():

    result = None
    total_price = 0
    selected_cooling = None

    # 🔥 LOAD ALL COMPONENT DATA
    cpus = get_all_cpus()
    gpus = get_all_gpus()
    rams = get_all_ram()
    motherboards = get_all_motherboards()
    storages = get_all_storage()
    psus = get_all_psu()
    cases = get_all_cases()

    # 🔥 STATIC RECOMMENDED BUILDS
    builds = get_all_builds()

    # 🔥 USER BUILDS (VERY IMPORTANT)
    user_builds = []
    if "user" in session:
        user_builds = get_user_builds(session["user"])

    if request.method == "POST":

        # 🔒 REQUIRE LOGIN
        if "user" not in session:
            return redirect(url_for("login"))

        cpu = find_cpu(request.form.get("cpu"))
        gpu = find_gpu(request.form.get("gpu"))
        ram = find_ram(request.form.get("ram"))
        motherboard = find_motherboard(request.form.get("motherboard"))
        storage = find_storage(request.form.get("storage"))
        psu = find_psu(request.form.get("psu"))
        case = find_case(request.form.get("case"))
        selected_cooling = request.form.get("cooling")

        # 🔍 CHECK COMPATIBILITY
        result = check_compatibility(cpu, motherboard, ram, gpu, case, psu, selected_cooling)

        # 💰 CALCULATE PRICE
        parts = [cpu, gpu, ram, motherboard, storage, psu, case]
        total_price = calculate_total(parts)

        # 💾 SAVE BUILD TO USER
        add_build_to_user(session["user"], {
            "cpu": cpu.name if cpu else None,
            "gpu": gpu.name if gpu else None,
            "ram": ram.name if ram else None,
            "motherboard": motherboard.name if motherboard else None,
            "storage": storage.name if storage else None,
            "psu": psu.name if psu else None,
            "case": case.name if case else None,
            "cooling": selected_cooling,
            "price": total_price
        })

        # 🔥 PREVENT DUPLICATE SUBMISSION
        return redirect(url_for("home"))

    return render_template(
        "index.html",
        cpus=cpus,
        gpus=gpus,
        rams=rams,
        motherboards=motherboards,
        storages=storages,
        psus=psus,
        cases=cases,
        builds=builds,
        user_builds=user_builds,   # 🔥 IMPORTANT
        cooling_options=cooling_options,
        selected_cooling=selected_cooling,
        result=result,
        total_price=total_price
    )


# 🔥 COMPONENTS PAGE
@app.route("/components")
def components():
    return render_template(
        "components.html",
        cpus=get_all_cpus(),
        gpus=get_all_gpus(),
        rams=get_all_ram(),
        motherboards=get_all_motherboards(),
        storages=get_all_storage(),
        psus=get_all_psu(),
        cases=get_all_cases()
    )


def normalize_user_build(build):
    components = build.get("components", {})
    parts_summary = []
    for part_type in ["cpu", "gpu", "ram", "motherboard", "storage", "psu", "case", "cooling"]:
        part = components.get(part_type)
        if part:
            if isinstance(part, dict):
                name = part.get("name", "Unknown")
            else:
                name = part  # string for cooling
            parts_summary.append({"type": part_type.upper(), "name": name})

    return {
        "id": build.get("id"),
        "name": build.get("name", "Custom Build"),
        "parts_summary": parts_summary,
        "total_price": build.get("total_price", 0),
        "status": build.get("status", "draft"),
        "notes": build.get("notes", "")
    }


def get_recommended_build():
    builds = get_all_builds()
    if not builds:
        return None

    build = builds[0]
    parts_summary = []
    if getattr(build, "cpu", None):
        parts_summary.append({"type": "CPU", "name": build.cpu.name})
    if getattr(build, "gpu", None):
        parts_summary.append({"type": "GPU", "name": build.gpu.name})
    if getattr(build, "ram", None):
        parts_summary.append({"type": "RAM", "name": build.ram.name})
    if getattr(build, "motherboard", None):
        parts_summary.append({"type": "MOTHERBOARD", "name": build.motherboard.name})
    if getattr(build, "storage", None):
        parts_summary.append({"type": "STORAGE", "name": build.storage.name})
    if getattr(build, "psu", None):
        parts_summary.append({"type": "PSU", "name": build.psu.name})
    if getattr(build, "case", None):
        parts_summary.append({"type": "CASE", "name": build.case.name})

    return {
        "id": getattr(build, "name", "recommended").replace(" ", "-").lower(),
        "image": getattr(build, "image", ""),
        "tier": getattr(build, "tier", None),
        "purpose": getattr(build, "purpose", None),
        "description": getattr(build, "description", None),
        "parts_summary": parts_summary,
        "total_price": build.get_total_price()
    }


@app.route("/build")
def build():
    user_builds = []
    if "user" in session:
        raw_builds = get_user_builds(session["user"])
        user_builds = [normalize_user_build(b) for b in raw_builds]

    # 🔥 LOAD ALL COMPONENT DATA
    cpus = [cpu.__dict__ for cpu in get_all_cpus()]
    for cpu in cpus:
        cheapest = min(cpu['stores'], key=lambda s: s['price'])
        cpu['cheapest_price'] = cheapest['price']
        cpu['cheapest_store'] = cheapest['store']
    gpus = [gpu.__dict__ for gpu in get_all_gpus()]
    for gpu in gpus:
        cheapest = min(gpu['stores'], key=lambda s: s['price'])
        gpu['cheapest_price'] = cheapest['price']
        gpu['cheapest_store'] = cheapest['store']
    rams = [ram.__dict__ for ram in get_all_ram()]
    for ram in rams:
        cheapest = min(ram['stores'], key=lambda s: s['price'])
        ram['cheapest_price'] = cheapest['price']
        ram['cheapest_store'] = cheapest['store']
    motherboards = [mb.__dict__ for mb in get_all_motherboards()]
    for mb in motherboards:
        cheapest = min(mb['stores'], key=lambda s: s['price'])
        mb['cheapest_price'] = cheapest['price']
        mb['cheapest_store'] = cheapest['store']
    storages = [storage.__dict__ for storage in get_all_storage()]
    for storage in storages:
        cheapest = min(storage['stores'], key=lambda s: s['price'])
        storage['cheapest_price'] = cheapest['price']
        storage['cheapest_store'] = cheapest['store']
    psus = [psu.__dict__ for psu in get_all_psu()]
    for psu in psus:
        cheapest = min(psu['stores'], key=lambda s: s['price'])
        psu['cheapest_price'] = cheapest['price']
        psu['cheapest_store'] = cheapest['store']
    cases = [case.__dict__ for case in get_all_cases()]
    for case in cases:
        cheapest = min(case['stores'], key=lambda s: s['price'])
        case['cheapest_price'] = cheapest['price']
        case['cheapest_store'] = cheapest['store']

    return render_template(
        "build.html",
        builds=user_builds,
        user_builds=user_builds,
        user_builds_raw=raw_builds if "user" in session else [],
        recommended_build=get_recommended_build(),
        completed_builds=[b for b in user_builds if b.get("status") == "complete"],
        cpus=cpus,
        gpus=gpus,
        rams=rams,
        motherboards=motherboards,
        storages=storages,
        psus=psus,
        cases=cases,
        cooling_options=cooling_options,
        new_build=request.args.get('new') == '1'
    )


# � SAVE BUILD
@app.route("/build/save", methods=["POST"])
def save_build():
    if "user" not in session:
        return {"success": False, "message": "Please login first"}, 401

    username = session["user"]
    build_name = request.form.get("build_name", "").strip()
    notes = request.form.get("notes", "").strip()

    if not build_name:
        return {"success": False, "message": "Build name is required"}, 400

    # Collect selected components
    components = {}
    total_price = 0

    component_fields = {
        "cpu": "get_all_cpus",
        "gpu": "get_all_gpus", 
        "ram": "get_all_ram",
        "motherboard": "get_all_motherboards",
        "storage": "get_all_storage",
        "psu": "get_all_psu",
        "case": "get_all_cases",
        "cooling": "cooling_options"
    }

    for field, func_name in component_fields.items():
        comp_id = request.form.get(f"{field}_id")
        if comp_id:
            if field == "cooling":
                comp_list = cooling_options
                index = int(comp_id)
                comp = comp_list[index]
                components[field] = comp  # string
                price = 0  # assume free
            else:
                comp_list = globals()[func_name]()
                index = int(comp_id)
                store_name = request.form.get(f"{field}_store") or comp_list[index].get_cheapest()["store"]
                comp = comp_list[index]
                store_dict = next((s for s in comp.stores if s["store"] == store_name), comp.get_cheapest())
                price = store_dict["price"]
                comp_dict = comp.__dict__.copy()
                comp_dict['selected_price_type'] = store_name
                components[field] = comp_dict
            total_price += price
        else:
            components[field] = None

    build_data = {
        "name": build_name,
        "notes": notes,
        "components": components,
        "total_price": total_price,
        "status": "draft"  # or "complete" if all components selected
    }

    build_id = request.form.get("build_id", "").strip()
    
    if build_id:
        # Update existing build
        if update_build(username, build_id, build_data):
            return {"success": True, "message": "Build updated!"}
        else:
            return {"success": False, "message": "Failed to update build"}, 500
    else:
        # Create new build
        if add_build_to_user(username, build_data):
            return {"success": True, "message": "Build saved!"}
        else:
            return {"success": False, "message": "Failed to save build"}, 500


#  UPDATE BUILD ENDPOINT
@app.route("/build/<build_id>/update", methods=["POST"])
def update_build_route(build_id):
    if "user" not in session:
        return {"success": False, "message": "Please login first"}, 401

    username = session["user"]
    build_name = request.form.get("build_name", "").strip()
    notes = request.form.get("notes", "").strip()

    if not build_name:
        return {"success": False, "message": "Build name is required"}, 400

    # Collect selected components
    components = {}
    total_price = 0

    component_fields = {
        "cpu": "get_all_cpus",
        "gpu": "get_all_gpus", 
        "ram": "get_all_ram",
        "motherboard": "get_all_motherboards",
        "storage": "get_all_storage",
        "psu": "get_all_psu",
        "case": "get_all_cases",
        "cooling": "cooling_options"
    }

    for field, func_name in component_fields.items():
        comp_id = request.form.get(f"{field}_id")
        if comp_id:
            if field == "cooling":
                comp_list = cooling_options
                index = int(comp_id)
                comp = comp_list[index]
                components[field] = comp  # string
                price = 0  # assume free
            else:
                comp_list = globals()[func_name]()
                index = int(comp_id)
                store_name = request.form.get(f"{field}_store") or comp_list[index].get_cheapest()["store"]
                comp = comp_list[index]
                store_dict = next((s for s in comp.stores if s["store"] == store_name), comp.get_cheapest())
                price = store_dict["price"]
                comp_dict = comp.__dict__.copy()
                comp_dict['selected_price_type'] = store_name
                components[field] = comp_dict
            total_price += price
        else:
            components[field] = None

    build_data = {
        "name": build_name,
        "notes": notes,
        "components": components,
        "total_price": total_price,
        "status": "draft"
    }

    if update_build(username, build_id, build_data):
        return {"success": True, "message": "Build updated!"}
    else:
        return {"success": False, "message": "Failed to update build"}, 500

# ❌ DELETE BUILD
@app.route("/build/<build_id>/delete", methods=["POST"])
def delete_build_route(build_id):
    if "user" not in session:
        flash("Please login first")
        return redirect(url_for("login"))

    username = session["user"]
    if delete_build(username, build_id):
        flash("Build deleted successfully!")
    else:
        flash("Failed to delete build.")

    return redirect(url_for("build"))

# 🔄 DUPLICATE BUILD
@app.route("/build/duplicate/<build_id>")
def duplicate_build_route(build_id):
    if "user" not in session:
        return redirect(url_for("login"))

    username = session["user"]
    if duplicate_build(username, build_id):
        flash("Build duplicated successfully!")
    else:
        flash("Failed to duplicate build.")

    return redirect(url_for("build"))

# �� LOGIN
@app.route("/login", methods=["GET", "POST"])
def login():
    error = None

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        user = validate_user(username, password)

        if user:
            session["user"] = username
            return redirect(url_for("home"))

        error = "Invalid username or password"

    return render_template("login.html", error=error)


# 📝 SIGNUP
@app.route("/signup", methods=["GET", "POST"])
def signup():
    error = None
    success = None

    if request.method == "POST":
        username = request.form.get("username")
        password = request.form.get("password")

        if create_user(username, password):
            success = "Account created! You can now login."
        else:
            error = "Username already exists"

    return render_template("login.html", error=error, success=success)


# 🚪 LOGOUT
@app.route("/logout")
def logout():
    session.pop("user", None)
    return redirect(url_for("home"))


# 🚀 RUN (FIXED FOR RENDER)
import os

if __name__ == "__main__":
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port)