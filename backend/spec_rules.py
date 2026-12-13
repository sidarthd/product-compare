"""Cascading option-filtering rules for every sub-category.

When the user checks an option in Step 1 (or Step 2), only the relevant options
from subsequent specification groups are shown in the next step.
"""
from __future__ import annotations

# Rules keyed by (category_name, subcategory) for shared subcategory names
CATEGORY_SPEC_RULES: dict[tuple[str, str], dict[str, dict[str, dict[str, list[str]]]]] = {
    ("Pet Supplies", "Accessories"): {
        "Item": {
            "No-Pull Reflective Harness": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "XL (Giant Breed)", "Washable Removable Cover"]},
            "Padded Collar & Leash": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "XL (Giant Breed)"]},
            "Retractable Extendable Leash": {"Size & Feature": ["S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "Chew-Resistant Heavy Duty"]},
            "Orthopedic Bolster Pet Bed": {"Size & Feature": ["S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "XL (Giant Breed)", "Washable Removable Cover"]},
            "Cooling Gel Summer Pet Mat": {"Size & Feature": ["S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "XL (Giant Breed)", "Foldable Travel-Friendly"]},
            "Stainless Steel Anti-Skid Bowl": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "Chew-Resistant Heavy Duty"]},
            "Elevated Double Diner Stand": {"Size & Feature": ["S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "XL (Giant Breed)"]},
            "Slow-Feeder Puzzle Bowl": {"Size & Feature": ["S (Small Breed)", "M (Medium Breed)", "L (Large Breed)"]},
            "2.5L Automatic Water Fountain": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "M (Medium Breed)"]},
            "Smart Wi-Fi Timed Feeder": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "M (Medium Breed)", "L (Large Breed)"]},
            "Covered Hooded Cat Litter Box": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "Washable Removable Cover"]},
            "Bentonite / Tofu Cat Litter": {"Size & Feature": ["5 kg Litter", "10 kg Litter", "20 kg Litter"]},
            "Sisal Cat Scratching Post / Tree": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "Chew-Resistant Heavy Duty"]},
            "Airline-Approved Pet Carrier": {"Size & Feature": ["XS (Toy / Cat)", "S (Small Breed)", "M (Medium Breed)", "Foldable Travel-Friendly"]},
            "Car Seat Cover & Seatbelt Tether": {"Size & Feature": ["M (Medium Breed)", "L (Large Breed)", "XL (Giant Breed)", "Washable Removable Cover", "Foldable Travel-Friendly"]},
        },
    },
    ("Music & Entertainment", "Accessories"): {
        "Item": {
            "Acoustic Guitar Strings": {"Compatibility & Type": ["Acoustic Guitar", "Electric Guitar", "Phosphor Bronze", "Nickel Wound"]},
            "Bass / Ukulele Strings": {"Compatibility & Type": ["Electric Guitar", "Ukulele / Violin", "Nickel Wound"]},
            "Trigger Guitar Capo": {"Compatibility & Type": ["Acoustic Guitar", "Electric Guitar", "Ukulele / Violin"]},
            "Clip-On Chromatic Digital Tuner": {"Compatibility & Type": ["Acoustic Guitar", "Electric Guitar", "Ukulele / Violin"]},
            "Heavy Tripod Mic Boom Stand": {"Compatibility & Type": ["Dynamic / Condenser Microphone", "Heavy-Duty Steel Construction"]},
            "Desktop Podcast Mic Arm": {"Compatibility & Type": ["Dynamic / Condenser Microphone", "Heavy-Duty Steel Construction"]},
            "Double-Layer Pop Filter & Shock Mount": {"Compatibility & Type": ["Dynamic / Condenser Microphone"]},
            "Braided XLR Microphone Cable": {"Compatibility & Type": ["Acoustic Guitar", "Electric Guitar", "Dynamic / Condenser Microphone", "3m / 5m / 10m Shielded Cable"]},
            "Keyboard X-Stand & Padded Bench": {"Compatibility & Type": ["61/88-Key Keyboard & Piano", "Heavy-Duty Steel Construction"]},
            "Universal Piano Sustain Pedal": {"Compatibility & Type": ["61/88-Key Keyboard & Piano"]},
            "Padded Guitar Gig Bag / Hard Case": {"Compatibility & Type": ["Acoustic Guitar", "Electric Guitar"]},
            "Wall Guitar Hanger & Floor Stand": {"Compatibility & Type": ["Acoustic Guitar", "Electric Guitar", "Ukulele / Violin", "Heavy-Duty Steel Construction"]},
            "Drumsticks (5A / 7A) & Practice Pad": {"Compatibility & Type": ["Drums & Percussion"]},
            "Guitar Picks, Strap & Winder Kit": {"Compatibility & Type": ["Acoustic Guitar", "Electric Guitar"]},
        },
    },
}

SPEC_RULES: dict[str, dict[str, dict[str, dict[str, list[str]]]]] = {
    # 1. Electronics & IT
    "Mobiles and smartphones": {
        "RAM": {
            "2 GB": {"Storage": ["32 GB", "64 GB", "Expandable MicroSD (up to 512 GB)"], "Network & Connectivity": ["4G LTE", "Dual VoLTE"]},
            "3 GB": {"Storage": ["32 GB", "64 GB", "Expandable MicroSD (up to 512 GB)"], "Network & Connectivity": ["4G LTE", "Dual VoLTE"]},
            "4 GB": {"Storage": ["64 GB", "128 GB", "Expandable MicroSD (up to 512 GB)"], "Network & Connectivity": ["5G Dual SIM", "4G LTE", "Dual VoLTE"]},
            "6 GB": {"Storage": ["128 GB", "256 GB", "Expandable MicroSD (up to 512 GB)", "UFS 3.1"], "Network & Connectivity": ["5G Dual SIM", "4G LTE", "Wi-Fi 6 / 6E", "Bluetooth 5.3+", "USB-C 3.2"]},
            "8 GB": {"Storage": ["128 GB", "256 GB", "512 GB", "UFS 3.1", "UFS 4.0"], "Network & Connectivity": ["5G Dual SIM", "5G + eSIM", "Wi-Fi 6 / 6E", "NFC Tap-to-Pay", "Bluetooth 5.3+", "IR Blaster", "USB-C 3.2"]},
            "12 GB": {"Storage": ["256 GB", "512 GB", "1 TB", "UFS 4.0"], "Network & Connectivity": ["5G Dual SIM", "5G + eSIM", "Wi-Fi 6 / 6E", "Wi-Fi 7", "NFC Tap-to-Pay", "Bluetooth 5.3+", "USB-C 3.2"]},
            "16 GB": {"Storage": ["256 GB", "512 GB", "1 TB", "2 TB", "UFS 4.0"], "Network & Connectivity": ["5G Dual SIM", "5G + eSIM", "Wi-Fi 6 / 6E", "Wi-Fi 7", "NFC Tap-to-Pay", "Bluetooth 5.3+", "USB-C 3.2"]},
            "18 GB": {"Storage": ["512 GB", "1 TB", "UFS 4.0"], "Network & Connectivity": ["5G Dual SIM", "Wi-Fi 7", "NFC Tap-to-Pay", "USB-C 3.2"]},
            "24 GB": {"Storage": ["512 GB", "1 TB", "2 TB", "UFS 4.0"], "Network & Connectivity": ["5G Dual SIM", "Wi-Fi 7", "NFC Tap-to-Pay", "USB-C 3.2"]},
            "LPDDR5X High-Speed": {"Storage": ["256 GB", "512 GB", "1 TB", "UFS 4.0"], "Network & Connectivity": ["5G Dual SIM", "5G + eSIM", "Wi-Fi 7", "NFC Tap-to-Pay"]},
        },
    },
    "Laptops and desktops": {
        "Type": {
            "Thin & Light Ultrabook": {"Processor": ["Intel Core i5 (12th/13th/14th Gen)", "Intel Core i7 (13th/14th Gen)", "Intel Core Ultra 5", "Intel Core Ultra 7", "AMD Ryzen 5", "AMD Ryzen 7", "Apple M2 / M3", "Apple M4 / M4 Pro / Max"], "Storage & Graphics": ["256 GB NVMe SSD", "512 GB NVMe SSD", "1 TB NVMe SSD", "Integrated Intel Iris / UHD", "AMD Radeon Integrated"]},
            "Gaming Laptop": {"Processor": ["Intel Core i5 (12th/13th/14th Gen)", "Intel Core i7 (13th/14th Gen)", "Intel Core i9", "AMD Ryzen 5", "AMD Ryzen 7", "AMD Ryzen 9"], "Storage & Graphics": ["512 GB NVMe SSD", "1 TB NVMe SSD", "2 TB NVMe SSD", "NVIDIA RTX 3050 / 4050", "NVIDIA RTX 4060 / 4070", "NVIDIA RTX 4080 / 4090"]},
            "Business / Enterprise Laptop": {"Processor": ["Intel Core i5 (12th/13th/14th Gen)", "Intel Core i7 (13th/14th Gen)", "Intel Core Ultra 5", "Intel Core Ultra 7", "AMD Ryzen 5", "AMD Ryzen 7", "Apple M2 / M3", "Apple M4 / M4 Pro / Max"], "Storage & Graphics": ["512 GB NVMe SSD", "1 TB NVMe SSD", "Integrated Intel Iris / UHD"]},
            "2-in-1 Convertible Touch": {"Processor": ["Intel Core i5 (12th/13th/14th Gen)", "Intel Core i7 (13th/14th Gen)", "Intel Core Ultra 5", "Intel Core Ultra 7", "AMD Ryzen 5", "AMD Ryzen 7"], "Storage & Graphics": ["512 GB NVMe SSD", "1 TB NVMe SSD", "Integrated Intel Iris / UHD", "AMD Radeon Integrated"]},
            "Creator / Workstation": {"Processor": ["Intel Core i7 (13th/14th Gen)", "Intel Core i9", "Intel Core Ultra 5", "Intel Core Ultra 7", "AMD Ryzen 9", "Apple M2 / M3", "Apple M4 / M4 Pro / Max"], "Storage & Graphics": ["1 TB NVMe SSD", "2 TB NVMe SSD", "NVIDIA RTX 4060 / 4070", "NVIDIA RTX 4080 / 4090"]},
            "Student / Everyday Laptop": {"Processor": ["Intel Core i3 (12th/13th Gen)", "Intel Core i5 (12th/13th/14th Gen)", "AMD Ryzen 3", "AMD Ryzen 5"], "Storage & Graphics": ["256 GB NVMe SSD", "512 GB NVMe SSD", "Integrated Intel Iris / UHD", "AMD Radeon Integrated"]},
            "Chromebook": {"Processor": ["Intel Core i3 (12th/13th Gen)", "Intel Core i5 (12th/13th/14th Gen)", "AMD Ryzen 3"], "RAM": ["4 GB DDR4", "8 GB DDR4", "8 GB DDR5"], "Storage & Graphics": ["256 GB NVMe SSD", "Integrated Intel Iris / UHD"]},
            "All-in-One Desktop": {"Processor": ["Intel Core i3 (12th/13th Gen)", "Intel Core i5 (12th/13th/14th Gen)", "Intel Core i7 (13th/14th Gen)", "AMD Ryzen 5", "Apple M2 / M3", "Apple M4 / M4 Pro / Max"], "Storage & Graphics": ["512 GB NVMe SSD", "1 TB NVMe SSD", "SSD + 1 TB HDD Dual", "Integrated Intel Iris / UHD"]},
            "Mini PC / NUC": {"Processor": ["Intel Core i3 (12th/13th Gen)", "Intel Core i5 (12th/13th/14th Gen)", "Intel Core i7 (13th/14th Gen)", "AMD Ryzen 5", "AMD Ryzen 7", "Apple M2 / M3", "Apple M4 / M4 Pro / Max"], "Storage & Graphics": ["512 GB NVMe SSD", "1 TB NVMe SSD", "Integrated Intel Iris / UHD", "AMD Radeon Integrated"]},
            "Tower Desktop PC": {"Processor": ["Intel Core i5 (12th/13th/14th Gen)", "Intel Core i7 (13th/14th Gen)", "Intel Core i9", "AMD Ryzen 5", "AMD Ryzen 7", "AMD Ryzen 9"], "Storage & Graphics": ["512 GB NVMe SSD", "1 TB NVMe SSD", "2 TB NVMe SSD", "SSD + 1 TB HDD Dual", "NVIDIA RTX 3050 / 4050", "NVIDIA RTX 4060 / 4070", "NVIDIA RTX 4080 / 4090"]},
        },
    },
    "Tablets and accessories": {
        "Type": {
            "Wi-Fi Only Tablet": {"Screen Size": ["8 inch", "8.3–8.7 inch", "9.7–10.1 inch", "10.9–11 inch", "11.5 inch", "12.1–12.4 inch", "12.9–13 inch", "120Hz OLED / Liquid Retina"], "Storage": ["64 GB", "128 GB", "256 GB", "512 GB", "1 TB"]},
            "5G / LTE Calling Tablet": {"Screen Size": ["8 inch", "8.3–8.7 inch", "9.7–10.1 inch", "10.9–11 inch", "11.5 inch", "12.1–12.4 inch", "12.9–13 inch"], "Storage": ["64 GB", "128 GB", "256 GB", "512 GB", "Expandable up to 1 TB"]},
            "Drawing / Stylus Tablet": {"Screen Size": ["10.9–11 inch", "11.5 inch", "12.1–12.4 inch", "12.9–13 inch", "14.6 inch Ultra", "120Hz OLED / Liquid Retina"], "Storage": ["128 GB", "256 GB", "512 GB", "1 TB", "2 TB"]},
            "Kids Learning Tablet": {"Screen Size": ["7 inch", "8 inch", "9.7–10.1 inch"], "Storage": ["32 GB", "64 GB", "Expandable up to 1 TB", "3 GB / 4 GB RAM", "6 GB RAM"]},
            "E-Ink Reader": {"Screen Size": ["7 inch", "8 inch", "9.7–10.1 inch"], "Storage": ["32 GB", "64 GB"]},
            "2-in-1 Detachable Tablet": {"Screen Size": ["10.9–11 inch", "12.1–12.4 inch", "12.9–13 inch", "14.6 inch Ultra"], "Storage": ["128 GB", "256 GB", "512 GB", "1 TB", "8 GB RAM", "16 GB RAM"]},
            "Rugged Field Tablet": {"Screen Size": ["8 inch", "9.7–10.1 inch", "10.9–11 inch"], "Storage": ["64 GB", "128 GB", "256 GB", "Expandable up to 1 TB"]},
            "Keyboard Folio Case": {"Screen Size": ["9.7–10.1 inch", "10.9–11 inch", "12.1–12.4 inch", "12.9–13 inch"]},
            "Active Stylus / Apple Pencil": {"Screen Size": ["10.9–11 inch", "12.1–12.4 inch", "12.9–13 inch"]},
            "USB-C Hub & Stand": {"Screen Size": ["10.9–11 inch", "12.1–12.4 inch", "12.9–13 inch"]},
        },
    },
    "Televisions and home theatre": {
        "Screen Size / Type": {
            "24 inch": {"Panel & Resolution": ["HD Ready (720p)", "Full HD (1080p)"]},
            "32 inch": {"Panel & Resolution": ["HD Ready (720p)", "Full HD (1080p)", "4K UHD LED"]},
            "40 inch": {"Panel & Resolution": ["Full HD (1080p)", "4K UHD LED"]},
            "43 inch": {"Panel & Resolution": ["Full HD (1080p)", "4K UHD LED", "4K QLED", "Dolby Vision HDR10+"]},
            "50 inch": {"Panel & Resolution": ["4K UHD LED", "4K QLED", "4K Mini-LED", "Dolby Vision HDR10+"]},
            "55 inch": {"Panel & Resolution": ["4K UHD LED", "4K QLED", "4K Mini-LED", "4K OLED", "120Hz / 144Hz Gaming VRR", "Dolby Vision HDR10+"]},
            "65 inch": {"Panel & Resolution": ["4K UHD LED", "4K QLED", "4K Mini-LED", "4K OLED", "8K UHD", "120Hz / 144Hz Gaming VRR", "Dolby Vision HDR10+", "Matte Anti-Glare"]},
            "75 inch": {"Panel & Resolution": ["4K QLED", "4K Mini-LED", "4K OLED", "8K UHD", "120Hz / 144Hz Gaming VRR", "Dolby Vision HDR10+"]},
            "85 inch": {"Panel & Resolution": ["4K QLED", "4K Mini-LED", "4K OLED", "8K UHD", "120Hz / 144Hz Gaming VRR"]},
            "5.1 Home Theatre System": {"Panel & Resolution": ["Dolby Vision HDR10+"], "Smart OS & Audio": ["Dolby Atmos 40W+", "Dolby Digital Plus", "Wireless Subwoofer", "eARC HDMI 2.1"]},
        },
    },
    "Cameras and photography": {
        "Camera Type": {
            "Full-Frame Mirrorless": {"Resolution & Sensor": ["24 MP APS-C", "33 MP Full-Frame", "45 MP+ High-Res", "4K 60fps 10-bit", "5.3K / 6K / 8K Video", "5-Axis In-Body Stabilization"]},
            "APS-C Mirrorless": {"Resolution & Sensor": ["20 MP", "24 MP APS-C", "26 MP", "4K 30fps Video", "4K 60fps 10-bit", "5-Axis In-Body Stabilization"]},
            "DSLR Camera": {"Resolution & Sensor": ["20 MP", "24 MP APS-C", "45 MP+ High-Res", "4K 30fps Video"]},
            "Action Camera (GoPro/DJI)": {"Resolution & Sensor": ["12 MP Low-Light", "20 MP", "4K 60fps 10-bit", "5.3K / 6K / 8K Video", "5-Axis In-Body Stabilization"]},
            "360-Degree Camera": {"Resolution & Sensor": ["20 MP", "4K 60fps 10-bit", "5.3K / 6K / 8K Video", "5-Axis In-Body Stabilization"]},
            "Vlogging Compact Camera": {"Resolution & Sensor": ["20 MP", "24 MP APS-C", "4K 30fps Video", "4K 60fps 10-bit"]},
            "Instant Print Camera": {"Resolution & Sensor": ["12 MP Low-Light"]},
            "Indoor Wi-Fi CCTV": {"Resolution & Sensor": ["12 MP Low-Light", "4K 30fps Video"]},
            "Outdoor Weatherproof CCTV": {"Resolution & Sensor": ["12 MP Low-Light", "4K 30fps Video"]},
            "Prime / Zoom Lens": {"Resolution & Sensor": ["24 MP APS-C", "33 MP Full-Frame", "5-Axis In-Body Stabilization"]},
        },
    },
    "Printers and networking": {
        "Device Type": {
            "All-in-One Color Ink Tank": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Auto Duplex (2-Sided)", "Auto Document Feeder (ADF)", "A3 Wide Format", "Wireless + Mobile App Print", "20–35 PPM High Speed"]},
            "Mono Laser Printer": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Auto Duplex (2-Sided)", "Auto Document Feeder (ADF)", "Wireless + Mobile App Print", "Ethernet LAN Port", "20–35 PPM High Speed"]},
            "Color Laser Printer": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Auto Duplex (2-Sided)", "Auto Document Feeder (ADF)", "Wireless + Mobile App Print", "Ethernet LAN Port", "20–35 PPM High Speed"]},
            "Inkjet Cartridge Printer": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Wireless + Mobile App Print"]},
            "Thermal Label / Barcode Printer": {"Function & Speed": ["Print Only", "Wireless + Mobile App Print", "Ethernet LAN Port"]},
            "Wi-Fi 5 Dual-Band Router": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps (AC/AX1800)"]},
            "Wi-Fi 6 AX Router": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps (AC/AX1800)", "AX3000 (3000 Mbps)", "AX5400+ Gigabit"]},
            "Wi-Fi 6E / 7 Tri-Band": {"Function & Speed": ["Ethernet LAN Port", "AX3000 (3000 Mbps)", "AX5400+ Gigabit"]},
            "Mesh Wi-Fi 2/3-Pack": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps (AC/AX1800)", "AX3000 (3000 Mbps)", "AX5400+ Gigabit"]},
            "4G/5G SIM Router": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps (AC/AX1800)", "AX3000 (3000 Mbps)"]},
        },
    },
    "Smartwatches and wearables": {
        "Type": {
            "Bluetooth Calling Smartwatch": {"Display Size": ["1.32 inch Round", "1.39–1.43 inch Round AMOLED", "1.75–1.85 inch", "1.91–1.96 inch Large HD", "2.0+ inch Ultra"]},
            "AMOLED Fitness Watch": {"Display Size": ["1.1–1.2 inch Compact", "1.32 inch Round", "1.39–1.43 inch Round AMOLED", "1.6 inch Square", "Always-On Display (AOD)"]},
            "GPS Multisport Watch": {"Display Size": ["1.32 inch Round", "1.39–1.43 inch Round AMOLED", "Always-On Display (AOD)", "Sapphire Crystal Glass"]},
            "WearOS Smartwatch": {"Display Size": ["1.39–1.43 inch Round AMOLED", "1.75–1.85 inch", "1.91–1.96 inch Large HD", "Always-On Display (AOD)", "Sapphire Crystal Glass"]},
            "Hybrid Analog Smartwatch": {"Display Size": ["1.1–1.2 inch Compact", "1.32 inch Round", "Sapphire Crystal Glass"]},
            "Slim Fitness Band": {"Display Size": ["0.95–1.1 inch Band"]},
            "Kids GPS Tracker Watch": {"Display Size": ["1.1–1.2 inch Compact", "1.6 inch Square"]},
            "Senior SOS Health Watch": {"Display Size": ["1.39–1.43 inch Round AMOLED", "1.75–1.85 inch"]},
            "Rugged Outdoor Tactical": {"Display Size": ["1.39–1.43 inch Round AMOLED", "1.91–1.96 inch Large HD", "2.0+ inch Ultra", "Sapphire Crystal Glass"]},
            "Smart Health Ring": {"Display Size": ["0.95–1.1 inch Band"]},
        },
    },
    "Computer components": {
        "Component": {
            "NVMe M.2 Gen4 SSD": {"Capacity / Spec": ["250 GB / 500 GB SSD", "1 TB SSD", "2 TB SSD", "4 TB SSD"]},
            "SATA 2.5-inch SSD": {"Capacity / Spec": ["250 GB / 500 GB SSD", "1 TB SSD", "2 TB SSD", "4 TB SSD"]},
            "DDR5 Desktop RAM": {"Capacity / Spec": ["16 GB (2x8GB) RAM", "32 GB (2x16GB) DDR5"]},
            "Laptop SO-DIMM RAM": {"Capacity / Spec": ["16 GB (2x8GB) RAM", "32 GB (2x16GB) DDR5"]},
            "Graphics Card (GPU)": {"Capacity / Spec": ["8 GB VRAM (RTX 4060)", "12 GB VRAM (RTX 4070)", "16–24 GB VRAM (RTX 4080/4090)"]},
            "Desktop Processor (CPU)": {"Capacity / Spec": ["16 GB (2x8GB) RAM", "32 GB (2x16GB) DDR5"]},
            "ATX / Micro-ATX Motherboard": {"Capacity / Spec": ["16 GB (2x8GB) RAM", "32 GB (2x16GB) DDR5"]},
            "Modular Power Supply (PSU)": {"Capacity / Spec": ["750W–850W 80+ Gold PSU"]},
            "Liquid AIO CPU Cooler": {"Capacity / Spec": ["750W–850W 80+ Gold PSU"]},
            "IPS / VA Gaming Monitor": {"Capacity / Spec": ["24-inch 1080p 144Hz–180Hz", "27-inch QHD / 4K 165Hz+"]},
        },
    },

    # 2. Home Appliances
    "Refrigerators and freezers": {
        "Capacity": {
            "50–100 L (Mini Bar)": {"Door Type": ["Mini Bar / Compact", "Single Door Direct Cool"]},
            "165–185 Litres": {"Door Type": ["Single Door Direct Cool", "Mini Bar / Compact"]},
            "190–215 Litres": {"Door Type": ["Single Door Direct Cool", "Double Door Frost Free"]},
            "250–275 Litres": {"Door Type": ["Double Door Frost Free", "Convertible 5-in-1", "Convertible 8-in-1 / 14-in-1", "Bottom Mount Freezer"]},
            "280–310 Litres": {"Door Type": ["Double Door Frost Free", "Convertible 5-in-1", "Convertible 8-in-1 / 14-in-1", "Triple Door", "Bottom Mount Freezer"]},
            "360–395 Litres": {"Door Type": ["Double Door Frost Free", "Convertible 5-in-1", "Convertible 8-in-1 / 14-in-1", "Triple Door", "Bottom Mount Freezer"]},
            "400–450 Litres": {"Door Type": ["Double Door Frost Free", "Convertible 5-in-1", "Convertible 8-in-1 / 14-in-1", "Bottom Mount Freezer", "French Door (4-Door)"]},
            "520–590 Litres": {"Door Type": ["Side-by-Side", "French Door (4-Door)", "Double Door Frost Free"]},
            "600–700+ Litres Jumbo": {"Door Type": ["Side-by-Side", "French Door (4-Door)"]},
            "100–200 L Deep Freezer": {"Door Type": ["Glass Top Chest Freezer", "Hard Top Deep Freezer"]},
        },
    },
    "Washing machines": {
        "Capacity": {
            "6 kg": {"Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub", "Compact / Portable Washer"]},
            "6.5 kg": {"Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub"]},
            "7 kg": {"Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub", "Steam Wash Hygiene", "In-Built Heater"]},
            "7.5 kg": {"Type": ["Top Load Fully Automatic", "Semi-Automatic Twin Tub", "In-Built Heater"]},
            "8 kg": {"Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub", "Steam Wash Hygiene", "In-Built Heater", "AI Direct Drive"]},
            "8.5 kg": {"Type": ["Top Load Fully Automatic", "Semi-Automatic Twin Tub", "AI Direct Drive"]},
            "9 kg": {"Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub", "Steam Wash Hygiene", "AI Direct Drive"]},
            "10 kg": {"Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub", "AI Direct Drive"]},
            "11 kg": {"Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub"]},
            "Washer + Dryer (8/5 kg)": {"Type": ["Washer Dryer Combo", "Built-In Front Load", "Steam Wash Hygiene", "In-Built Heater"]},
        },
    },
    "Air conditioners": {
        "Capacity": {
            "0.75–0.8 Ton": {"Type": ["Split Inverter AC", "Window Inverter AC", "Window Fixed-Speed AC"]},
            "1 Ton": {"Type": ["Split Inverter AC", "Window Inverter AC", "Window Fixed-Speed AC", "Convertible 4-in-1 / 5-in-1", "Convertible 6-in-1 / 7-in-1", "100% Copper Condenser Coil"]},
            "1.2 Ton": {"Type": ["Split Inverter AC", "Convertible 4-in-1 / 5-in-1", "Convertible 6-in-1 / 7-in-1"]},
            "1.5 Ton": {"Type": ["Split Inverter AC", "Window Inverter AC", "Window Fixed-Speed AC", "Hot & Cold All-Weather", "Convertible 4-in-1 / 5-in-1", "Convertible 6-in-1 / 7-in-1", "Dual Inverter Compressor", "Heavy Duty (52°C–55°C)", "Smart Wi-Fi Voice AC"]},
            "1.8 Ton": {"Type": ["Split Inverter AC", "Heavy Duty (52°C–55°C)", "Dual Inverter Compressor"]},
            "2 Ton": {"Type": ["Split Inverter AC", "Window Inverter AC", "Hot & Cold All-Weather", "Convertible 4-in-1 / 5-in-1", "Convertible 6-in-1 / 7-in-1", "Heavy Duty (52°C–55°C)", "Smart Wi-Fi Voice AC"]},
            "2.2 Ton": {"Type": ["Split Inverter AC", "Heavy Duty (52°C–55°C)"]},
            "Tower / Floor Standing": {"Type": ["Heavy Duty (52°C–55°C)", "100% Copper Condenser Coil"]},
            "Portable AC (1 Ton)": {"Type": ["Anti-Dust + PM 2.5 Filter", "100% Copper Condenser Coil"]},
            "Cassette Commercial AC": {"Type": ["Heavy Duty (52°C–55°C)", "100% Copper Condenser Coil"]},
        },
    },
    "Air coolers and fans": {
        "Type": {
            "Desert Air Cooler": {"Capacity / Sweep": ["40–55 Litres", "60–75 Litres", "80–95 Litres", "100–125+ Litres", "Honeycomb Cooling Pads", "Remote + Inverter Compatible"]},
            "Personal / Room Cooler": {"Capacity / Sweep": ["10–15 Litres", "18–25 Litres", "28–38 Litres", "40–55 Litres", "Honeycomb Cooling Pads", "Remote + Inverter Compatible"]},
            "Tower Air Cooler": {"Capacity / Sweep": ["10–15 Litres", "18–25 Litres", "28–38 Litres", "40–55 Litres", "Honeycomb Cooling Pads", "Remote + Inverter Compatible"]},
            "Window Air Cooler": {"Capacity / Sweep": ["40–55 Litres", "60–75 Litres", "Honeycomb Cooling Pads"]},
            "Commercial Tent Cooler": {"Capacity / Sweep": ["80–95 Litres", "100–125+ Litres", "Honeycomb Cooling Pads"]},
            "BLDC Ceiling Fan": {"Capacity / Sweep": ["900 mm (36-inch) Fan", "1200 mm (48-inch) Fan", "1400 mm (56-inch) Fan", "Remote + Inverter Compatible"]},
            "Standard Induction Ceiling Fan": {"Capacity / Sweep": ["900 mm (36-inch) Fan", "1200 mm (48-inch) Fan", "1400 mm (56-inch) Fan"]},
            "High-Speed Pedestal Fan": {"Capacity / Sweep": ["900 mm (36-inch) Fan", "Remote + Inverter Compatible"]},
            "Wall-Mounted Fan": {"Capacity / Sweep": ["900 mm (36-inch) Fan"]},
            "Tower / Bladeless Fan": {"Capacity / Sweep": ["Remote + Inverter Compatible"]},
        },
    },
    "Water purifiers": {
        "Purification": {
            "RO + UV + UF": {"Storage Capacity": ["6 Litres", "7 Litres", "8 Litres", "9 Litres", "10 Litres", "12 Litres", "15 Litres"], "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "Wall + Countertop Dual", "Digital TDS & Filter Alert", "Food-Grade ABS Body"]},
            "RO + UV + TDS Controller": {"Storage Capacity": ["6 Litres", "7 Litres", "8 Litres", "10 Litres", "12 Litres"], "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "Digital TDS & Filter Alert", "Zero Water Wastage"]},
            "RO + UV + Mineral / Alkaline": {"Storage Capacity": ["7 Litres", "8 Litres", "9 Litres", "10 Litres", "12 Litres"], "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "Digital TDS & Filter Alert", "Zero Water Wastage"]},
            "RO + UV + Copper + Zinc": {"Storage Capacity": ["7 Litres", "8 Litres", "9 Litres", "10 Litres"], "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "Digital TDS & Filter Alert"]},
            "RO + Stainless Steel Tank": {"Storage Capacity": ["7 Litres", "8 Litres", "10 Litres"], "Mounting & Features": ["Wall-Mounted", "304 Stainless Steel Tank", "Digital TDS & Filter Alert"]},
            "UV + UF (For Low TDS < 200)": {"Storage Capacity": ["5 Litres", "6 Litres", "7 Litres", "8 Litres", "10 Litres"], "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "Food-Grade ABS Body"]},
            "UF + Carbon (Non-Electric)": {"Storage Capacity": ["7 Litres", "8 Litres", "10 Litres", "15 Litres"], "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top"]},
            "Gravity / Candle Filter": {"Storage Capacity": ["10 Litres", "12 Litres", "15 Litres", "20 Litres", "25 Litres+"], "Mounting & Features": ["Countertop / Table-Top", "Detachable Storage Tank", "Food-Grade ABS Body"]},
            "Hot + Cold + Ambient RO": {"Storage Capacity": ["5 Litres", "6 Litres", "7 Litres", "8 Litres", "10 Litres"], "Mounting & Features": ["Countertop / Table-Top", "Wall-Mounted", "Digital TDS & Filter Alert", "304 Stainless Steel Tank"]},
            "Commercial 25 LPH RO": {"Storage Capacity": ["15 Litres", "20 Litres", "25 Litres+", "Tankless Direct-Flow"], "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "304 Stainless Steel Tank", "1-Year Free Service"]},
        },
    },
    "Kitchen appliances": {
        "Appliance": {
            "Mixer Grinder (3/4 Jars)": {"Capacity / Power": ["500W Motor", "750W Heavy Duty", "1000W+ Commercial"]},
            "Juicer Mixer Grinder": {"Capacity / Power": ["500W Motor", "750W Heavy Duty", "1000W+ Commercial"]},
            "Cold Press Slow Juicer": {"Capacity / Power": ["500W Motor", "750W Heavy Duty"]},
            "Solo Microwave Oven": {"Capacity / Power": ["17–20 Litres", "23–25 Litres", "28–32 Litres"]},
            "Convection Microwave Oven": {"Capacity / Power": ["17–20 Litres", "23–25 Litres", "28–32 Litres", "35–48 Litres OTG", "50–60 Litres OTG"]},
            "Digital Air Fryer": {"Capacity / Power": ["3–4.5 Litres Air Fryer", "5–7 Litres Air Fryer"]},
            "Induction Cooktop": {"Capacity / Power": ["1600W–1800W Induction", "2000W–2200W Induction"]},
            "Auto-Clean Kitchen Chimney": {"Capacity / Power": ["1000–1200 m³/hr Suction", "1400–1600 m³/hr (60/90 cm Chimney)"]},
            "Built-In Gas Hob (3/4 Burner)": {"Capacity / Power": ["1400–1600 m³/hr (60/90 cm Chimney)"]},
            "12–14 Place Dishwasher": {"Capacity / Power": ["1600W–1800W Induction", "2000W–2200W Induction"]},
        },
    },
    "Vacuum cleaners": {
        "Type": {
            "Cordless Stick Vacuum": {"Capacity / Suction": ["0.3–0.6 L Dustbin", "0.8–1.2 L Dustbin", "18–25 kPa Stick Suction", "HEPA H13 Filtration"], "Power": ["7.2V–12V Cordless", "14.4V–18V Cordless", "22V–29V Li-Ion Cordless", "40–60 min Runtime"]},
            "Canister / Bagless": {"Capacity / Suction": ["1.5–2.5 L Bagless", "HEPA H13 Filtration"], "Power": ["1000W–1200W", "1400W", "1600W", "1800W", "2000W"]},
            "Bagged Canister": {"Capacity / Suction": ["1.5–2.5 L Bagless", "HEPA H13 Filtration"], "Power": ["1000W–1200W", "1400W", "1600W", "1800W"]},
            "Robotic Vacuum & Mop": {"Capacity / Suction": ["0.3–0.6 L Dustbin", "4000–5500 Pa Robotic", "6000–10000 Pa LiDAR Mapping", "HEPA H13 Filtration"], "Power": ["40–60 min Runtime", "Auto-Empty Docking Station"]},
            "Wet & Dry Drum Vacuum": {"Capacity / Suction": ["8–10 L Wet & Dry", "15–20 L Wet & Dry", "21–30 L Heavy Duty", "HEPA H13 Filtration"], "Power": ["1000W–1200W", "1400W", "1600W", "1800W", "2000W", "2200W–2400W+"]},
            "Handheld Car / Sofa Vacuum": {"Capacity / Suction": ["0.3–0.6 L Dustbin", "18–25 kPa Stick Suction"], "Power": ["7.2V–12V Cordless", "14.4V–18V Cordless", "22V–29V Li-Ion Cordless"]},
            "Carpet & Upholstery Washer": {"Capacity / Suction": ["8–10 L Wet & Dry", "15–20 L Wet & Dry"], "Power": ["1000W–1200W", "1400W", "1600W"]},
            "2-in-1 Stick + Handheld": {"Capacity / Suction": ["0.3–0.6 L Dustbin", "0.8–1.2 L Dustbin", "18–25 kPa Stick Suction", "HEPA H13 Filtration"], "Power": ["7.2V–12V Cordless", "14.4V–18V Cordless", "22V–29V Li-Ion Cordless", "40–60 min Runtime"]},
            "Upright Deep Cleaner": {"Capacity / Suction": ["1.5–2.5 L Bagless", "HEPA H13 Filtration"], "Power": ["1000W–1200W", "1400W", "1600W", "1800W"]},
            "Industrial Heavy-Duty": {"Capacity / Suction": ["21–30 L Heavy Duty", "HEPA H13 Filtration"], "Power": ["1800W", "2000W", "2200W–2400W+"]},
        },
    },
    "Geysers and heaters": {
        "Type": {
            "Vertical Storage Geyser": {"Capacity / Wattage": ["5–6 Litres", "10 Litres", "15 Litres", "25 Litres", "35 Litres", "50 Litres", "2000W Geyser / Heater"], "Star Rating & Safety": ["3 Star", "4 Star", "5 Star", "8 Bar High-Rise Pressure", "Glass-Lined / Titanium Enamel Tank", "Copper Heating Element", "Auto Thermal Cut-off", "Shockproof ABS Outer Body", "Digital Temp Display"]},
            "Horizontal Storage Geyser": {"Capacity / Wattage": ["10 Litres", "15 Litres", "25 Litres", "35 Litres", "50 Litres", "2000W Geyser / Heater"], "Star Rating & Safety": ["3 Star", "4 Star", "5 Star", "8 Bar High-Rise Pressure", "Glass-Lined / Titanium Enamel Tank", "Copper Heating Element", "Auto Thermal Cut-off", "Shockproof ABS Outer Body"]},
            "Instant Water Geyser": {"Capacity / Wattage": ["1 Litre Instant", "3 Litres Instant", "5–6 Litres", "3000W Instant", "4500W Heavy Instant"], "Star Rating & Safety": ["8 Bar High-Rise Pressure", "Copper Heating Element", "Auto Thermal Cut-off", "Shockproof ABS Outer Body"]},
            "Gas Water Geyser": {"Capacity / Wattage": ["5–6 Litres", "10 Litres"], "Star Rating & Safety": ["Copper Heating Element", "Auto Thermal Cut-off"]},
            "Solar-Compatible Geyser": {"Capacity / Wattage": ["15 Litres", "25 Litres", "35 Litres", "50 Litres"], "Star Rating & Safety": ["5 Star", "8 Bar High-Rise Pressure", "Glass-Lined / Titanium Enamel Tank"]},
            "Immersion Water Rod": {"Capacity / Wattage": ["2000W Geyser / Heater"], "Star Rating & Safety": ["Copper Heating Element", "Shockproof ABS Outer Body"]},
            "Oil-Filled Radiator (OFR)": {"Capacity / Wattage": ["2000W Geyser / Heater", "7-Fin / 9-Fin OFR", "11-Fin / 13-Fin / 15-Fin OFR"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Tip-Over Safety Switch"]},
            "PTC Ceramic Fan Heater": {"Capacity / Wattage": ["2000W Geyser / Heater"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Shockproof ABS Outer Body", "Tip-Over Safety Switch"]},
            "Quartz Room Heater": {"Capacity / Wattage": ["2000W Geyser / Heater"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Tip-Over Safety Switch"]},
            "Carbon / Infrared Heater": {"Capacity / Wattage": ["2000W Geyser / Heater"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Tip-Over Safety Switch"]},
        },
    },

    # 3. Fashion & Lifestyle
    "Men's clothing": {
        "Item": {
            "Formal Dress Shirt": {"Size": ["S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)", "3XL (48)"], "Fabric": ["100% Pure Cotton", "Supima / Giza Cotton", "Pure Linen", "Cotton-Linen Blend", "Oxford / Twill", "Wrinkle-Free Easy Care"]},
            "Casual Check / Solid Shirt": {"Size": ["S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)", "3XL (48)"], "Fabric": ["100% Pure Cotton", "Pure Linen", "Cotton-Linen Blend", "Oxford / Twill"]},
            "Polo T-Shirt": {"Size": ["XS (36)", "S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)"], "Fabric": ["100% Pure Cotton", "Supima / Giza Cotton", "Pique Knit"]},
            "Crew-Neck T-Shirt": {"Size": ["XS (36)", "S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)"], "Fabric": ["100% Pure Cotton", "Supima / Giza Cotton", "Pique Knit"]},
            "Slim / Straight Jeans": {"Size": ["Waist 28", "Waist 30", "Waist 32", "Waist 34", "Waist 36", "Waist 38–40"], "Fabric": ["Stretch Denim"]},
            "Chinos & Khakis": {"Size": ["Waist 28", "Waist 30", "Waist 32", "Waist 34", "Waist 36", "Waist 38–40"], "Fabric": ["100% Pure Cotton", "Oxford / Twill", "Poly-Viscose Formal", "Wrinkle-Free Easy Care"]},
            "Cotton Kurta / Pyjama": {"Size": ["S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)"], "Fabric": ["100% Pure Cotton", "Pure Linen", "Cotton-Linen Blend"]},
            "Nehru Jacket / Waistcoat": {"Size": ["S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)"], "Fabric": ["Pure Linen", "Cotton-Linen Blend", "Poly-Viscose Formal"]},
            "Hoodie & Sweatshirt": {"Size": ["S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)"], "Fabric": ["100% Pure Cotton", "Fleece / French Terry"]},
            "Track Pants & Joggers": {"Size": ["Waist 28", "Waist 30", "Waist 32", "Waist 34", "Waist 36", "Waist 38–40"], "Fabric": ["100% Pure Cotton", "Fleece / French Terry"]},
        },
    },
    "Women's clothing": {
        "Item": {
            "High-Waist Jeans / Mom Fit": {"Size": ["XXS (30/32)", "XS (34)", "S (36)", "M (38)", "L (40)", "XL (42)", "XXL (44)"], "Fabric": ["Stretch Denim"]},
            "Straight / A-Line Kurti": {"Size": ["XS (34)", "S (36)", "M (38)", "L (40)", "XL (42)", "XXL (44)", "3XL (46)"], "Fabric": ["100% Pure Cotton", "Mulmul / Cambric Cotton", "Viscose Rayon", "Chanderi Silk Blend", "Pure Linen"]},
            "Kurta Set with Dupatta": {"Size": ["XS (34)", "S (36)", "M (38)", "L (40)", "XL (42)", "XXL (44)", "3XL (46)"], "Fabric": ["100% Pure Cotton", "Mulmul / Cambric Cotton", "Viscose Rayon", "Chanderi Silk Blend", "Georgette"]},
            "Anarkali / Festive Suit": {"Size": ["S (36)", "M (38)", "L (40)", "XL (42)", "XXL (44)"], "Fabric": ["Georgette", "Chiffon", "Chanderi Silk Blend", "Crepe"]},
            "Western Top / Blouse": {"Size": ["XXS (30/32)", "XS (34)", "S (36)", "M (38)", "L (40)", "XL (42)"], "Fabric": ["100% Pure Cotton", "Viscose Rayon", "Georgette", "Crepe", "Ribbed Knit"]},
            "Maxi / Midi Dress": {"Size": ["XS (34)", "S (36)", "M (38)", "L (40)", "XL (42)"], "Fabric": ["100% Pure Cotton", "Viscose Rayon", "Georgette", "Chiffon", "Pure Linen"]},
        },
    },
    "Footwear": {
        "Category": {
            "Men's Running Shoes": {"Size (UK/India)": ["UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11", "UK 12", "Wide Fit (EE/4E)", "Memory Foam Insole"]},
            "Men's Casual Sneakers": {"Size (UK/India)": ["UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11", "UK 12"]},
            "Men's Formal Oxford / Derby": {"Size (UK/India)": ["UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11"]},
            "Men's Loafers / Mules": {"Size (UK/India)": ["UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11"]},
            "Men's Sandals & Floaters": {"Size (UK/India)": ["UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11"]},
            "Women's Running / Walking": {"Size (UK/India)": ["UK 4", "UK 5", "UK 6", "UK 7", "UK 8", "Wide Fit (EE/4E)", "Memory Foam Insole"]},
            "Women's Block / Stiletto Heels": {"Size (UK/India)": ["UK 4", "UK 5", "UK 6", "UK 7", "UK 8"]},
            "Women's Flats & Ballerinas": {"Size (UK/India)": ["UK 4", "UK 5", "UK 6", "UK 7", "UK 8"]},
            "Ethnic Juttis / Mojaris": {"Size (UK/India)": ["UK 4", "UK 5", "UK 6", "UK 7", "UK 8", "UK 9", "UK 10"]},
            "Trekking & Hiking Boots": {"Size (UK/India)": ["UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11"]},
        },
    },

    # 7. Industrial, Hardware & Electrical
    "Power tools": {
        "Tool": {
            "Cordless Drill / Driver": {"Power": ["8V / 12V Cordless", "18V / 20V Brushless", "With 100-Pc Tool Kit Case"]},
            "Hammer Impact Drill": {"Power": ["18V / 20V Brushless", "500W – 650W", "710W – 850W", "With 100-Pc Tool Kit Case"]},
            "Angle Grinder (4-inch / 5-inch)": {"Power": ["18V / 20V Brushless", "710W – 850W", "900W – 1100W", "1200W – 1400W"]},
            "Circular Saw": {"Power": ["1200W – 1400W", "1500W – 1800W", "2000W – 2400W+"]},
            "Jigsaw": {"Power": ["350W – 450W", "500W – 650W", "710W – 850W"]},
            "Orbital / Belt Sander": {"Power": ["350W – 450W", "500W – 650W"]},
            "High-Pressure Car Washer": {"Power": ["1200W – 1400W", "1500W – 1800W", "2000W – 2400W+", "120–160 Bar Heavy Washer"]},
            "Hot Air Heat Gun": {"Power": ["1500W – 1800W", "2000W – 2400W+"]},
            "Rotary Hammer (SDS-Plus)": {"Power": ["710W – 850W", "900W – 1100W", "1200W – 1400W", "With 100-Pc Tool Kit Case"]},
            "Electric Wood Planer": {"Power": ["500W – 650W", "710W – 850W", "900W – 1100W"]},
        },
    },
    "Electrical equipment": {
        "Product": {
            "MCB (Single / Double Pole)": {"Capacity": ["6A – 16A", "20A – 25A", "32A – 40A", "32A – 40A", "50A – 63A"]},
            "RCCB / ELCB Breaker": {"Capacity": ["20A – 25A", "32A – 40A", "32A – 40A", "50A – 63A"]},
            "SPN / TPN Distribution Board (DB)": {"Capacity": ["20A – 25A", "32A – 40A", "32A – 40A", "50A – 63A"]},
            "AC / Fridge Voltage Stabilizer": {"Capacity": ["1.5 kVA – 2 kVA", "3 kVA – 4 kVA", "5 kVA – 7.5 kVA", "10 kVA – 15 kVA"]},
            "Mainline Home Stabilizer": {"Capacity": ["3 kVA – 4 kVA", "5 kVA – 7.5 kVA", "10 kVA – 15 kVA"]},
            "FR/FRLS Copper House Wire": {"Capacity": ["0.75 – 1.0 sq mm Wire", "1.5 – 2.5 sq mm Wire", "4.0 – 6.0 sq mm Wire", "90m / 180m Coil"]},
            "Pure Sine Wave Home Inverter": {"Capacity": ["1.5 kVA – 2 kVA", "3 kVA – 4 kVA", "5 kVA – 7.5 kVA", "10 kVA – 15 kVA"]},
            "Online / Offline Computer UPS": {"Capacity": ["1.5 kVA – 2 kVA", "3 kVA – 4 kVA"]},
            "Modular Switches & Sockets": {"Capacity": ["6A – 16A", "20A – 25A", "32A – 40A"]},
            "Surge-Protected Extension Board": {"Capacity": ["6A – 16A", "20A – 25A", "32A – 40A"]},
        },
    },
    "Plumbing materials": {
        "Product": {
            "CPVC Hot & Cold Pipes": {"Capacity / Size": ["1/2 inch (15 mm)", "3/4 inch – 1 inch (20–25 mm)", "1.25 – 2 inch", "2.5 – 4 inch (75–110 mm)"]},
            "UPVC Cold Water Pipes": {"Capacity / Size": ["1/2 inch (15 mm)", "3/4 inch – 1 inch (20–25 mm)", "1.25 – 2 inch", "2.5 – 4 inch (75–110 mm)"]},
            "SWR Drainage Pipes": {"Capacity / Size": ["1.25 – 2 inch", "2.5 – 4 inch (75–110 mm)"]},
            "Self-Priming Monoblock Pump": {"Capacity / Size": ["0.5 HP Pump", "1 HP Pump", "1.5 HP Pump"]},
            "Openwell Submersible Pump": {"Capacity / Size": ["1 HP Pump", "1.5 HP Pump", "2 HP – 3 HP Pump"]},
            "Borewell Submersible Pump (3\"/4\"/6\")": {"Capacity / Size": ["1 HP Pump", "1.5 HP Pump", "2 HP – 3 HP Pump"]},
            "Automatic Pressure Booster Pump": {"Capacity / Size": ["0.5 HP Pump", "1 HP Pump"]},
            "Brass Ball / Gate / NRV Valves": {"Capacity / Size": ["1/2 inch (15 mm)", "3/4 inch – 1 inch (20–25 mm)"]},
            "3-Layer / 4-Layer Overhead Tank": {"Capacity / Size": ["500 Litre Tank", "1000 Litre Tank", "1500–2000 Litre Tank"]},
            "PTMT / Brass Bib & Angle Cocks": {"Capacity / Size": ["1/2 inch (15 mm)"]},
        },
    },

    # 11. Sports & Fitness
    "Gym equipment": {
        "Equipment": {
            "PVC / Vinyl Dumbbell Set": {"Weight / Power": ["2–5 kg Pair", "7.5–10 kg Pair", "15–20 kg Set", "30–50 kg Home Kit"]},
            "Adjustable Cast Iron Dumbbells": {"Weight / Power": ["15–20 kg Set", "30–50 kg Home Kit"]},
            "Olympic Barbell & Weight Plates": {"Weight / Power": ["30–50 kg Home Kit", "120–135 kg Max Weight", "150–180 kg Heavy Duty"]},
            "Motorised Treadmill": {"Weight / Power": ["1.5 HP – 2.0 HP Motor", "2.5 HP – 3.5 HP Motor", "4.0 HP – 6.0 HP AC Commercial", "100 kg Max User Weight", "120–135 kg Max Weight", "150–180 kg Heavy Duty", "Foldable Hydraulic Space-Saver"]},
            "Under-Desk Walking Pad": {"Weight / Power": ["1.5 HP – 2.0 HP Motor", "100 kg Max User Weight", "Foldable Hydraulic Space-Saver"]},
            "Spin / Magnetic Exercise Bike": {"Weight / Power": ["6–8 kg Flywheel", "100 kg Max User Weight", "120–135 kg Max Weight", "150–180 kg Heavy Duty"]},
            "Adjustable FID Weight Bench": {"Weight / Power": ["120–135 kg Max Weight", "150–180 kg Heavy Duty", "Foldable Hydraulic Space-Saver"]},
            "Wall / Door Pull-Up & Dip Bar": {"Weight / Power": ["100 kg Max User Weight", "120–135 kg Max Weight", "150–180 kg Heavy Duty"]},
            "Resistance Tube & Loop Bands": {"Weight / Power": ["2–5 kg Pair", "7.5–10 kg Pair", "15–20 kg Set"]},
            "Kettlebell / Home Gym Station": {"Weight / Power": ["2–5 kg Pair", "7.5–10 kg Pair", "15–20 kg Set", "30–50 kg Home Kit", "120–135 kg Max Weight", "150–180 kg Heavy Duty"]},
        },
    },
    "Cycling": {
        "Type": {
            "Kids Balance / Training Bike": {"Wheel Size": ["12 inch (Age 2–4)", "14 inch (Age 3–5)", "16 inch (Age 4–7)", "20 inch (Age 6–10)"], "Brakes & Gears": ["Single Speed", "V-Brakes / Alloy Caliper"]},
            "Road / Drop-Bar Racing Bike": {"Wheel Size": ["700C Road / Hybrid", "17–18 inch Medium Frame", "19–21 inch Large Frame"], "Brakes & Gears": ["6-Speed / 7-Speed Shimano", "21-Speed Shimano", "Dual Mechanical Disc", "V-Brakes / Alloy Caliper", "Alloy 6061 / Carbon Frame"]},
            "MTB Mountain Bike": {"Wheel Size": ["24 inch (Age 9–13)", "26 inch (Adult/Teen)", "27.5 inch (650B MTB)", "29 inch (29er MTB)", "17–18 inch Medium Frame", "19–21 inch Large Frame"], "Brakes & Gears": ["21-Speed Shimano", "24-Speed / 27-Speed", "Dual Mechanical Disc", "Hydraulic Disc Brakes", "Front Lockout Suspension", "Full Dual Suspension", "Alloy 6061 / Carbon Frame"]},
            "Hybrid / City Commuter": {"Wheel Size": ["26 inch (Adult/Teen)", "27.5 inch (650B MTB)", "700C Road / Hybrid", "17–18 inch Medium Frame", "19–21 inch Large Frame"], "Brakes & Gears": ["Single Speed", "6-Speed / 7-Speed Shimano", "21-Speed Shimano", "Dual Mechanical Disc", "V-Brakes / Alloy Caliper", "Alloy 6061 / Carbon Frame"]},
            "Electric Cycle (Pedal-Assist E-Bike)": {"Wheel Size": ["26 inch (Adult/Teen)", "27.5 inch (650B MTB)"], "Brakes & Gears": ["6-Speed / 7-Speed Shimano", "Dual Mechanical Disc", "Front Lockout Suspension", "Alloy 6061 / Carbon Frame"]},
        },
    },

    # 13. Healthcare & Medical
    "Medical devices": {
        "Device": {
            "Upper-Arm Digital BP Monitor": {"Power & Features": ["USB-C + AA Battery", "AC Power Adapter Included", "100-Reading Dual-User Memory", "WHO Hypertension Indicator", "Large Backlit LCD / OLED", "Voice Announcement (English/Hindi)", "3–5 Year Warranty"]},
            "Bluetooth Smart BP Monitor": {"Power & Features": ["USB-C + AA Battery", "Rechargeable Li-Ion Battery", "100-Reading Dual-User Memory", "WHO Hypertension Indicator", "Large Backlit LCD / OLED", "3–5 Year Warranty"]},
            "Glucometer + Test Strips": {"Power & Features": ["25 / 50 / 100 Glucometer Strips", "Large Backlit LCD / OLED", "3–5 Year Warranty"]},
            "Piston Compressor Nebulizer": {"Power & Features": ["AC Power Adapter Included", "Adult + Child Mask + Mouthpiece", "3–5 Year Warranty"]},
            "Portable Ultrasonic Mesh Nebulizer": {"Power & Features": ["USB-C + AA Battery", "Rechargeable Li-Ion Battery", "Adult + Child Mask + Mouthpiece"]},
            "Fingertip Pulse Oximeter": {"Power & Features": ["Large Backlit LCD / OLED"]},
            "Infrared Forehead Thermometer": {"Power & Features": ["Large Backlit LCD / OLED", "Voice Announcement (English/Hindi)"]},
            "Digital Clinical Thermometer": {"Power & Features": ["Large Backlit LCD / OLED"]},
            "TENS / EMS Pain Relief Massager": {"Power & Features": ["USB-C + AA Battery", "Rechargeable Li-Ion Battery"]},
            "Oxygen Concentrator (5 L)": {"Power & Features": ["AC Power Adapter Included", "Large Backlit LCD / OLED", "3–5 Year Warranty"]},
        },
    },

    # 20. Renewable Energy
    "Solar panels": {
        "Wattage": {
            "50W – 100W (12V)": {"Cell Type": ["Monocrystalline PERC", "Polycrystalline", "Flexible Marine/RV Panel", "Foldable Portable Solar Blanket"]},
            "150W – 200W": {"Cell Type": ["Monocrystalline PERC", "Polycrystalline", "Foldable Portable Solar Blanket"]},
            "250W – 335W": {"Cell Type": ["Monocrystalline PERC", "Polycrystalline", "25–30 Year Output Warranty"]},
            "400W – 450W": {"Cell Type": ["Mono PERC Half-Cut (144-Cell)", "N-Type TOPCon", "Bifacial Dual-Glass", "25–30 Year Output Warranty"]},
            "540W – 550W": {"Cell Type": ["Mono PERC Half-Cut (144-Cell)", "N-Type TOPCon", "Bifacial Dual-Glass", "DCR Made-in-India (PM Surya Ghar)", "Non-DCR Commercial", "25–30 Year Output Warranty"]},
            "575W – 600W": {"Cell Type": ["N-Type TOPCon", "Bifacial Dual-Glass", "Non-DCR Commercial", "25–30 Year Output Warranty"]},
            "1 kW Panel Set": {"Cell Type": ["Mono PERC Half-Cut (144-Cell)", "N-Type TOPCon", "DCR Made-in-India (PM Surya Ghar)", "25–30 Year Output Warranty"]},
            "2 kW Set": {"Cell Type": ["Mono PERC Half-Cut (144-Cell)", "N-Type TOPCon", "Bifacial Dual-Glass", "DCR Made-in-India (PM Surya Ghar)", "25–30 Year Output Warranty"]},
            "3 kW Rooftop Kit": {"Cell Type": ["Mono PERC Half-Cut (144-Cell)", "N-Type TOPCon", "Bifacial Dual-Glass", "DCR Made-in-India (PM Surya Ghar)", "25–30 Year Output Warranty"]},
            "5 kW Rooftop Kit": {"Cell Type": ["Mono PERC Half-Cut (144-Cell)", "N-Type TOPCon", "Bifacial Dual-Glass", "DCR Made-in-India (PM Surya Ghar)", "25–30 Year Output Warranty"]},
            "8 kW – 10 kW Commercial Kit": {"Cell Type": ["N-Type TOPCon", "Bifacial Dual-Glass", "Non-DCR Commercial", "25–30 Year Output Warranty"]},
        },
    },
}


# Generic keyword-matching fallback for any sub-category not explicitly mapped above,
# so Step 2 always narrows down to options relevant to the Step 1 selection.
_KEYWORD_HINTS: list[tuple[list[str], list[str]]] = [
    (["instant", "mini", "compact", "pocket", "travel", "portable", "handheld", "small"], ["1 ", "2 ", "3 ", "4 ", "5 ", "10 ", "15 ", "20 ", "30 ", "50 ", "100 ", "250 ", "500 ", "small", "xs", "s ", "cabin", "compact", "portable", "12v", "usb", "cordless"]),
    (["commercial", "heavy", "industrial", "jumbo", "large", "pro", "4k", "8k", "gaming"], ["15 ", "20 ", "25 ", "30 ", "50 ", "100 ", "500 ", "1 tb", "2 tb", "16 gb", "32 gb", "64 gb", "rtx", "heavy", "large", "xl", "xxl", "2000w", "2200w", "three phase"]),
    (["wireless", "cordless", "bluetooth", "wi-fi", "smart"], ["wi-fi", "bluetooth", "usb-c", "cordless", "li-ion", "battery", "app", "smart", "12v", "18v", "22v"]),
    (["organic", "herbal", "natural", "ayurvedic", "bio"], ["organic", "natural", "herbal", "chemical-free", "bio", "unpolished", "wood-pressed"]),
]


def build_rules_for(category_name: str, subcategory: str, specs: dict[str, list[str]]) -> dict[str, dict[str, dict[str, list[str]]]]:
    """Return explicit cascading rules if defined, otherwise smart keyword-based narrowing."""
    if (category_name, subcategory) in CATEGORY_SPEC_RULES:
        return CATEGORY_SPEC_RULES[(category_name, subcategory)]
    if subcategory in SPEC_RULES:
        return SPEC_RULES[subcategory]

    # Auto-derive relevant Step 2 subsets for any remaining sub-category
    keys = list(specs.keys())
    if len(keys) < 2:
        return {}
    g1, g2 = keys[0], keys[1]
    opts1, opts2 = specs[g1], specs[g2]
    if len(opts2) < 4:
        return {}

    derived: dict[str, dict[str, list[str]]] = {}
    for o1 in opts1:
        o1_l = o1.lower()
        matched: list[str] = []
        # 1. Direct token overlap (e.g. "100 ml" / "Laptop" / "Dog" / "Cotton")
        tokens = [t.strip("()/,-+") for t in o1_l.split() if len(t.strip("()/,-+")) >= 3]
        for o2 in opts2:
            o2_l = o2.lower()
            if any(t in o2_l for t in tokens):
                matched.append(o2)
        # 2. Semantic tier/size hints
        for k1_list, k2_list in _KEYWORD_HINTS:
            if any(k in o1_l for k in k1_list):
                for o2 in opts2:
                    if o2 not in matched and any(k in o2.lower() for k in k2_list):
                        matched.append(o2)
        # Keep only if it meaningfully narrows down (at least 2 and fewer than all)
        if 2 <= len(matched) < len(opts2):
            derived[o1] = {g2: matched}
    return {g1: derived} if derived else {}
