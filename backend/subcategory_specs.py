"""Product specification options for every sub-category.

Each sub-category maps to 2-4 specification fields (size, capacity, type,
wattage, material, etc.), and every specification field provides at least
10 distinct checkbox options so users can narrow down the exact product they
want before searching for top stores and online vendors.
"""
from __future__ import annotations

SUBCATEGORY_SPECS: dict[str, dict[str, list[str]]] = {
    # 1. Electronics & IT
    "Mobiles and smartphones": {
        "RAM": ["2 GB", "3 GB", "4 GB", "6 GB", "8 GB", "12 GB", "16 GB", "18 GB", "24 GB", "LPDDR5X High-Speed"],
        "Storage": ["32 GB", "64 GB", "128 GB", "256 GB", "512 GB", "1 TB", "2 TB", "Expandable MicroSD", "UFS 3.1", "UFS 4.0"],
        "Network & Connectivity": ["5G Dual SIM", "5G + eSIM", "4G LTE", "Wi-Fi 6 / 6E", "Wi-Fi 7", "NFC Tap-to-Pay", "Bluetooth 5.3+", "Dual VoLTE", "IR Blaster", "USB-C 3.2"],
        "Display & Camera": ["6.1-inch Compact AMOLED", "6.5-inch FHD+ AMOLED", "6.7-inch 120Hz AMOLED", "LTPO 120Hz OLED", "Foldable / Flip Display", "LCD / IPS 90Hz", "50 MP OIS Main Camera", "108 MP / 200 MP Camera", "Periscope Telephoto Zoom", "Gorilla Glass Victus"],
    },
    "Laptops and desktops": {
        "Type": ["Thin & Light Ultrabook", "Gaming Laptop", "Business Laptop", "2-in-1 Convertible Touch", "Creator / Workstation", "Student / Everyday Laptop", "Chromebook", "All-in-One Desktop", "Mini PC", "Tower Desktop PC"],
        "Processor": ["Intel Core i3", "Intel Core i5", "Intel Core i7", "Intel Core i9", "Intel Core Ultra 5 / 7", "AMD Ryzen 3", "AMD Ryzen 5", "AMD Ryzen 7", "AMD Ryzen 9", "Apple M2 / M3 / M4"],
        "RAM": ["4 GB DDR4", "8 GB DDR4", "8 GB DDR5", "16 GB DDR4", "16 GB DDR5", "16 GB Unified", "24 GB Unified", "32 GB DDR5", "64 GB Workstation", "Upgradeable Dual-Slot"],
        "Storage & Graphics": ["256 GB NVMe SSD", "512 GB NVMe SSD", "1 TB NVMe SSD", "2 TB NVMe SSD", "SSD + 1 TB HDD", "Integrated Intel Iris / UHD", "AMD Radeon Integrated", "NVIDIA RTX 3050 / 4050", "NVIDIA RTX 4060 / 4070", "NVIDIA RTX 4080 / 4090"],
    },
    "Tablets and accessories": {
        "Type": ["Wi-Fi Only Tablet", "5G / LTE Calling Tablet", "Drawing / Stylus Tablet", "Kids Learning Tablet", "E-Ink Reader", "2-in-1 Detachable Tablet", "Rugged Field Tablet", "Keyboard Folio Case", "Active Stylus / Apple Pencil", "USB-C Hub & Stand"],
        "Screen Size": ["7 inch", "8 inch", "8.3–8.7 inch", "10.1 inch", "10.9–11 inch", "11.5 inch", "12.4 inch", "12.9–13 inch", "14.6 inch Ultra", "120Hz OLED / Liquid Retina"],
        "Storage": ["32 GB", "64 GB", "128 GB", "256 GB", "512 GB", "1 TB", "2 TB", "Expandable up to 1 TB", "4 GB / 6 GB RAM", "8 GB / 16 GB RAM"],
    },
    "Televisions and home theatre": {
        "Screen Size / Type": ["24 inch", "32 inch", "40 inch", "43 inch", "50 inch", "55 inch", "65 inch", "75 inch", "85 inch+", "2.1 / 5.1 Soundbar & Home Theatre"],
        "Panel & Resolution": ["HD Ready (720p)", "Full HD (1080p)", "4K UHD LED", "4K QLED", "4K Mini-LED", "4K OLED", "8K UHD", "120Hz Gaming VRR", "Dolby Vision HDR10+", "Matte Anti-Glare"],
        "Smart OS & Audio": ["Google TV", "Android TV", "LG webOS", "Samsung Tizen", "Fire TV Built-in", "Dolby Atmos 40W+", "Dolby Digital Plus", "Wireless Subwoofer", "eARC HDMI 2.1", "Hands-Free Voice Control"],
    },
    "Cameras and photography": {
        "Camera Type": ["Full-Frame Mirrorless", "APS-C Mirrorless", "DSLR Camera", "Action Camera (GoPro/DJI)", "360-Degree Camera", "Vlogging Compact Camera", "Instant Print Camera", "Indoor Wi-Fi CCTV", "Outdoor Weatherproof CCTV", "Prime / Zoom Lens & Gimbal"],
        "Resolution & Sensor": ["12 MP Low-Light", "20 MP", "24 MP APS-C", "26 MP", "33 MP Full-Frame", "45 MP+ High-Res", "4K 30fps Video", "4K 60fps 10-bit", "5.3K / 8K Video", "5-Axis In-Body Stabilization"],
    },
    "Printers and networking": {
        "Device Type": ["Color Ink Tank Printer", "Mono Laser Printer", "Color Laser Printer", "Inkjet Cartridge Printer", "Thermal Label Printer", "Wi-Fi 5 Dual-Band Router", "Wi-Fi 6 AX Router", "Wi-Fi 6E / 7 Tri-Band", "Mesh Wi-Fi 2/3-Pack", "4G/5G SIM Router & Extender"],
        "Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Auto Duplex + ADF", "A3 Wide Format", "Wireless + Mobile App Print", "Ethernet LAN Port", "1200–1800 Mbps", "AX3000 (3000 Mbps)", "AX5400+ Gigabit", "20–35 PPM High Speed"],
    },
    "Smartwatches and wearables": {
        "Type": ["Bluetooth Calling Smartwatch", "AMOLED Fitness Watch", "GPS Multisport Watch", "WearOS / Apple Watch", "Hybrid Analog Smartwatch", "Slim Fitness Band", "Kids GPS Tracker Watch", "Senior SOS Health Watch", "Rugged Outdoor Tactical", "Smart Health Ring"],
        "Display Size": ["0.95–1.1 inch Band", "1.2 inch Compact", "1.32 inch Round", "1.43 inch Round AMOLED", "1.6 inch Square", "1.75–1.85 inch", "1.96 inch Large HD", "2.0+ inch Ultra", "Always-On Display (AOD)", "Sapphire Crystal Glass"],
        "Health & Durability": ["IP67 Splashproof", "IP68 Dust & Water", "5 ATM Swimproof", "10 ATM Dive-Ready", "SpO2 + 24/7 Heart Rate", "ECG + BP Trend", "Built-in Dual-Band GPS", "7–14 Day Battery", "30-Day Standby", "Wireless Magnetic Charging"],
    },
    "Computer components": {
        "Component": ["NVMe M.2 Gen4 SSD", "SATA 2.5-inch SSD", "DDR4 / DDR5 Desktop RAM", "Laptop SO-DIMM RAM", "Graphics Card (GPU)", "Desktop Processor (CPU)", "Motherboard", "Modular Power Supply (PSU)", "Liquid / Air CPU Cooler", "IPS / OLED PC Monitor"],
        "Capacity / Spec": ["500 GB SSD", "1 TB SSD", "2 TB / 4 TB SSD", "16 GB (2x8GB) RAM", "32 GB (2x16GB) DDR5", "8 GB VRAM (RTX 4060)", "12–16 GB VRAM (RTX 4070+)", "650W–850W 80+ Gold PSU", "24-inch 1080p 144Hz", "27-inch QHD / 4K IPS"],
    },

    # 2. Home Appliances
    "Refrigerators and freezers": {
        "Capacity": ["Under 100 L (Mini)", "165–190 Litres", "190–225 Litres", "240–275 Litres", "280–325 Litres", "340–395 Litres", "400–480 Litres", "500–590 Litres", "600+ Litres Jumbo", "100–300 L Deep Freezer"],
        "Door Type": ["Single Door Direct Cool", "Double Door Frost Free", "Convertible 5-in-1 / 8-in-1", "Triple Door", "Bottom Mount Freezer", "Side-by-Side", "French Door (4-Door)", "Mini Bar / Compact", "Glass Top Chest Freezer", "Hard Top Deep Freezer"],
        "Energy & Features": ["1 Star", "2 Star", "3 Star", "4 Star", "5 Star", "Digital Inverter Compressor", "Water & Ice Dispenser", "Stabilizer-Free Operation", "Toughened Glass Shelves", "Wi-Fi Smart ThinQ / AI"],
    },
    "Washing machines": {
        "Capacity": ["6 kg", "6.5 kg", "7 kg", "7.5 kg", "8 kg", "8.5 kg", "9 kg", "10 kg", "11–12 kg", "Washer + Dryer (8/5 kg)"],
        "Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic Twin Tub", "Washer Dryer Combo", "Built-In Front Load", "Compact / Portable Washer", "Steam Wash Hygiene", "In-Built Heater", "AI Direct Drive", "Hard Water Wash"],
        "Motor & Spin": ["Inverter Direct Drive", "BLDC Brushless Motor", "Universal Motor", "680–720 RPM", "800–1000 RPM", "1200 RPM", "1400 RPM", "5 Star Energy Rating", "Tub Clean Feature", "5–10 Year Motor Warranty"],
    },
    "Air conditioners": {
        "Capacity": ["0.8 Ton", "1 Ton", "1.2 Ton", "1.5 Ton", "1.8 Ton", "2 Ton", "2.2 Ton+", "Tower / Floor Standing", "Portable AC (1–1.5 Ton)", "Cassette Commercial AC"],
        "Type": ["Split Inverter AC", "Window Inverter AC", "Window Fixed-Speed AC", "Hot & Cold All-Weather", "Convertible 5-in-1 / 6-in-1", "Dual Inverter Compressor", "Heavy Duty (52°C–55°C)", "Smart Wi-Fi Voice AC", "Anti-Dust + PM 2.5 Filter", "Copper Condenser Coil"],
        "Star Rating": ["1 Star", "2 Star", "3 Star", "4 Star", "5 Star", "ISEER 3.8–4.2", "ISEER 4.5–5.0+", "R32 Eco Refrigerant", "Stabilizer-Free (130V–290V)", "10-Year Compressor Warranty"],
    },
    "Air coolers and fans": {
        "Type": ["Desert Air Cooler", "Personal / Room Cooler", "Tower Air Cooler", "Window Air Cooler", "Commercial Tent Cooler", "BLDC Ceiling Fan", "Standard Induction Ceiling Fan", "High-Speed Pedestal Fan", "Wall-Mounted / Exhaust Fan", "Tower / Bladeless Fan"],
        "Capacity / Sweep": ["12–20 Litres", "25–35 Litres", "40–55 Litres", "60–75 Litres", "80–100+ Litres", "900 mm (36-inch) Fan", "1200 mm (48-inch) Fan", "1400 mm (56-inch) Fan", "Honeycomb Cooling Pads", "Remote + Inverter Compatible"],
    },
    "Water purifiers": {
        "Purification": ["RO + UV + UF", "RO + UV + TDS Controller", "RO + UV + Mineral / Alkaline", "RO + UV + Copper + Zinc", "RO + Stainless Steel Tank", "UV + UF (For Low TDS < 200)", "UF + Activated Carbon", "Gravity / Non-Electric", "Hot + Cold + Ambient RO", "Commercial 25–50 LPH RO"],
        "Storage Capacity": ["5 Litres", "6 Litres", "7 Litres", "8 Litres", "9 Litres", "10 Litres", "12 Litres", "15 Litres", "20 Litres+", "Tankless Direct-Flow"],
        "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "Under-the-Sink", "Wall + Countertop Dual", "Detachable Storage Tank", "Digital TDS & Filter Alert", "Zero Water Wastage", "Food-Grade ABS Body", "304 Stainless Steel Tank", "1-Year Free Service"],
    },
    "Kitchen appliances": {
        "Appliance": ["Mixer Grinder (3/4 Jars)", "Juicer Mixer Grinder", "Cold Press Slow Juicer", "Solo / Grill Microwave", "Convection Microwave / OTG", "Digital Air Fryer", "Induction Cooktop", "Auto-Clean Kitchen Chimney", "Built-In Gas Hob", "12–14 Place Dishwasher"],
        "Capacity / Power": ["500W Motor", "750W Heavy Duty", "1000W+ Commercial", "1800W–2200W Induction", "20–23 Litres", "28–32 Litres", "40–60 Litres OTG", "4–6 Litres Air Fryer", "1200–1500 m³/hr Suction", "60 cm / 90 cm Chimney"],
    },
    "Vacuum cleaners": {
        "Type": ["Cordless Stick Vacuum", "Canister / Bagless", "Bagged Canister", "Robotic Vacuum & Mop", "Wet & Dry Drum Vacuum", "Handheld Car / Sofa Vacuum", "Carpet & Upholstery Washer", "2-in-1 Stick + Handheld", "Upright Deep Cleaner", "Industrial Heavy-Duty"],
        "Capacity / Suction": ["0.4–0.6 L Dustbin", "0.8–1.2 L Dustbin", "1.5–2.5 L Bagless", "8–10 L Wet & Dry", "15–20 L Wet & Dry", "21–30 L Heavy Duty", "15–25 kPa Stick Suction", "3000–5000 Pa Robotic", "6000+ Pa LiDAR Mapping", "HEPA H13 Filtration"],
        "Power": ["12V–18V Cordless", "22V–29V Li-Ion Cordless", "1000W–1200W", "1400W", "1600W", "1800W", "2000W", "2200W+", "40–60 min Runtime", "Auto-Empty Docking Station"],
    },
    "Geysers and heaters": {
        "Type": ["Vertical Storage Geyser", "Horizontal Storage Geyser", "Instant Water Geyser", "Gas Water Geyser", "Solar-Compatible Geyser", "Immersion Water Rod", "Oil-Filled Radiator (OFR)", "PTC Ceramic Fan Heater", "Quartz / Halogen Room Heater", "Carbon / Infrared Heater"],
        "Capacity / Wattage": ["1 Litre Instant", "3 Litres Instant", "5–6 Litres", "10 Litres", "15 Litres", "25 Litres", "35–50 Litres", "2000W Geyser / Heater", "3000W / 4500W Instant", "9-Fin / 11-Fin / 13-Fin OFR"],
        "Star Rating & Safety": ["3 Star", "4 Star", "5 Star", "8 Bar High-Rise Pressure", "Glass-Lined Inner Tank", "Copper Heating Element", "Auto Thermal Cut-off", "Shockproof ABS Outer Body", "Digital Temp Display", "Tip-Over Safety Switch"],
    },

    # 3. Fashion & Lifestyle
    "Men's clothing": {
        "Item": ["Formal Dress Shirt", "Casual Check / Solid Shirt", "Polo T-Shirt", "Crew-Neck T-Shirt", "Slim / Straight Jeans", "Chinos & Formal Trousers", "Cotton Kurta / Pyjama", "Nehru Jacket / Blazer", "Hoodie & Sweatshirt", "Track Pants & Joggers"],
        "Size": ["XS (36)", "S (38)", "M (40)", "L (42)", "XL (44)", "XXL (46)", "3XL (48)", "Waist 28–30", "Waist 32–34", "Waist 36–40"],
        "Fabric": ["100% Pure Cotton", "Supima / Giza Cotton", "Pure Linen", "Cotton-Linen Blend", "Stretch Denim", "Oxford / Twill", "Pique Knit", "Fleece / Terry", "Poly-Viscose Formal", "Wrinkle-Free Easy Care"],
    },
    "Women's clothing": {
        "Item": ["Straight / A-Line Kurti", "Kurta Set with Dupatta", "Anarkali / Festive Suit", "Western Top / Blouse", "Maxi / Midi Dress", "High-Waist Jeans / Jeggings", "Palazzo & Trousers", "Co-ord Set", "Shrug / Cardigan / Jacket", "Activewear / Leggings"],
        "Size": ["XXS (32)", "XS (34)", "S (36)", "M (38)", "L (40)", "XL (42)", "XXL (44)", "3XL (46)", "4XL (48)", "Free Size"],
        "Fabric": ["100% Pure Cotton", "Mulmul / Cambric Cotton", "Viscose Rayon", "Georgette", "Chiffon", "Chanderi Silk Blend", "Crepe", "Pure Linen", "Stretch Denim", "Ribbed Knit"],
    },
    "Kids' clothing": {
        "Age Group": ["0–6 Months", "6–12 Months", "1–2 Years", "2–3 Years", "4–5 Years", "6–7 Years", "8–9 Years", "10–11 Years", "12–13 Years", "14–16 Years (Teens)"],
        "Item": ["T-Shirts & Shorts Set", "Cotton Frock / Party Dress", "Boys Kurta Pyjama", "Girls Lehenga Choli", "Denim Jeans & Dungarees", "School Uniform / Polo", "Nightwear / Sleep Suit", "Sweater & Thermal Set", "Puffer Jacket / Hoodie", "Sports Tracksuit"],
    },
    "Sarees and ethnic wear": {
        "Fabric": ["Banarasi Katan Silk", "Kanjivaram Pure Silk", "Art / Tussar Silk", "Chanderi / Maheshwari", "Pure Cotton Handloom", "Linen Zari Saree", "Georgette Embroidered", "Chiffon Printed", "Organza Floral", "Net / Sequins Partywear"],
        "Occasion & Style": ["Bridal / Wedding Heavy", "Reception / Sangeet", "Festive Puja Wear", "Office / Formal Wear", "Daily Casual Cotton", "Ready-to-Wear Pre-Draped", "Lehenga Choli Set", "Sharara / Gharara Suit", "Anarkali Gown", "With Unstitched Blouse"],
    },
    "Footwear": {
        "Category": ["Men's Running Shoes", "Men's Casual Sneakers", "Men's Formal Oxford / Derby", "Men's Loafers / Mules", "Men's Sandals & Floaters", "Women's Running / Walking", "Women's Heels & Wedges", "Women's Flats & Mojaris", "Ethnic Juttis / Kolhapuri", "Trekking & Safety Boots"],
        "Size (UK/India)": ["UK 4", "UK 5", "UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11", "UK 12", "Memory Foam / Wide Fit"],
    },
    "Watches": {
        "Type": ["Analog Quartz", "Automatic Mechanical", "Chronograph", "Minimalist Dress Watch", "Dive / Tactical Watch", "Digital Sports", "Ana-Digi", "Solar Powered", "Smart Hybrid", "Couple Watch Set"],
        "Strap Material": ["Stainless Steel Bracelet", "Two-Tone Metal", "Mesh / Milanese Strap", "Genuine Leather", "Vegan / PU Leather", "Silicone / Rubber", "Resin", "Nylon / NATO Strap", "Ceramic Strap", "Rose Gold / Gold Plated"],
        "For & Water Resistance": ["Men", "Women", "Unisex", "Boys / Girls", "30m Splash Resistant", "50m Everyday", "100m Swim-Ready", "200m Diver", "Sapphire Glass", "Mineral Glass"],
    },
    "Handbags and luggage": {
        "Type": ["Women's Tote Bag", "Structured Handbag / Satchel", "Sling / Crossbody Bag", "Clutch / Party Potli", "Hobo / Shoulder Bag", "Laptop Briefcase / Messenger", "Weekender Duffel Bag", "Cabin Tote", "Wallet & Cardholder", "3-Piece Handbag Combo"],
        "Material & Size": ["Full-Grain Genuine Leather", "Vegan / PU Leather", "Canvas / Cotton", "Waterproof Nylon", "Jute / Handloom", "Compact / Mini", "Medium Everyday", "Large (Fits 14–15\" Laptop)", "Zipper + Magnetic Closure", "Detachable Sling Strap"],
    },
    "Jewellery and accessories": {
        "Item": ["Choker / Collar Necklace", "Long Haram / Rani Haar", "Pendant Chain", "Jhumkas & Chandbalis", "Stud & Drop Earrings", "Bangles & Kada Set", "Bracelet / Anklet", "Polarized Sunglasses", "Genuine Leather Belt", "Hair Clips & Brooches"],
        "Style & Finish": ["Traditional Kundan / Polki", "Temple Matte Gold", "American Diamond (AD)", "Oxidised German Silver", "Rose Gold Plated", "Meenakari Enamel", "Pearl & Beaded", "Minimalist Everyday", "Anti-Tarnish Stainless Steel", "UV400 Eyewear"],
    },

    # 4. Grocery & Food
    "Rice, wheat and grains": {
        "Product": ["Aged Basmati Rice", "Sona Masoori Rice", "Kolam / Ponni Raw Rice", "Idli / Parboiled Rice", "Brown / Red Matta Rice", "Chakki Fresh Whole Wheat Atta", "Multigrain Atta", "Ragi / Jowar / Bajra Flour", "Foxtail / Little Millets", "Rolled Oats / Quinoa"],
        "Pack Size": ["500 g", "1 kg", "2 kg", "5 kg", "10 kg", "20 kg", "25 kg", "30 kg Bag", "Organic Certified", "Vacuum-Sealed Pack"],
    },
    "Pulses and lentils": {
        "Variety": ["Unpolished Toor Dal", "Yellow Moong Dal", "Green Moong Whole", "Masoor Dal (Red)", "Chana Dal", "Urad Dal (Split / Gota)", "Kabuli Chana", "Kala Chana", "Kashmiri / Chitra Rajma", "Mixed Panchratna Dal"],
        "Pack Size": ["250 g", "500 g", "1 kg", "2 kg", "3 kg", "5 kg", "10 kg", "25 kg Bulk", "Organic Unpolished", "High-Protein Pack"],
    },
    "Edible oils and ghee": {
        "Type": ["Refined Sunflower Oil", "Kachi Ghani Mustard Oil", "Cold-Pressed Groundnut Oil", "Cold-Pressed Sesame / Gingelly", "Extra Virgin Olive Oil", "Rice Bran Oil", "Virgin Coconut Oil", "Pure A2 Cow Bilona Ghee", "Pure Buffalo Ghee", "Vanaspati / Blended Oil"],
        "Pack Size": ["200 ml", "500 ml", "1 Litre Pouch", "1 Litre Bottle/Jar", "2 Litres", "5 Litre Jar", "15 Litre Tin", "15 kg Tin", "Glass Bottle Pack", "Wood-Pressed (Chekku)"],
    },
    "Spices and masalas": {
        "Type": ["Turmeric (Haldi) Powder", "Kashmiri / Guntur Chilli Powder", "Coriander (Dhania) Powder", "Cumin (Jeera) & Black Pepper", "Green Cardamom / Cloves / Cinnamon", "Garam Masala", "Biryani / Pulao Masala", "Sambar / Rasam Powder", "Pav Bhaji / Chaat Masala", "Whole Dry Red Chillies & Hing"],
        "Pack Size": ["50 g", "100 g", "200 g", "250 g", "500 g", "1 kg", "2 kg", "5 kg Catering Pack", "Airtight Jar / Sprinkler", "Organic Single-Origin"],
    },
    "Snacks and beverages": {
        "Product": ["Assam CTC / Leaf Tea", "Darjeeling / Green Tea", "Instant / Filter Coffee", "Roasted Almonds & Cashews", "Raisins, Walnuts & Pistachios", "Bhujia / Namkeen / Mixture", "Makhana (Roasted Foxnuts)", "Digestive & Butter Biscuits", "Dark Chocolate & Bars", "Cold-Pressed Fruit Juices"],
        "Pack Size": ["100 g", "200 g", "250 g", "400 g", "500 g", "750 g", "1 kg", "2 kg Bulk", "Pack of 6 / 12", "Sugar-Free / Roasted"],
    },
    "Dairy products": {
        "Product": ["Full Cream / Toned Milk", "A2 Gir Cow Milk", "Fresh Malai Paneer", "High-Protein Tofu", "Salted / Unsalted Butter", "Mozzarella & Cheddar Cheese", "Dahi / Thick Curd", "Greek Yogurt", "Fresh Cream & Khoya", "Buttermilk / Lassi"],
        "Pack Size": ["100 g", "200 g", "250 ml", "400 g", "500 g", "500 ml", "1 kg", "1 Litre", "2 Litre Value Pack", "UHT Tetra Pak"],
    },
    "Fruits and vegetables": {
        "Type": ["Daily Cooking Veggies (Onion/Potato/Tomato)", "Fresh Leafy Greens", "Exotic Veggies (Broccoli/Zucchini/Bell Pepper)", "Seasonal Apples & Pomegranates", "Bananas & Papaya", "Alphonso / Seasonal Mangoes", "Citrus (Oranges/Sweet Lime)", "Berries & Avocados", "Hydroponic Residue-Free", "Cut & Ready-to-Cook Packs"],
        "Pack Size": ["250 g", "500 g", "1 kg", "2 kg", "3 kg", "5 kg", "1 Dozen", "Weekly Veggie Basket", "Family Fruit Box", "Organic Certified"],
    },
    "Packaged and organic foods": {
        "Product": ["Raw Forest / Multiflora Honey", "Organic Jaggery Powder / Cubes", "Muesli & Granola", "Rolled / Masala Oats", "Unsweetened Peanut Butter", "Pasta, Noodles & Vermicelli", "Ready-to-Eat Curries / Mixes", "Fruit Jam & Spreads", "Apple Cider Vinegar", "Protein & Energy Bars"],
        "Pack Size": ["150 g", "250 g", "340 g", "400 g", "500 g", "750 g", "1 kg", "1.5 kg", "2 kg Family Pack", "No Added Sugar / Preservatives"],
    },

    # 5. Beauty & Personal Care
    "Skincare": {
        "Product": ["Vitamin C / Niacinamide Serum", "Salicylic / Hyaluronic Serum", "SPF 50 PA++++ Sunscreen", "Gel / Ceramide Moisturiser", "Gentle Foaming Face Wash", "Micellar Water / Cleansing Balm", "Under-Eye Cream", "Clay / Sheet Face Mask", "Lip Balm with SPF", "AHA/BHA Chemical Exfoliant"],
        "Skin Type": ["Oily & Acne-Prone", "Dry & Dehydrated", "Combination", "Sensitive / Fragrance-Free", "Normal Skin", "Mature / Anti-Aging", "Hyperpigmentation / Tan", "All Skin Types", "Dermatologist Tested", "Non-Comedogenic"],
        "Size": ["15 ml", "30 ml", "50 ml / 50 g", "75 ml", "100 ml / 100 g", "150 ml", "200 ml", "250 ml", "400 ml", "Travel / Value Combo"],
    },
    "Haircare": {
        "Product": ["Anti-Hair Fall Shampoo", "Anti-Dandruff Shampoo", "Sulfate-Free Mild Shampoo", "Onion / Rosemary Hair Oil", "Bhringraj / Coconut Hair Oil", "Deep Conditioning Hair Mask", "Leave-In Conditioner", "Anti-Frizz Hair Serum", "Scalp Scrub / Tonic", "Heat Protectant Spray"],
        "Concern": ["Hair Fall & Thinning", "Dandruff & Flaky Scalp", "Dry & Frizzy Hair", "Damaged / Split Ends", "Color-Treated Hair", "Oily Scalp", "Curly / Wavy Hair", "Premature Greying", "Volume & Shine", "All Hair Types"],
        "Size": ["50 ml", "100 ml", "150 ml", "200 ml", "250 ml", "340 ml", "400 ml", "500 ml", "650 ml", "1 Litre Salon Pack"],
    },
    "Cosmetics and makeup": {
        "Product": ["Liquid / Stick Foundation", "Full-Coverage Concealer", "Compact / Loose Setting Powder", "BB / CC Cream", "Liquid / Bullet Lipstick", "Lip Gloss & Tint", "Smudge-Proof Kajal / Eyeliner", "Volumizing Mascara", "Eyeshadow Palette", "Makeup Primer & Setting Spray"],
        "Finish & Formula": ["Matte Long-Stay", "Dewy / Glass-Skin", "Satin / Velvet", "Waterproof 24-Hour", "Transfer-Proof", "SPF Infused", "Fair / Light Shade", "Medium / Warm Shade", "Dusky / Deep Shade", "Vegan & Cruelty-Free"],
    },
    "Perfumes": {
        "Concentration": ["Extrait de Parfum", "Eau de Parfum (EDP)", "Eau de Toilette (EDT)", "Eau de Cologne (EDC)", "Alcohol-Free Attar Oil", "Body Mist", "Deodorant Spray", "Roll-On Deodorant", "Solid Perfume", "Discovery Gift Set"],
        "Volume": ["10 ml Pocket", "15 ml", "20 ml", "30 ml", "50 ml", "75 ml", "100 ml", "125 ml", "150 ml", "200 ml"],
        "For & Fragrance Family": ["Men", "Women", "Unisex", "Woody & Oud", "Fresh / Aquatic / Citrus", "Floral & Rose", "Sweet / Vanilla / Gourmand", "Spicy & Oriental", "Long-Lasting (8+ hrs)", "Office / Daily Wear"],
    },
    "Personal hygiene": {
        "Product": ["Sonic Electric Toothbrush", "Water Flosser / Oral Irrigator", "Sanitary Pads (XL/XXL)", "Menstrual Cup & Wash", "Intimate Hygiene Wash", "Liquid Handwash", "Alcohol Hand Sanitizer", "Cotton Buds & Pads", "Deodorant Roll-On", "Foot Care & Anti-Chafing"],
        "Pack Size": ["Single Unit", "2-Pack", "3-Pack", "4-Pack", "10–15 Count", "30–40 Count", "50+ Value Pack", "250 ml", "500 ml Refill", "1 Litre+ Family Refill"],
    },
    "Grooming products": {
        "Product": ["Beard & Stubble Trimmer", "All-in-One Multi-Groomer", "3-Blade Foil / Rotary Shaver", "Nose & Ear Trimmer", "Women's Epilator / Trimmer", "Ionic Hair Dryer", "Ceramic Hair Straightener", "Curling Iron / Hot Brush", "Manual Razor + Cartridges", "Beard Oil & Wash Kit"],
        "Power / Runtime": ["45 min Cordless", "60 min Cordless", "90 min Cordless", "120+ min Li-Ion", "USB-C Fast Charge", "Corded + Cordless", "1200W Compact Dryer", "1800W–2200W Salon Dryer", "Waterproof Wet & Dry", "Self-Sharpening Titanium Blades"],
    },
    "Bath and body care": {
        "Product": ["Hydrating Body Wash", "Exfoliating Shower Gel", "Deep Moisture Body Lotion", "Shea / Cocoa Body Butter", "Handmade Glycerin Soap", "Ayurvedic Herbal Soap", "Coffee / Walnut Body Scrub", "Bath Salts & Bombs", "Hand & Foot Cream", "Loofah & Bath Brush"],
        "Size": ["100 g / 100 ml", "150 ml", "200 ml", "250 ml", "300 ml", "400 ml", "500 ml", "750 ml", "1 Litre", "Pack of 4 / 6 Soaps"],
    },

    # 6. Home & Furniture
    "Sofas and living room furniture": {
        "Type": ["2-Seater Loveseat", "3-Seater Sofa", "3+1+1 Sofa Set", "L-Shaped Sectional Sofa", "Sofa-Cum-Bed", "Single-Seater Recliner", "3-Seater Recliner", "Wooden Coffee / Center Table", "TV Entertainment Unit", "Accent Lounge Chair & Ottoman"],
        "Material": ["Solid Sheesham Wood", "Solid Teak Wood", "Engineered Wood", "Velvet / Suede Fabric", "Jute / Chenille Fabric", "Genuine Leather", "Leatherette / Faux Leather", "High-Density Foam", "Pocket Spring Cushion", "Powder-Coated Metal Frame"],
    },
    "Beds and mattresses": {
        "Size": ["Single (72x36 in)", "Single Long (75x36 in)", "Diwan (72x48 in)", "Double (72x48 in)", "Queen (78x60 in)", "Queen Short (75x60 in)", "King (78x72 in)", "King Long (84x72 in)", "Custom Size", "Bunk / Trundle Bed"],
        "Product": ["Orthopedic Memory Foam Mattress", "Natural Latex Mattress", "Pocket Spring Mattress", "Bonnell Spring Mattress", "Coir + Foam Firm Mattress", "Dual-Comfort Flip Mattress", "Box-Storage Wooden Bed", "Hydraulic Storage Bed", "Poster / Platform Bed", "Foldable Guest Bed"],
        "Thickness & Material": ["4 inch", "5 inch", "6 inch", "8 inch", "10 inch", "12 inch", "Solid Sheesham / Teak", "Engineered Wood", "Upholstered Fabric", "Metal Frame"],
    },
    "Dining furniture": {
        "Seating": ["2-Seater Bistro Set", "4-Seater Dining Set", "6-Seater Dining Set", "8-Seater Family Set", "Extendable 4-to-6 Set", "Dining Table with Bench", "Round Dining Table", "Dining Table Only", "Set of 4 Dining Chairs", "Crockery / Bar Cabinet"],
        "Material": ["Solid Sheesham Wood", "Solid Teak / Mango Wood", "Acacia Wood", "Italian / Onyx Marble Top", "Tempered Glass Top", "Ceramic / Sintered Stone", "Wrought Iron / Steel", "Cane / Rattan Back", "Cushioned Fabric Chairs", "Honey / Walnut / Teak Finish"],
    },
    "Kitchen storage": {
        "Type": ["Airtight Plastic Container Set", "Borosilicate Glass Containers", "Stainless Steel Dabba Set", "12/16-Jar Revolving Spice Rack", "Oil Dispenser Bottle Set", "Fridge Organizer Bins", "2/3-Tier Dish Drying Rack", "4-Tier Vegetable Trolley", "Wall-Mounted Utensil Stand", "Insulated Lunch Box & Flask"],
        "Set Size": ["Single Large Bin", "Set of 3", "Set of 4", "Set of 6", "Set of 8", "Set of 12", "Set of 16", "Set of 18", "Set of 24", "30+ Piece Mega Pantry Set"],
    },
    "Home décor": {
        "Item": ["Designer Wall Clock", "Framed Wall Art / Canvas", "Decorative Wall Mirror", "Ceramic Flower Vases", "Indoor Planters & Stands", "Tabletop Brass / Resin Idol", "Water Fountain Showpiece", "Fairy / String Lights", "Macrame Wall Hanging", "Key Holder & Floating Shelves"],
        "Material": ["Wrought Iron / Metal", "Solid Mango / Sheesham Wood", "Glazed Ceramic", "Polyresin", "Brass / Copper", "Terracotta", "Beveled Glass", "Engineered Wood", "Handwoven Cotton / Jute", "Antique Gold / Matte Black"],
    },
    "Lighting": {
        "Type": ["LED Bulb Pack", "LED Batten / Tube Light", "Recessed Ceiling Panel", "Surface LED Downlight", "Modern Chandelier / Pendant", "Wall Sconce Light", "Smart Wi-Fi RGB Bulb", "Smart LED Strip Light", "Floor Standing Lamp", "Study / Bedside Table Lamp"],
        "Wattage & Tone": ["5W – 7W", "9W – 10W", "12W – 15W", "18W – 20W", "22W – 24W", "36W – 40W+", "Warm White (3000K)", "Natural White (4000K)", "Cool Daylight (6500K)", "3-in-1 / 16M RGB Dimmable"],
    },
    "Curtains and furnishings": {
        "Item": ["Blackout Window Curtains", "Blackout Door Curtains", "Sheer Lace Curtains", "Cotton Bedsheet + 2 Pillow Covers", "Fitted Elastic Bedsheet", "Microfiber Comforter / Dohar", "Cushion Cover Set (16x16)", "Anti-Skid Floor Runner / Rug", "Sofa Throw & Cover", "Waterproof Mattress Protector"],
        "Size": ["5 ft Window", "7 ft Standard Door", "9 ft Long Door", "Single Bed", "Double / Queen Bed", "King Bed", "Super King", "Pack of 2 Curtains", "Pack of 4 Curtains", "Set of 5 Cushion Covers"],
    },
    "Bathroom accessories": {
        "Item": ["Rain Overhead Shower", "Handheld Health Faucet", "Wall Mixer / Diverter", "Self-Adhesive Corner Shelf", "Stainless Steel Towel Rod", "Soap Dispenser & Tumbler Set", "Anti-Slip Bath Mat", "LED Bathroom Vanity Mirror", "Laundry Hamper Basket", "Toilet Brush & Holder"],
        "Material": ["304 Grade Stainless Steel", "Heavy Brass Chrome", "Matte Black Aluminium", "ABS Unbreakable Plastic", "Tempered Glass", "Silicone / Microfiber", "Bamboo / Wood Accent", "Ceramic", "Drill-Free Suction / Adhesive", "Rustproof 10-Year Finish"],
    },

    # 7. Industrial, Hardware & Electrical
    "Power tools": {
        "Tool": ["Cordless Drill / Driver", "Hammer Impact Drill", "Angle Grinder (4-inch)", "Circular Saw", "Jigsaw", "Orbital Sander", "High-Pressure Car Washer", "Hot Air Heat Gun", "Rotary Hammer (SDS)", "Electric Wood Planer / Router"],
        "Power": ["12V Cordless", "18V / 20V Brushless", "350W – 450W", "500W – 650W", "750W – 850W", "900W – 1100W", "1200W – 1500W", "1600W – 2000W+", "100–130 Bar Pressure", "With Tool Kit Case"],
    },
    "Hand tools": {
        "Type": ["Open-End / Ring Spanner Set", "Ratchet Socket Set", "Precision Screwdriver Kit", "Combination & Nose Pliers", "Adjustable Pipe Wrench", "Claw / Ball-Peen Hammer", "Measuring Tape (5m / 8m)", "Laser Distance / Spirit Level", "Hex Allen Key Set", "Complete Home Tool Box"],
        "Pieces": ["6–8 Pieces", "10–12 Pieces", "16–20 Pieces", "24–32 Pieces", "40–46 Pieces", "50–65 Pieces", "75–90 Pieces", "100–120 Pieces", "150+ Piece Pro Kit", "Chrome Vanadium Steel"],
    },
    "Electrical equipment": {
        "Product": ["MCB (Single / Double Pole)", "RCCB / ELCB Breaker", "Distribution Board (DB)", "AC / Fridge Voltage Stabilizer", "Mainline Home Stabilizer", "FR/FRLS Copper House Wire", "Pure Sine Wave Inverter", "Online / Offline UPS", "Modular Switches & Sockets", "Heavy-Duty Extension Board"],
        "Capacity": ["6A – 16A", "25A – 32A", "40A – 63A", "1 kVA – 2 kVA", "3 kVA – 4 kVA", "5 kVA – 10 kVA", "1.0 sq mm – 1.5 sq mm", "2.5 sq mm – 4.0 sq mm", "6.0 sq mm+", "90m Coil"],
    },
    "Plumbing materials": {
        "Product": ["CPVC Hot & Cold Pipes", "UPVC Cold Water Pipes", "SWR Drainage Pipes", "Self-Priming Monoblock Pump", "Openwell Submersible Pump", "Borewell Submersible Pump", "Pressure Booster Pump", "Brass Ball / Gate Valves", "3-Layer / 4-Layer Water Tank", "PTMT / Brass Bib Cocks"],
        "Capacity / Size": ["0.5 HP Pump", "1 HP Pump", "1.5 HP Pump", "2 HP+ Pump", "500 Litre Tank", "1000 Litre Tank", "2000 Litre Tank", "1/2 inch (15 mm)", "3/4 inch – 1 inch", "1.5 inch – 4 inch"],
    },
    "Building materials": {
        "Product": ["Integral Waterproofing Liquid", "Terrace Elastomeric Coating", "BWR Plywood (710 Grade)", "Marine BWP Plywood", "HDHMR / MDF Board", "Tile Adhesive (Polymer)", "Epoxy Tile Grout", "Silicone Sealant & PU Foam", "SS Mortise Door Lock", "Hydraulic Door Closer & Hinges"],
        "Grade & Size": ["MR Commercial Grade", "BWR Moisture Resistant", "BWP Marine Grade", "6 mm / 9 mm", "12 mm", "18 mm / 19 mm", "8x4 ft Standard Sheet", "1 Litre / 5 Litre", "20 Litre Bucket", "ISI / IS:710 Certified"],
    },
    "Safety equipment": {
        "Item": ["Steel-Toe Safety Shoes", "Composite-Toe Shoes", "HDPE Safety Helmet", "Full-Body Safety Harness", "ABC Dry Powder Extinguisher", "CO2 Fire Extinguisher", "3M / N95 Respirator Mask", "Leather / Kevlar Welding Gloves", "Reflective High-Vis Jacket", "Safety Goggles & Ear Muffs"],
        "Capacity / Standard": ["1 kg Car Extinguisher", "2 kg ABC", "4 kg ABC", "6 kg ABC", "9 kg / Trolley", "Size UK 6–7", "Size UK 8–9", "Size UK 10–11", "ISI / BIS Certified", "EN ISO 20345 / CE"],
    },
    "Industrial machinery": {
        "Machine": ["Piston Air Compressor", "Screw Air Compressor", "Oil-Free Silent Compressor", "Inverter ARC Welding (IGBT)", "MIG / TIG Welding Machine", "Benchtop / Pillar Drill", "Cut-Off Chop Saw", "Hydraulic Pallet Truck", "Bench Lathe / Milling", "Silent Diesel Generator"],
        "Capacity": ["1 HP – 2 HP (24–50 L)", "3 HP – 5 HP (100–200 L)", "7.5 HP – 10 HP+", "200A Single Phase", "250A – 300A", "400A Three Phase", "2 Ton – 3 Ton Pallet", "5 kVA – 7.5 kVA", "10 kVA – 15 kVA", "20 kVA – 62.5 kVA"],
    },
    "Solar equipment": {
        "Product": ["PWM Solar Charge Controller", "MPPT Solar Charge Controller", "Tinned Copper Solar DC Cable", "MC4 Connectors & Y-Branch", "ACDB / DCDB Protection Box", "All-in-One Solar Street Light", "Solar Garden / Flood Light", "GI Galvanized Mounting Rail", "Earthing Rod & Lightning Arrester", "Solar Hybrid Kit"],
        "Capacity": ["10A – 20A", "30A – 40A", "50A – 80A MPPT", "4 sq mm Cable", "6 sq mm Cable", "15W – 30W Light", "50W – 100W Street Light", "1 kW – 2 kW Structure", "3 kW – 5 kW Structure", "IP65 Weatherproof"],
    },

    # 8. Agriculture & Farming
    "Seeds and saplings": {
        "Crop Type": ["Hybrid Tomato / Chilli Seeds", "Okra / Brinjal / Gourds", "Leafy Spinach / Coriander", "Hybrid Paddy / Rice Seeds", "Wheat / Maize Seeds", "Soybean / Groundnut", "Grafted Mango / Guava Sapling", "Coconut / Banana Tissue", "Marigold / Flower Seeds", "Napier / Berseem Fodder"],
        "Pack Size": ["10 g", "50 g", "100 g", "250 g", "500 g", "1 kg", "2 kg", "5 kg", "10 kg – 25 kg", "Live Sapling (Pack of 2–5)"],
    },
    "Fertilizers": {
        "Type": ["Organic Vermicompost", "Neem Cake Powder", "Cow Dung Manure", "NPK 19:19:19 Water Soluble", "NPK 00:52:34 / 13:00:45", "DAP / Urea Granular", "Seaweed Extract Liquid", "Humic & Fulvic Acid", "Chelated Micronutrient Mix", "Rhizobium / PSB Bio-Fertilizer"],
        "Pack Size": ["250 ml / 250 g", "500 ml / 500 g", "1 kg / 1 Litre", "2 kg", "5 kg", "10 kg", "20 kg", "25 kg", "45 kg / 50 kg Bag", "IFFCO / Drip-Grade"],
    },
    "Crop protection products": {
        "Type": ["Cold-Pressed Neem Oil", "Systemic Insecticide", "Contact Insecticide", "Broad-Spectrum Fungicide", "Trichoderma Bio-Fungicide", "Pre-Emergence Herbicide", "Post-Emergence Herbicide", "Yellow & Blue Sticky Traps", "Pheromone Lures & Traps", "Plant Growth Regulator (PGR)"],
        "Pack Size": ["50 ml / 50 g", "100 ml / 100 g", "250 ml / 250 g", "500 ml / 500 g", "1 Litre / 1 kg", "2 Litres", "5 Litres", "10 Litres", "Pack of 10–20 Traps", "Organic / Bio-Certified"],
    },
    "Irrigation equipment": {
        "System": ["Inline Drip Irrigation Kit", "Online Dripper Kit", "Mini / Micro Sprinkler", "Brass Impact Rain Sprinkler", "HDPE Pipe Roll", "Lay-Flat Delivery Pipe", "Screen / Disc Water Filter", "Venturi Fertilizer Injector", "Automatic Wi-Fi Water Timer", "Rain Gun Sprinkler"],
        "Coverage": ["Kitchen Garden (50 Plants)", "0.25 Acre Kit", "0.5 Acre Kit", "1 Acre Kit", "2 Acre Kit", "5 Acre Farm Kit", "16 mm Lateral (100m–500m)", "20 mm / 32 mm Pipe", "63 mm / 75 mm HDPE", "1.5–2 inch Rain Gun"],
    },
    "Agricultural machinery": {
        "Machine": ["Manual Hand Seeder", "Battery Knapsack Sprayer", "2-in-1 Battery + Manual", "HTP Petrol Power Sprayer", "Backpack Brush Cutter", "Side-Pack 4-Stroke Cutter", "Mini Power Weeder / Tiller", "Heavy Diesel Power Tiller", "Electric Chaff Cutter", "Portable Paddy / Maize Thresher"],
        "Capacity / Engine": ["12 L Sprayer", "16 L Sprayer", "18–20 L Dual Pump", "25cc – 35cc", "52cc 2-Stroke", "35cc – 50cc 4-Stroke", "2 HP – 3 HP Electric", "5 HP – 7 HP Petrol", "9 HP – 12 HP Diesel", "With Weeder & Paddy Blade"],
    },
    "Farm tools": {
        "Tool": ["Bypass Pruning Secateurs", "Telescopic Lopper / Saw", "Digital Soil pH & Moisture Meter", "3-in-1 NPK Soil Tester", "Forged Steel Spade / Phawda", "Hand Hoe / Khurpi Set", "Serrated Sickle", "Grafting Knife & Tape", "HDPE Tarpaulin Sheet", "Harvesting Crate & Bag"],
        "Size": ["6–8 inch Handheld", "18–24 inch Long Handle", "4–5 ft Wooden Handle", "6x9 ft Tarpaulin", "12x15 ft Tarpaulin", "18x24 ft Heavy 200 GSM", "25 kg Crate", "50 kg Crate", "High-Carbon Tempered Steel", "UV Stabilized Waterproof"],
    },
    "Animal feed": {
        "Livestock": ["Dairy Cow Feed", "Buffalo Milk-Booster Feed", "Calf Starter Feed", "Broiler Starter / Finisher", "Layer Poultry Feed", "Goat & Sheep Pellets", "Floating Fish Feed (2mm/4mm)", "Sinking Carp Feed", "Mineral Mixture & Calcium", "Silage / Dry Fodder Bales"],
        "Pack Size": ["1 kg", "2 kg", "5 kg", "10 kg", "20 kg", "25 kg", "30 kg", "40 kg", "50 kg Gunny/PP Bag", "20%–32% High Protein"],
    },
    "Greenhouse equipment": {
        "Item": ["200 Micron UV Polyhouse Film", "35% Green Shade Net", "50% Shade Net", "75% / 90% Shade Net", "Insect-Proof 40 Mesh Net", "4-Way Fogger / Mist Kit", "Seedling Pro Trays (98/104 Cell)", "Cocopeat 5 kg Block", "Mulching Film (25/30 Micron)", "Polyhouse Spring & Profile"],
        "Size": ["3m x 10m", "3m x 25m", "3m x 50m Roll", "4.5m x 50m", "7m x 50m", "1.2m x 400m Mulch", "Pack of 10 Trays", "Pack of 50 Trays", "Pack of 100 Trays", "UV Stabilized 5-Year"],
    },

    # 9. Automotive
    "Cars and two-wheelers": {
        "Vehicle Type": ["Low-Speed Electric Scooter", "High-Speed EV Scooter", "Electric Motorcycle", "100cc–110cc Commuter", "125cc–160cc Sports Commuter", "200cc–350cc Cruiser/ADV", "400cc+ Performance Bike", "CNG / Petrol Hatchback", "Compact SUV / Sedan", "Electric Car (EV)"],
        "Fuel / Range": ["60–80 km EV Range", "100–125 km EV Range", "140–180+ km EV Range", "300–450+ km Car EV", "Petrol (BS6 Phase 2)", "Factory-Fitted CNG", "Strong Hybrid", "Mild Hybrid", "Automatic / AMT / CVT", "Manual 5/6-Speed"],
    },
    "Spare parts": {
        "Part": ["Front / Rear Brake Pads", "Brake Disc Rotor", "Engine Air Filter", "Oil & Fuel Filter", "Clutch Plate & Cable", "Chain & Sprocket Kit", "LED Headlight Bulb (H4/H7)", "Iridium Spark Plug", "Shock Absorber / Suspension", "Wiper Blades & Horn"],
        "Vehicle": ["Scooter (Activa/Jupiter/EV)", "100–160cc Bike", "Royal Enfield / 350cc+", "Hatchback Car", "Sedan / Compact SUV", "Diesel SUV", "OEM Genuine Part", "Aftermarket Heavy-Duty", "Front Position", "Rear Position"],
    },
    "Tyres and batteries": {
        "Product": ["Car Tubeless Tyre", "SUV / All-Terrain Tyre", "Motorcycle Tubeless Tyre", "Scooter Tubeless Tyre", "Car Starter Battery", "SUV / Inverter Battery", "Two-Wheeler VRLA Battery", "EV Lithium Battery Pack", "Puncture Repair Kit", "Alloy Wheel Rim"],
        "Size / Capacity": ["12–13 inch", "14 inch", "15 inch", "16 inch", "17–18 inch", "90/90-12 / 100/90-17", "2.5Ah – 5Ah (2W)", "7Ah – 9Ah (2W)", "35Ah – 45Ah (Car)", "55Ah – 75Ah (SUV/Sedan)"],
    },
    "Lubricants": {
        "Type": ["Fully Synthetic 5W-30", "Fully Synthetic 5W-40", "Semi-Synthetic 10W-40", "Mineral 15W-40 Diesel", "Bike 4T 10W-30", "Bike 4T 20W-40 / 20W-50", "Scooter MB 10W-30", "Gear & Transmission Oil", "Engine Coolant (Green/Red)", "DOT 3 / DOT 4 Brake Fluid"],
        "Pack Size": ["500 ml", "800 ml", "900 ml", "1 Litre", "1.2 Litres", "3 Litres", "3.5 Litres", "4 Litres", "5 Litres", "7.5 Litres+"],
    },
    "Helmets": {
        "Type": ["Full-Face Street Helmet", "Modular Flip-Up Helmet", "Open-Face Jet Helmet", "Half-Face / Skull Cap", "Off-Road / Motocross", "Dual-Sport ADV Helmet", "Kids Cycling / Pillion", "Carbon-Finish Racing", "Bluetooth-Ready Helmet", "Dual-Visor Sun-Shield"],
        "Certification": ["ISI (IS 4151)", "ISI + DOT (FMVSS 218)", "ISI + ECE 22.05", "ISI + ECE 22.06", "Sharp 4/5-Star Rated", "Quick-Release Micrometric", "Double D-Ring Strap", "Pinlock Anti-Fog Ready", "Removable Washable Liner", "ABS / Polycarbonate Shell"],
        "Size": ["XS (53–54 cm)", "S (55–56 cm)", "M (57–58 cm)", "L (59–60 cm)", "XL (61–62 cm)", "XXL (63–64 cm)", "Matte Black", "Gloss White / Red", "Graphic Racing", "Smoked / Clear Visor"],
    },
    "Car accessories": {
        "Accessory": ["Front + Rear Dual Dashcam", "4K GPS Dashcam", "Digital Tyre Inflator", "Wireless CarPlay / Android Auto", "9/10-inch Android Stereo", "7D Custom Floor Mats", "PU Leather Seat Covers", "Magnetic / MagSafe Phone Mount", "HEPA Car Air Purifier", "Jump Starter Power Bank"],
        "Feature": ["12V Socket Powered", "USB-C / Hardwire Kit", "Wi-Fi App + G-Sensor", "Night Vision Starvis", "Auto Cut-Off 150 PSI", "2 GB / 32 GB Stereo", "4 GB / 64 GB Stereo", "Waterproof Dustproof", "Universal Fit", "Model-Specific Fit"],
    },
    "Vehicle maintenance products": {
        "Product": ["Foam Car Wash Shampoo", "Waterless Dry Wash Spray", "Carnauba / Ceramic Wax", "9H Ceramic Coating Kit", "Dashboard & Tyre Polish", "800 GSM Microfibre Cloths", "Chain Cleaner & Lube Combo", "Scratch & Swirl Remover", "OBD2 Bluetooth Scanner", "Car Vacuum + Duster Kit"],
        "Pack": ["250 ml", "500 ml", "1 Litre", "2 Litres", "5 Litres Bulk", "Pack of 3 Cloths", "Pack of 6 Cloths", "2-in-1 Chain Spray", "Complete 5-Step Kit", "Pro Detailing Bucket"],
    },

    # 10. Books, Education & Stationery
    "School textbooks": {
        "Board": ["CBSE (NCERT)", "ICSE", "ISC (11–12)", "IB / IGCSE", "Maharashtra State Board", "Karnataka / Tamil Nadu Board", "Telangana / AP State Board", "UP / Bihar / Rajasthan Board", "NIOS Open School", "Olympiad / Foundation"],
        "Class": ["Pre-Primary / Nursery–UKG", "Class 1–2", "Class 3–5", "Class 6", "Class 7", "Class 8", "Class 9", "Class 10 (Board)", "Class 11 (Sci/Com/Arts)", "Class 12 (Board)"],
    },
    "Competitive exam books": {
        "Exam": ["UPSC CSE (Prelims & Mains)", "JEE Main", "JEE Advanced", "NEET UG", "GATE", "CAT / MBA", "CUET UG / PG", "SSC CGL / CHSL", "IBPS / SBI Banking", "CLAT / NDA / CDS"],
        "Edition & Format": ["2026–27 Latest Edition", "Complete Subject Textbook", "Topic-Wise Solved PYQs", "10–20 Years Question Bank", "Mock Test / Practice Sets", "NCERT Summary / Mindmaps", "Current Affairs Yearbook", "English Medium", "Hindi Medium", "Combo Box Set"],
    },
    "Medical books": {
        "Subject": ["Anatomy (BD Chaurasia / Gray's)", "Physiology (Guyton / Sembulingam)", "Biochemistry (Vasudevan / Harper)", "Pathology (Robbins)", "Pharmacology (KD Tripathi)", "Microbiology", "Forensic & PSM", "General Medicine (Harrison/Davidson)", "Surgery & Orthopedics", "NEET PG / INI-CET / NEXT Prep"],
        "Edition": ["1st Year MBBS", "2nd Year MBBS", "3rd Year MBBS", "Final Year MBBS", "BDS Dental", "BAMS / BHMS", "Nursing / Pharmacy", "Latest 2025–26 Edition", "South Asia / Indian Edition", "Color Atlas / Q-Bank"],
    },
    "Engineering books": {
        "Branch": ["Computer Science & IT", "AI, ML & Data Science", "Electronics & Comm. (ECE)", "Electrical Engineering (EE)", "Mechanical Engineering", "Civil Engineering", "Chemical / Aerospace", "First-Year Common (Maths/Physics)", "System Design & Coding Interviews", "GATE / ESE / PSU Prep"],
        "Type": ["Standard Reference Textbook", "University Exam Guide", "GATE Topic-Wise Solved", "ESE Objective & Conventional", "Handwritten Short Notes", "Lab Manual", "International Low-Cost Ed.", "Indian Author Edition", "Python / C++ / Java", "CAD / MATLAB Guide"],
    },
    "Office stationery": {
        "Item": ["A4 Copier Paper (70/75/80 GSM)", "Ball / Gel Pens Box", "Permanent & Whiteboard Markers", "Spiral / Hardbound Notebooks", "Sticky Notes & Index Flags", "Box Files & Ring Binders", "Heavy-Duty Stapler & Punch", "Desk Organizer & Pen Stand", "Printer / Thermal Paper Rolls", "Whiteboard / Cork Pinboard"],
        "Pack Size": ["Single Unit", "Pack of 5", "Pack of 10", "Pack of 20 / 50", "1 Ream (500 Sheets)", "5-Ream Box (2500 Sheets)", "10-Ream Carton", "A4 Size", "A5 / B5 Size", "Legal / Foolscap Size"],
    },
    "Educational toys": {
        "Category": ["STEM Robotics & Coding Kit", "Electronic Circuit Snap Kit", "Solar Powered DIY Model", "Wooden Montessori Puzzles", "Magnetic Building Tiles", "Chemistry & Volcano Lab", "Kids Telescope / Microscope", "Abacus & Math Flashcards", "Phonics & Spelling Board", "Interactive World Globe"],
        "Age Group": ["1–2 Years (Toddlers)", "3–4 Years (Preschool)", "5–6 Years", "7–8 Years", "9–10 Years", "11–12 Years", "13+ Years (Teens)", "Screen-Free Learning", "Battery-Powered STEM", "Classroom Group Kit"],
    },
    "Laboratory equipment": {
        "Equipment": ["Monocular Compound Microscope", "Binocular / Digital Microscope", "Borosilicate Beaker & Flask Set", "Burette, Pipette & Titration Stand", "Digital Analytical Scale (0.01g)", "Digital Multimeter & Oscilloscope", "Breadboard & Soldering Station", "Centrifuge / Magnetic Stirrer", "pH Meter & TDS Probe", "Vernier Caliper & Micrometer"],
        "Level": ["High School (Class 9–12)", "Undergraduate College Lab", "Research / Clinical Lab", "Electronics Hobbyist", "Microbiology / Pathology", "Chemistry Lab", "Physics Optics / Mechanics", "ISO / NABL Calibrated", "100x–1000x Magnification", "Complete Starter Kit"],
    },
    "Online learning subscriptions": {
        "Domain": ["Python, AI & Data Science", "Full-Stack Web Development", "JEE / NEET Live & Recorded", "UPSC / State PSC Foundation", "CAT / GMAT / GRE Prep", "CBSE / ICSE Class 1–12", "Spoken English & IELTS", "UI/UX & Graphic Design", "Finance, Excel & Tally", "Kids Coding & Math"],
        "Duration": ["1 Month", "3 Months", "6 Months", "1 Year", "2 Years", "Lifetime Self-Paced", "Live + Doubt Solving", "Self-Paced Video + Notes", "With Test Series", "With Certificate"],
    },

    # 11. Sports & Fitness
    "Gym equipment": {
        "Equipment": ["PVC / Rubber Dumbbell Set", "Adjustable Cast Iron Dumbbells", "Olympic Barbell & Weight Plates", "Motorised Treadmill", "Manual Walking Pad", "Spin / Upright Exercise Bike", "Adjustable Weight Bench", "Wall Pull-Up & Dip Bar", "Resistance Tube & Loop Bands", "Kettlebell / Home Gym Station"],
        "Weight / Power": ["5–10 kg Pair", "15–20 kg Set", "30–50 kg Home Kit", "1.5 HP – 2.0 HP Motor", "2.5 HP – 3.5 HP Motor", "4.0 HP+ Commercial", "6–8 kg Flywheel", "100 kg Max User Weight", "120–150 kg Max Weight", "Foldable Space-Saver"],
    },
    "Yoga": {
        "Product": ["TPE Anti-Slip Yoga Mat", "EVA Foam Exercise Mat", "Natural Rubber Grip Mat", "Cork Eco Yoga Mat", "NBR Extra-Thick Mat", "EVA Foam Yoga Blocks (Pair)", "Cotton Yoga Strap / Belt", "Yoga Wheel", "Zafu Meditation Cushion", "Mat Carry Bag & Towel"],
        "Thickness": ["3 mm Travel", "4 mm Standard", "5 mm", "6 mm Everyday", "8 mm Cushioned", "10 mm Joint Care", "12 mm Extra Thick", "15 mm Rehab", "72x24 inch Standard", "75x30 inch Extra Wide"],
    },
    "Cricket": {
        "Item": ["English Willow Cricket Bat", "Kashmir Willow Cricket Bat", "Hard Tennis / Scoop Bat", "Full Cricket Kit (With Bag)", "Batting Pads & Gloves", "Cricket Helmet (Steel/Titanium)", "Leather Match Ball", "Heavy Tennis / Wind Ball", "Wooden / Spring Stumps", "Practice Net & Rebounder"],
        "Size": ["Size 3 (Age 7–8)", "Size 4 (Age 9–10)", "Size 5 (Age 11–12)", "Size 6 (Age 13–14)", "Harrow (Junior)", "Short Handle (SH Adult)", "Long Handle (LH)", "Grade 1 / Grade 2 Willow", "Light Weight (1120–1180 g)", "Heavy / Punch (1200+ g)"],
    },
    "Badminton": {
        "Item": ["Full Carbon Graphite Racket", "Aluminium-Steel Starter Pair", "Pro Attack / Head-Heavy", "Goose Feather Shuttlecocks", "Nylon Mavis-Grade Shuttles", "Badminton Kit Bag (2/3-Zip)", "Non-Marking Court Shoes", "Replacement Grip Tape", "Badminton Net & Poles", "Racket String Reel"],
        "Weight / Tension": ["5U (75–79 g) Ultra-Light", "4U (80–84 g)", "3U (85–89 g)", "2U (90–94 g)", "20–24 lbs Beginner", "24–27 lbs Intermediate", "28–32 lbs Pro Tension", "Even Balance", "Head Heavy (Smash)", "Tube of 6 / 12 Shuttles"],
    },
    "Football": {
        "Item": ["FIFA Quality Match Football", "Training PU Football", "Futsal / Turf Ball", "FG Firm-Ground Studs", "TF Turf / Astro Shoes", "Indoor Futsal Shoes", "Goalkeeper Padded Gloves", "Shin Guards & Stockings", "Training Cones & Agility Ladder", "Portable Goal Post & Pump"],
        "Size": ["Size 3 (Under 8)", "Size 4 (Age 8–12)", "Size 5 (Standard Adult)", "Thermo-Bonded Seamless", "Hand-Stitched 32-Panel", "UK 5–6", "UK 7–8", "UK 9–10", "UK 11", "Butyl Bladder Air-Lock"],
    },
    "Cycling": {
        "Type": ["MTB Mountain Bike", "Hybrid / City Commuter", "Road / Racing Bike", "Single-Speed Roadster", "Fat-Tyre Bike", "Electric Cycle (E-Bike)", "Foldable Cycle", "Kids Balance / Training Bike", "Girls / Women's City Bike", "Cycling Helmet, Lock & Lights"],
        "Wheel Size": ["12 inch", "14 inch", "16 inch", "20 inch", "24 inch", "26 inch", "27.5 inch", "29 inch", "700C Road/Hybrid", "17–19 inch Frame"],
        "Brakes & Gears": ["Single Speed", "7-Speed Shimano", "21-Speed Shimano", "24/27-Speed", "Dual Mechanical Disc", "Hydraulic Disc Brakes", "V-Brakes / Caliper", "Front Suspension Fork", "Full Dual Suspension", "Alloy 6061 Lightweight Frame"],
    },

    # 12. Baby & Kids
    "Baby food": {
        "Type": ["Infant Milk Formula", "Follow-Up Formula", "Lactose-Free / Soy Formula", "Wheat & Apple Cereal", "Rice & Dal Khichdi Mix", "Ragi & Oats Porridge", "Organic Fruit & Veggie Puree", "Teething Biscuits / Puffs", "Baby Gripe / Digestive", "Toddler Nutrition Drink"],
        "Age": ["Stage 1 (0–6 Months)", "Stage 2 (6–12 Months)", "Stage 3 (12–18 Months)", "Stage 4 (18–24+ Months)", "4+ Months", "6+ Months", "8+ Months", "10+ Months", "12+ Months", "2+ Years"],
        "Pack Size": ["200 g", "300 g", "400 g Tin/Refill", "500 g", "600 g", "800 g", "900 g", "1 kg+", "Pack of 4 Pouches", "No Added Sugar / Salt"],
    },
    "Diapers": {
        "Style": ["Pant Style Pull-Up", "Tape Style Open Diaper", "Overnight 12-Hr Absorb", "Reusable Cloth Diaper + Inserts", "Swim Diapers", "Adult Pant Diapers", "Water-Based Baby Wipes", "Diaper Rash Cream", "Disposable Changing Mats", "Diaper Disposal Bin"],
        "Size": ["Preemie / NB (<4 kg)", "Newborn (NB 2–5 kg)", "Small (S 4–8 kg)", "Medium (M 7–12 kg)", "Large (L 9–14 kg)", "XL (12–17 kg)", "XXL (15–25 kg)", "XXXL (17–30 kg)", "Free-Size Cloth", "Sensitive Skin Cotton-Soft"],
        "Pack Count": ["10–20 Count Trial", "30–36 Count", "42–50 Count", "54–64 Count", "72–84 Count", "96–108 Count", "120–144 Count", "150+ Monthly Box", "72–80 Wipes (Pack of 3)", "Pack of 6 Wipes"],
    },
    "Toys": {
        "Type": ["LEGO / Building Blocks", "RC Car / Stunt Car", "Mini Drone / Helicopter", "Die-Cast Metal Cars (Hot Wheels)", "Soft Plush Teddy / Doll", "Dollhouse & Kitchen Pretend", "Musical Rattle & Play Gym", "Doctor / Tool Pretend Set", "Action Figures & Robots", "Ride-On Push Car / Tricycle"],
        "Age": ["0–6 Months", "6–12 Months", "1–2 Years", "2–3 Years", "3–5 Years", "5–7 Years", "7–9 Years", "9–12 Years", "12+ Years", "BIS ISI Non-Toxic Certified"],
    },
    "Strollers": {
        "Type": ["Ultra-Compact Cabin Stroller", "Reversible-Handle Pram", "3-in-1 Travel System (Car Seat)", "Twin / Double Stroller", "Jogger 3-Wheel Stroller", "Lightweight Umbrella Buggy", "Convertible Bassinet Pram", "180° Flat-Recline Newborn", "One-Hand Auto-Fold", "Mosquito Net & Rain Cover"],
        "Max Weight & Features": ["Up to 12 kg", "Up to 15 kg", "Up to 18 kg", "Up to 22 kg", "Up to 30 kg (Twin)", "5-Point Safety Harness", "360° Swivel Lock Wheels", "UV50+ Canopy", "Foot-Brake + Suspension", "Under-Seat Storage Basket"],
    },
    "Clothing": {
        "Age": ["Preemie", "0–3 Months", "3–6 Months", "6–9 Months", "9–12 Months", "12–18 Months", "18–24 Months", "2–3 Years", "3–4 Years", "4–6 Years"],
        "Type": ["100% Organic Cotton Onesies", "Front-Open Jhabla & Nappy", "Sleepsuit / Footed Romper", "Hospital Coming-Home Set", "Muslin Swaddle Wraps", "Cotton T-Shirt & Shorts", "Party Frock / Waistcoat Set", "Winter Fleece Romper", "Mittens, Booties & Caps", "Waterproof Bibs Pack"],
    },
    "Feeding products": {
        "Item": ["Anti-Colic Feeding Bottle", "Wide-Neck Sippy Cup", "Electric Steam Sterilizer", "Bottle Warmer", "Electric / Manual Breast Pump", "Silicone Suction Plate & Spoon", "Foldable Baby High Chair", "Insulated Steel Baby Bottle", "Bottle Cleaning Brush & Liquid", "Silicone Fruit Pacifier / Feeder"],
        "Material & Capacity": ["BPA-Free Polypropylene", "Borosilicate Glass", "PPSU Medical Plastic", "Food-Grade 100% Silicone", "304 Stainless Steel", "120–150 ml", "240–260 ml", "300–330 ml", "Pack of 2 / 3 Bottles", "Slow / Medium / Fast Flow"],
    },

    # 13. Healthcare & Medical
    "Medical devices": {
        "Device": ["Upper-Arm Digital BP Monitor", "Bluetooth Smart BP Monitor", "Glucometer + Test Strips", "Piston Compressor Nebulizer", "Portable Mesh Nebulizer", "Fingertip Pulse Oximeter", "Infrared Forehead Thermometer", "Digital Clinical Thermometer", "TENS Pain Relief Massager", "Oxygen Concentrator (5 L)"],
        "Power & Features": ["USB-C + AA Battery", "AC Power Adapter Included", "Rechargeable Li-Ion", "100-Reading Memory", "WHO Hypertension Indicator", "Large Backlit LCD", "Voice Announcement", "25 / 50 / 100 Glucometer Strips", "Adult + Child Mask", "3–5 Year Warranty"],
    },
    "Diagnostic equipment": {
        "Equipment": ["1-Lead / 6-Lead Home ECG", "Smart Body Fat & BMI Scale", "Dual-Head Cardiology Stethoscope", "LED Fiber-Optic Otoscope", "Ophthalmoscope Diagnostic Set", "Digital Spirometer / Peak Flow", "Fetal Doppler Monitor", "Urine & Ketone Test Strips", "Hemoglobin Meter", "Clinical Mercury-Free Sphygmo"],
        "Grade": ["Home Self-Monitoring", "Medical Student / Intern", "Clinic / Doctor Grade", "Hospital ICU Grade", "Bluetooth App Sync", "FDA / CE Approved", "180 kg High-Capacity Scale", "Acoustic Brass Chestpiece", "Auto-Calibration", "Carry Pouch Included"],
    },
    "Mobility aids": {
        "Product": ["Foldable Manual Wheelchair", "Reclining Commode Wheelchair", "Electric Motorized Wheelchair", "Folding Commode Chair", "Height-Adjustable Walker", "4-Wheel Rollator with Seat", "Quad Cane (4-Leg Stick)", "Single-Point Walking Stick", "Underarm / Elbow Crutches", "Anti-Bedsore Air Mattress"],
        "Material & Weight": ["Lightweight Aluminium", "Chromed Heavy Steel", "Powder-Coated MS", "100 kg Load Capacity", "120 kg Heavy Duty", "150 kg Bariatric", "Mag / Solid PU Wheels", "Attendant Hand Brakes", "Removable Footrest", "Quick-Fold Car-Boot Fit"],
    },
    "Health accessories": {
        "Item": ["Hinged Knee Cap / Brace", "Lumbar Sacral Back Belt", "Electric Orthopedic Heating Pad", "Hot & Cold Gel Ice Pack", "Cervical Memory Foam Pillow", "Coccyx Seat Cushion", "Compression Stockings", "Arm Sling / Wrist Splint", "7-Day Pill Organizer", "Complete First-Aid Trauma Kit"],
        "Size": ["Small (S)", "Medium (M)", "Large (L)", "Extra Large (XL)", "XXL", "Universal Adjustable", "Pair of 2", "Washable Breathable Knit", "Auto-Shutoff Thermostat", "40–100 Piece First-Aid"],
    },

    # 14. Toys & Games
    "Board games": {
        "Game Type": ["Strategy (Catan / Ticket to Ride)", "Word & Trivia (Scrabble)", "Classic Property (Monopoly / Business)", "Chess (Magnetic / Wooden)", "Carrom Board (Full Size)", "Ludo & Snakes & Ladders", "Party Card Game (UNO / Exploding)", "Mystery / Detective (Cluedo)", "Dungeons & Co-op Games", "Jenga / Balancing Tower"],
        "Players": ["1–2 Players", "2 Players", "2–4 Players", "2–6 Players", "4–8 Players", "8+ Party Group", "Age 5+", "Age 8+", "Age 12+ / Adult", "Travel Magnetic Edition"],
    },
    "Puzzles": {
        "Type": ["Cardboard Jigsaw Puzzle", "Wooden Floor Jigsaw", "3x3 Speed Cube (Magnetic)", "2x2 / 4x4 / Pyraminx Cube", "Wooden 3D Brain Teaser", "Metal Wire Unlock Puzzle", "Tangram & Pattern Blocks", "3D Architecture Model", "Glow-in-the-Dark Puzzle", "Custom Photo / Map Puzzle"],
        "Pieces": ["12–24 Pieces (Toddlers)", "48–60 Pieces", "100 Pieces", "200–300 Pieces", "500 Pieces", "1000 Pieces", "1500–2000 Pieces", "3000+ Pieces", "Stickerless Speedcube", "Frameable Matte Finish"],
    },
    "Outdoor toys": {
        "Item": ["3-Wheel Kids Kick Scooter", "2-Wheel Foldable Scooter", "Skateboard / Cruiser", "Kids Garden Slide", "Outdoor Swing Set", "Safety-Net Trampoline", "Inflatable Family Pool", "High-Pressure Water Gun", "Bubble Blaster & Flying Disc", "Basketball Hoop / Badminton Set"],
        "Age": ["1–3 Years", "3–5 Years", "5–7 Years", "7–10 Years", "10–14 Years", "36–48 inch Pool", "6–8 ft Trampoline", "LED Light-Up Wheels", "Height-Adjustable T-Bar", "Up to 50–80 kg Load"],
    },

    # 15. Pet Supplies
    "Pet food": {
        "Pet": ["Dog (Small Breed)", "Dog (Medium / Large Breed)", "Cat (Indoor / Persian)", "Cat (All Breeds)", "Kitten", "Puppy", "Aquarium Tropical Fish", "Goldfish / Koi", "Budgie / Parrot / Cockatiel", "Rabbit / Hamster / Turtle"],
        "Life Stage & Diet": ["Starter / Mother & Baby", "Puppy / Kitten", "Adult Maintenance", "Senior (7+ Years)", "Grain-Free", "Hypoallergenic / Sensitive", "Weight Control", "Chicken & Rice", "Ocean Fish / Salmon", "Wet Gravy Pouches / Treats"],
        "Pack Size": ["400 g – 500 g", "1 kg – 1.2 kg", "1.5 kg", "2 kg – 3 kg", "4 kg", "7 kg", "10 kg", "12 kg", "15 kg", "20 kg Breeder Pack"],
    },
    "Grooming": {
        "Product": ["Anti-Tick & Flea Shampoo", "Oatmeal / Aloe Soothing Shampoo", "Dry Waterless Foam Shampoo", "Self-Cleaning Slicker Brush", "Deshedding Undercoat Tool", "Cordless Low-Noise Trimmer", "Safety Nail Clipper & Grinder", "Paw Butter & Wipe", "Dental Finger Brush & Gel", "Microfiber Absorbent Towel"],
        "Pet": ["Small Dog", "Large / Double-Coat Dog", "Long-Haired Cat", "Short-Haired Cat", "Puppy / Kitten Mild", "Dog & Cat Safe", "USB Rechargeable Trimmer", "Ceramic Blade", "pH Balanced", "200 ml – 500 ml Bottle"],
    },
    "Accessories": {
        "Item": ["No-Pull Reflective Harness", "Padded Collar & Leash", "Retractable Extendable Leash", "Orthopedic Bolster Pet Bed", "Stainless Steel Anti-Skid Bowl", "Slow-Feeder Puzzle Bowl", "2.5L Automatic Water Fountain", "Covered Cat Litter Box", "Bentonite / Tofu Cat Litter", "Airline-Approved Pet Carrier"],
        "Size": ["XS (Toy / Kitten)", "S (Small Breed)", "M (Medium Breed)", "L (Large Breed)", "XL (Giant Breed)", "5 kg Litter", "10 kg Litter", "20 kg Litter", "Chew-Resistant", "Washable Removable Cover"],
    },
    "Veterinary supplies": {
        "Product": ["Spot-On Tick & Flea Drops", "Broad-Spectrum Dewormer", "Calcium & Joint Syrup", "Omega-3 Skin & Coat Oil", "Multivitamin Immunity Drops", "Antiseptic Wound Spray", "Ear Wax Cleaner Drops", "Tear-Stain Eye Wipes", "Probiotic Gut Paste", "Elizabethan Recovery Cone"],
        "Pet": ["Puppy", "Small / Medium Dog", "Large Dog", "Kitten", "Adult Cat", "1–10 kg Weight", "10–20 kg Weight", "20–40 kg Weight", "100 ml – 200 ml", "Vet-Recommended"],
    },

    # 16. Jewellery & Precious Items
    "Gold jewellery": {
        "Item": ["Gold Chain (Box/Rope)", "Gold Necklace / Choker", "Gold Mangalsutra", "Gold Ring / Solitaire Band", "Gold Studs & Jhumkas", "Gold Bangles / Kada", "Gold Bracelet", "Gold Nose Pin / Nath", "24K Lakshmi Gold Coin", "24K Gold Bar / Biscuit"],
        "Purity & Weight": ["24K (999.9 Pure)", "22K (916 BIS Hallmarked)", "18K (750 Hallmarked)", "14K (585 Everyday)", "Rose Gold", "White Gold", "1 g – 2 g", "4 g – 8 g", "10 g – 20 g", "25 g – 50 g+"],
    },
    "Silver articles": {
        "Item": ["Silver Puja Thali Set", "Silver Diya & Bell", "Lakshmi-Ganesha Silver Idol", "999 Silver Coin (10g–100g)", "999 Silver Bar (50g–1 kg)", "Silver Bowl & Spoon (Baby)", "925 Silver Necklace / Chain", "925 Silver Earrings & Ring", "Silver Payal / Anklet", "Silver Rakhi / Toe Rings"],
        "Weight / Purity": ["999 Fine Silver", "925 Sterling Silver", "800 / 900 Antique Silver", "5 g – 10 g", "20 g – 25 g", "50 g", "100 g", "250 g", "500 g", "1 kg"],
    },
    "Diamonds": {
        "Item": ["Solitaire Engagement Ring", "Diamond Band / Eternity Ring", "Diamond Stud Earrings", "Diamond Drop Earrings", "Diamond Pendant + Chain", "Diamond Necklace", "Diamond Mangalsutra", "Diamond Tennis Bracelet", "Diamond Nose Pin", "Men's Diamond Ring"],
        "Certification & Clarity": ["IGI Certified", "GIA Certified", "SGL Certified", "VVS1 / VVS2 Clarity", "VS1 / VS2 Clarity", "SI1 / SI2 Clarity", "EF Colorless", "GH Near Colorless", "18K Gold Setting", "14K / Platinum 950"],
    },
    "Imitation jewellery": {
        "Style": ["Bridal Kundan & Meenakari", "Uncut Polki", "American Diamond (AD/CZ)", "South Indian Temple Matte", "Oxidised Silver Boho", "Antique Kemp Stone", "Pearl Layered", "1-Gram Gold Plated", "Minimalist Korean / Western", "Terracotta & Thread"],
        "Item": ["Full Bridal Necklace Set", "Choker + Earrings", "Long Haram", "Jhumkas / Chandbalis", "Studs & Hoops", "Bangles (Set of 2/4)", "Chooda / Kaleere", "Maang Tikka & Passa", "Nath / Nose Ring", "Kamarbandh & Anklets"],
    },

    # 17. Gifts & Handicrafts
    "Indian handicrafts": {
        "Craft": ["Bastar / Dhokra Brass Art", "Moradabad Brass Décor", "Jaipur Blue Pottery", "Saharanpur Rosewood Carving", "Bidriware Silver-Inlay", "Channapatna Lacquer Wood", "Terracotta Pottery", "Marble Inlay (Pietra Dura)", "Kashmiri Papier-Mâché", "Assam Bamboo & Cane"],
        "Use & Size": ["Living Room Centerpiece", "Wall Hanging Art", "Tabletop Figurine", "Desk & Office Décor", "Housewarming Gift", "Wedding Return Gift", "Corporate Diwali Gift", "Compact (4–6 inch)", "Medium (8–12 inch)", "Statement (14+ inch)"],
    },
    "Paintings": {
        "Style": ["Madhubani Mithila Folk", "Warli Tribal Art", "Pichwai Shrinathji", "Tanjore Gold-Foil Art", "Kalamkari Hand-Painted", "Pattachitra Scroll", "Gond Tribal Art", "Modern Abstract Acrylic", "Landscape Oil Canvas", "Minimalist 3-Panel Set"],
        "Size & Format": ["8x10 inch", "12x16 inch", "12x18 inch", "16x20 inch", "18x24 inch", "24x36 inch", "30x40+ inch", "Handmade Paper", "Stretched Cotton Canvas", "Framed with Glass/Acrylic"],
    },
    "Handmade products": {
        "Item": ["Hand-Poured Soy Wax Candles", "Macrame Wall & Plant Hanger", "Handwoven Cane Basket", "Studio Pottery Ceramic Mugs", "Crochet Flowers & Plushies", "Handmade Cold-Process Soaps", "Leather-Bound Journal", "Resin Coasters & Trays", "Block-Printed Tote Bag", "Upcycled Brass Wind Chimes"],
        "Pack": ["Single Piece", "Pair (Set of 2)", "Set of 4", "Set of 6", "Gift Boxed with Ribbon", "Scented Lavender / Vanilla", "Unscented Natural", "Custom Name Personalized", "Eco-Friendly Packaging", "Artisan Direct"],
    },
    "Gift hampers": {
        "Theme": ["Assorted Dry Fruits & Nuts", "Indian Mithai & Laddoo Box", "Artisanal Tea & Coffee Box", "Luxury Chocolate Truffles", "Spa, Candle & Bath Kit", "Skincare & Perfume Hamper", "Corporate Tech (Bottle + Diary)", "Newborn Baby Welcome Basket", "Festive Diwali / Rakhi Box", "Healthy Organic Snack Box"],
        "Budget": ["Under ₹500", "₹500 – ₹750", "₹750 – ₹1,000", "₹1,000 – ₹1,500", "₹1,500 – ₹2,500", "₹2,500 – ₹3,500", "₹3,500 – ₹5,000", "₹5,000+", "Bulk Corporate (25+)", "Custom Greeting Card"],
    },

    # 18. Travel & Luggage
    "Suitcases": {
        "Size": ["Underseat (45 cm / 18 in)", "Cabin (55 cm / 20 in)", "Cabin Wide (58 cm / 22 in)", "Medium Check-in (65 cm / 24 in)", "Medium+ (68 cm / 26 in)", "Large Check-in (75 cm / 28 in)", "Extra Large (80 cm / 30 in)", "Set of 2 (Cabin + Medium)", "Set of 3 (S + M + L)", "Kids Ride-On Suitcase"],
        "Material": ["Polycarbonate (PC)", "Polypropylene (PP) Unbreakable", "ABS Hard-Shell", "ABS + PC Blend", "Aluminium Frame Trunk", "Ballistic Nylon Soft-Shell", "Water-Resistant Polyester", "Expandable Zipper", "Front-Opening Laptop Pocket", "Lightweight (<3 kg Cabin)"],
        "Wheels & Lock": ["TSA Approved Number Lock", "Standard 3-Digit Lock", "Dual TSA Latches (Zipperless)", "4-Wheel 360° Spinner", "8-Wheel Hinomoto Silent", "Anti-Theft Double Coil Zip", "USB Charging Port", "Telescopic Aluminium Handle", "5-Year Warranty", "International Warranty"],
    },
    "Backpacks": {
        "Type": ["15.6\" Laptop Office Backpack", "17\" Gaming / Tech Backpack", "Anti-Theft USB Backpack", "College / Everyday Daypack", "Cabin-Sized Travel Pack", "45–60 L Trekking Rucksack", "Camera Padded Backpack", "Convertible Briefcase Pack", "Waterproof Roll-Top Pack", "Kids School Bag"],
        "Capacity": ["15–18 Litres", "20–24 Litres", "25–30 Litres", "32–35 Litres", "40–45 Litres", "50–55 Litres", "60–65 Litres", "70–80+ Litres", "With Rain Cover", "Trolley Sleeve Strap"],
    },
    "Travel accessories": {
        "Item": ["Universal Worldwide Adapter", "Memory Foam Neck Pillow", "Compression Packing Cubes", "Digital Hanging Luggage Scale", "RFID Blocking Passport Wallet", "TSA Cable Padlock", "Foldable Travel Toiletry Bag", "Noise-Cancelling Earplugs + Mask", "Portable Power Bank (20000mAh)", "Shoe Pouch & Laundry Bag"],
        "Pack": ["Single Item", "2-Piece Combo", "4-Piece Packing Cube Set", "6-Piece Packing Cube Set", "8-Piece Organizer Set", "Adapter with USB-C PD", "Washable Velvet Pillow", "Waterproof Hanging Kit", "TSA Recognized", "Flight-Cabin Compliant"],
    },
    "Camping equipment": {
        "Item": ["Pop-Up Instant Tent", "Dome Waterproof Tent", "Mummy / Envelope Sleeping Bag", "Inflatable Sleeping Pad", "Portable Butane Camp Stove", "Rechargeable Solar Lantern", "Foldable Aluminium Camp Chair", "Foldable Camping Table", "Insulated Ice Cooler Box", "250+ Lumens Headlamp"],
        "Capacity": ["1 Person Solo", "2 Person", "3 Person", "4 Person", "6 Person Family", "8+ Person", "-5°C to 5°C Winter Bag", "10°C–20°C Summer Bag", "2000mm–3000mm Waterproof", "Double-Layer Rainfly"],
    },

    # 19. Office & Business Supplies
    "Office furniture": {
        "Item": ["Ergonomic High-Back Mesh Chair", "Mid-Back Task Chair", "Executive Leatherette Chair", "Orthopedic Kneeling / Saddle", "Fixed WFH Computer Desk", "Electric Standing Desk", "L-Shaped Corner Office Desk", "3-Drawer Mobile Pedestal", "Lockable Steel Filing Cabinet", "4/6-Seater Conference Table"],
        "Features": ["Adjustable Lumbar Support", "3D / 4D Armrests", "Adjustable Headrest", "Synchro-Tilt & Lock", "Breathable Korean Mesh", "Class-4 Heavy Gas Lift", "Dual-Motor Sit-Stand", "Cable Management Tray", "120–150 kg Weight Rating", "3–5 Year Warranty"],
    },
    "Printers": {
        "Type": ["Mono Laser Single-Function", "Mono Laser MFP (Print/Scan/Copy)", "Color Laser Multifunction", "High-Yield Color Ink Tank", "A3 Color Business Printer", "Thermal Barcode & Shipping", "Bluetooth POS Receipt Printer", "ID Card / PVC Printer", "Dot Matrix Billing Printer", "Large-Format Plotter"],
        "Connectivity & Duty": ["USB 2.0", "Wi-Fi + Wi-Fi Direct", "Gigabit Ethernet LAN", "Auto Duplex (2-Sided)", "50-Sheet ADF Feeder", "Mobile / AirPrint", "20–28 PPM", "30–40+ PPM", "10,000+ Page Monthly Duty", "Low-Cost Refillable Toner/Ink"],
    },
    "Stationery": {
        "Item": ["A4 75 GSM Paper Carton", "A4 80 GSM Paper Carton", "Magnetic Glass Whiteboard", "Melamine Whiteboard (4x3/6x4)", "8-Sheet Cross-Cut Shredder", "15+ Sheet Heavy Shredder", "A4/A3 Hot & Cold Laminator", "Spiral / Comb Binding Machine", "Cash Counting Machine (UV/MG)", "Conference Flipchart Easel"],
        "Capacity": ["1–5 Reams", "10-Ream Bulk Box", "6–8 Sheet Strip/Cross", "10–12 Sheet Micro-Cut", "15–20 Sheet Office", "A4 Width", "A3 Width", "2x3 ft Board", "4x3 ft Board", "4x6 ft Wall Board"],
    },
    "Packaging materials": {
        "Item": ["3-Ply Corrugated Boxes", "5-Ply Heavy Duty Boxes", "Air Bubble Wrap Roll", "LLDPE Stretch Cling Film", "BOPP Clear/Brown Tape", "Fragile Printed Packing Tape", "Tamper-Proof Courier Bags", "Kraft Paper Honeycomb Wrap", "EPE Foam Sheets", "Heavy-Duty Tape Dispenser"],
        "Pack Size": ["Pack of 10", "Pack of 25", "Pack of 50", "Pack of 100", "Pack of 250+", "6 / 12 Tape Rolls", "1m x 50m Bubble Roll", "1m x 100m Roll", "Small (6x6x4 in)", "Large (18x14x12 in)"],
    },

    # 20. Renewable Energy
    "Solar panels": {
        "Wattage": ["50W – 100W (12V)", "150W – 200W", "250W – 335W", "400W – 450W", "540W – 550W", "575W – 600W+", "1 kW Panel Set", "2 kW – 3 kW Set", "5 kW Rooftop Kit", "10 kW Commercial Kit"],
        "Cell Type": ["Monocrystalline PERC", "Mono PERC Half-Cut", "N-Type TOPCon", "Bifacial Dual-Glass", "Polycrystalline", "Flexible Marine/RV Panel", "Foldable Portable Solar", "DCR Made-in-India (Subsidy)", "Non-DCR Commercial", "25-Year Output Warranty"],
    },
    "Inverters": {
        "Capacity": ["850 VA – 1100 VA (12V)", "1.5 kVA – 2 kVA (24V)", "2.5 kVA – 3 kVA", "3.5 kVA – 5 kVA (48V)", "6 kVA – 7.5 kVA", "10 kVA (1-Phase/3-Phase)", "15 kVA – 25 kVA", "3 kW On-Grid", "5 kW On-Grid", "10 kW On-Grid"],
        "Type": ["PWM Off-Grid Solar", "MPPT Off-Grid Solar", "Hybrid (Battery + Net-Meter)", "On-Grid String Inverter", "Microinverter", "Lithium-Compatible Inverter", "Pure Sine Wave", "Dual MPPT Tracker", "Wi-Fi App Monitoring", "IP65 Outdoor Rated"],
    },
    "Batteries": {
        "Capacity": ["40 Ah – 75 Ah", "100 Ah (12V)", "120 Ah", "150 Ah (12V)", "165 Ah – 180 Ah", "200 Ah (12V)", "220 Ah – 250 Ah", "12.8V 100Ah Lithium", "25.6V 100Ah Lithium", "48V 100Ah (5.12 kWh) Rack"],
        "Type": ["C10 Solar Tubular Lead-Acid", "C20 Tall Tubular", "SMF VRLA Sealed", "LiFePO4 (LFP) Lithium", "Smart BMS Wall-Mount LFP", "Gel Deep-Cycle", "3-Year Warranty", "5-Year Warranty", "7–10 Year LFP Warranty", "2000–6000+ Cycle Life"],
    },
    "Solar water heaters": {
        "Capacity": ["100 LPD (2–3 People)", "150 LPD (3–4 People)", "200 LPD (4–5 People)", "250 LPD (5–6 People)", "300 LPD (6–8 People)", "500 LPD (Large Home/PG)", "1000 LPD (Hostel/Hotel)", "2000+ LPD Commercial", "With Electric Backup", "With Pressure Pump Support"],
        "Type": ["ETC (Evacuated Tube)", "ETC Non-Pressurized", "ETC Pressurized (Heat-Pipe)", "FPC (Flat Plate Collector)", "FPC Hard-Water Heat Exchanger", "SS 304 Inner Tank", "Glass-Lined Enamel Tank", "GI / Aluminium Outer Cladding", "58mm x 1800mm Tubes", "5–10 Year Tank Warranty"],
    },
    "Solar pumps": {
        "Capacity": ["0.5 HP", "1 HP", "2 HP", "3 HP", "5 HP", "7.5 HP", "10 HP", "15 HP+", "Head: 20m – 50m", "Head: 60m – 120m+"],
        "Type": ["DC Brushless Submersible", "DC Surface Monoblock", "AC Submersible with VFD", "AC Surface Pump", "Openwell Solar Pump", "Borewell (4-inch / 6-inch)", "Helical Rotor High-Head", "MPPT Solar Pump Controller", "PM-KUSUM Compliant", "Dry-Run & Surge Protected"],
    },

    # 21. Construction & Real Estate Supplies
    "Cement": {
        "Grade": ["OPC 53 Grade", "OPC 43 Grade", "OPC 33 Grade", "PPC (Portland Pozzolana)", "PSC (Slag Cement)", "Composite Cement", "White Portland Cement", "Rapid Hardening Cement", "Sulphate Resistant Cement", "Water-Repellent Shield Cement"],
        "Quantity": ["1 kg – 5 kg White Pack", "25 kg Bag", "50 kg Standard Bag", "10 Bags", "25 Bags", "50 Bags (2.5 Ton)", "100 Bags (5 Ton)", "200+ Bags Full Truck", "Bulk Silo Supply", "ISI Fresh-Batch Certified"],
    },
    "Steel": {
        "Product": ["Fe 550D TMT Bars", "Fe 500D TMT Bars", "Fe 600 High-Strength TMT", "CRS Corrosion-Resistant TMT", "MS Round & Square Bars", "MS Angle & Channel", "GI / MS Rectangular Pipe", "GI Binding Wire", "Steel Stirrups / Rings", "Pre-Engineered Roofing Sheet"],
        "Diameter": ["6 mm", "8 mm", "10 mm", "12 mm", "16 mm", "20 mm", "25 mm", "32 mm+", "12m Standard Length", "Per Ton / Per Bundle"],
    },
    "Tiles": {
        "Type": ["Double-Charge Vitrified", "GVT Glazed Vitrified", "PGVT High-Gloss Marble", "Full-Body Heavy Duty", "Wooden Plank Vitrified", "Ceramic Glossy Wall Tile", "Anti-Skid Matte Bathroom", "Heavy-Duty Outdoor Parking", "Elevation Stone Cladding", "Swimming Pool Mosaic"],
        "Size": ["300x300 mm (1x1 ft)", "300x450 mm (12x18 in)", "300x600 mm (1x2 ft)", "400x400 mm (16x16 in)", "600x600 mm (2x2 ft)", "600x1200 mm (2x4 ft)", "800x1600 mm", "1200x1800 mm Slab", "200x1200 mm Plank", "9–12 mm Thickness"],
    },
    "Sanitaryware": {
        "Item": ["One-Piece Siphonic WC", "Wall-Hung Rimless WC", "Concealed Cistern + Actuator", "Two-Piece Floor WC", "Table-Top Vessel Basin", "Wall-Hung Wash Basin", "Vanity Cabinet + Basin", "Single-Lever Basin Mixer", "Thermostatic Shower Diverter", "Kitchen SS 304 Sink"],
        "Finish": ["Glossy Ceramic White", "Matte White", "Matte Black", "Ivory / Cream", "Chrome Plated Brass", "Brushed Gold / Rose Gold", "Brushed Nickel", "Rimless Vortex Flush", "Soft-Close UF Seat", "10-Year Warranty"],
    },
    "Paints": {
        "Type": ["Interior Matte Emulsion", "Interior Luxury Silk / Sheen", "Washable Stain-Guard", "Tractor / Economy Distemper", "Exterior Weatherproof", "Exterior Elastomeric Crack-Seal", "Interior / Exterior Wall Primer", "Acrylic Wall Putty", "Wood PU / Melamine Polish", "Enamel Metal & Wood Paint"],
        "Pack Size": ["200 ml", "500 ml", "1 Litre", "4 Litres", "10 Litres", "20 Litres Bucket", "20 kg / 40 kg Putty Bag", "White Base", "Custom Shade Tinted", "Low-VOC Anti-Fungal"],
    },
    "Doors and windows": {
        "Material": ["uPVC Sliding Window", "uPVC Casement / Tilt-Turn", "Burma / Sagwan Teak Door", "Flush Laminated Door", "WPC Waterproof Frame & Door", "FRP Bathroom Door", "Powder-Coated Aluminium", "Toughened Glass Partition", "Steel Security Main Door", "Pleated Mosquito Mesh"],
        "Size": ["2.5x6.5 ft Bath Door", "3x7 ft Standard Door", "3.5x7 ft Main Door", "4x4 ft Window", "5x4 ft Window", "6x4 ft Balcony Window", "Double-Glazed Soundproof", "Termite & Borer Proof", "24–35 mm Door Thickness", "Custom Made-to-Order"],
    },

    # 22. Music & Entertainment
    "Musical instruments": {
        "Instrument": ["Acoustic Guitar (38/40/41 in)", "Electro-Acoustic Guitar", "Electric Guitar", "61-Key Portable Keyboard", "88-Key Weighted Digital Piano", "Electronic Drum Kit", "Acoustic 5-Piece Drum Set", "Brass / Copper Tabla Set", "Folding Harmonium (9-Stopper)", "Violin / Flute / Ukulele"],
        "Level": ["Kids / Mini Size", "Absolute Beginner", "Beginner + Bag & Accessories", "Intermediate", "Semi-Pro Stage", "Professional Studio", "Solid Spruce Top", "Touch-Sensitive Keys", "Mesh Head Drum Pads", "With Amplifier / Stand"],
    },
    "Speakers": {
        "Type": ["Pocket / Mini Bluetooth", "Rugged Outdoor IP67 Speaker", "Party Tower / Trolley + Mic", "2.1 Multimedia Desktop", "4.1 / 5.1 Home Speaker", "Powered Studio Monitors (Pair)", "Active Bookshelf Speakers", "Wi-Fi Smart Voice Speaker", "PA Stage Speaker", "Car Coaxial / Subwoofer"],
        "Output": ["5W – 10W", "15W – 25W", "30W – 50W", "60W – 100W", "120W – 160W", "200W – 300W", "400W – 600W+", "10–24 hr Battery", "TWS Stereo Pairing", "Karaoke Wireless Mic Included"],
    },
    "Recording equipment": {
        "Item": ["USB Podcast Condenser Mic", "XLR Studio Condenser Mic", "Dynamic Broadcast Mic", "Wireless Dual Collar Mic", "2-In / 2-Out Audio Interface", "4-Channel USB Mixer", "Closed-Back Studio Headphones", "Open-Back Mixing Headphones", "Acoustic Wedge Foam Panels", "Studio Starter Bundle"],
        "Use": ["Podcast & Voiceover", "YouTube / Reels Vlogging", "Vocals & Acoustic Guitar", "Rap / Hip-Hop Recording", "Gaming & Live Streaming", "EDM / Beat Mixing", "48V Phantom Power", "24-Bit / 192 kHz", "USB-C / Lightning Plug-Play", "With Boom Arm & Pop Filter"],
    },
    "Accessories": {
        "Item": ["Acoustic / Electric Guitar Strings", "Trigger Guitar Capo", "Clip-On Digital Tuner", "Heavy Tripod Mic Boom Stand", "Double-Layer Pop Filter", "Braided XLR / 6.35mm Cable", "Keyboard X-Stand & Bench", "Universal Sustain Pedal", "Padded Guitar Gig Bag", "Drumsticks (5A/7A) & Picks"],
    },

    # 23. Religious & Spiritual Products
    "Puja materials": {
        "Item": ["Complete Daily Puja Samagri", "Griha Pravesh / Satyanarayan Kit", "Bhimseni Pure Camphor", "Cow Desi Ghee Diya Battis", "Loban / Sambrani Cups", "Natural Charcoal-Free Agarbatti", "Havan Samagri (Herbal)", "Gangajal & Rose Water", "Roli, Chandan, Kumkum & Haldi", "Cotton Wicks & Sacred Thread"],
        "Pack": ["Daily Mini Pack", "Weekly Pack", "Monthly Refill Box", "Festive / Diwali Kit", "Navratri 9-Day Kit", "100 g – 250 g", "500 g", "1 kg Value Pack", "Chemical-Free Pure", "Brass Puja Thali Included"],
    },
    "Idols": {
        "Deity / Type": ["Ganesha Idol", "Lakshmi-Ganesha Pair", "Shiva / Narmadeshwar Shivling", "Radha Krishna Murti", "Hanuman Ji Idol", "Tirupati Balaji / Vishnu", "Maa Durga / Saraswati", "Meditating Buddha", "Car Dashboard Mini Idol", "Temple Ghar / Mandir"],
        "Height & Material": ["2–3 inch Dashboard", "4–5 inch", "6–8 inch", "9–12 inch", "15–18 inch+", "Solid Pure Brass", "Antique Finish Brass", "Makrana White Marble", "Marble Dust / Polyresin", "999 Silver Plated"],
    },
    "Rudraksha": {
        "Mukhi": ["1 Mukhi (Half-Moon/Round)", "2 Mukhi", "3 Mukhi", "4 Mukhi", "5 Mukhi (108+1 Mala)", "6 Mukhi", "7 Mukhi (Mahalakshmi)", "8–14 Mukhi Rare", "Gauri Shankar Rudraksha", "Ganesh Rudraksha"],
        "Certification & Setting": ["Lab-Certified Original", "Nepal Origin Bold", "Indonesian (Java) Small", "Silk Thread Pendant", "925 Silver Capped", "Silver Bracelet", "22K Gold Capped", "108 Beads Japa Mala", "With Authenticity Certificate", "Energized / Siddha"],
    },
    "Devotional books": {
        "Text": ["Shrimad Bhagavad Gita", "Shri Ramcharitmanas", "Sundarkand (Large Print)", "Hanuman Chalisa & Aarti Sangrah", "Shiv Puran / Durga Saptashati", "Vedas & Upanishads", "Shri Guru Granth Sahib Gutka", "Vrat Katha Sangrah", "Vedic Mantra & Stotra Book", "Illustrated Kids Ramayana/Gita"],
        "Language & Binding": ["Hindi Only", "Sanskrit + Hindi Meaning", "Sanskrit + English", "English Only", "Telugu / Tamil / Kannada", "Marathi / Gujarati / Bengali", "Pocket Size", "Large Bold Print (Senior)", "Hardcover Gold-Foil", "With Wooden Book Stand (Rehal)"],
    },
    "Lamps": {
        "Type": ["Brass Akhand Diya (Glass)", "Kuthuvilakku Standing Lamp", "Nilavilakku Kerala Lamp", "Pancharti 5-Wick Aarti", "Camphor Aarti Spoon", "Hanging Temple Bell Diya", "Kuber / Kamakshi Deepam", "Floating Brass Urli + Diya", "Electric LED Temple Diya", "Oil-Burning Temple Lamp"],
        "Material & Size": ["Heavy Solid Virgin Brass", "Antique Temple Brass", "Pure Copper", "German Silver", "Kansa (Bell Metal)", "3–4 inch", "6–8 inch", "10–12 inch", "15–24 inch Pair", "Borosilicate Windproof Chimney"],
    },

    # 24. Regional & Traditional Products
    "Handloom": {
        "Weave": ["Pochampally Ikat", "Gadwal & Narayanpet", "Kanjivaram Pure Silk", "Dharmavaram Silk", "Chanderi Silk-Cotton", "Maheshwari", "Sambalpuri Ikat", "Bhagalpuri Tussar Silk", "Muga / Pat Assam Silk", "Kullu / Kashmiri Wool"],
        "Product": ["Handloom Saree (With Blouse)", "Unstitched Salwar Suit", "Men's Handloom Kurta", "Handloom Dupatta / Stole", "Dhoti / Veshti Set", "Handloom Bedsheet", "Cotton Gamcha / Towel", "Sofa Cushion Covers", "Silk Mark Certified", "Handloom Mark GI-Tagged"],
    },
    "Textiles": {
        "Craft": ["Srikalahasti / Machilipatnam Kalamkari", "Kutch Bandhani", "Jaipur Leheriya", "Bagru / Sanganeri Block Print", "Ajrakh Natural Dye", "Lucknowi Chikankari", "Punjab Phulkari", "Kantha Stitch", "Kutch Mirror Embroidery", "Indigo Dabu Print"],
        "Product": ["Dress Material (3-Piece)", "Pure Cotton Saree", "Dupatta / Stole", "Pashmina / Wool Shawl", "Kurti / Tunic Fabric", "Running Meter Fabric (2.5m–5m)", "Quilted Razai / Dohar", "Table Cloth & Runners", "Wall Tapestry", "Natural Vegetable Dyes"],
    },
    "Regional foods": {
        "Product": ["Tirunelveli Halwa / Mysurpak", "Agra Petha / Mathura Peda", "Bikaneri Bhujia & Papad", "Andhra Avakaya & Gongura Pickle", "Hyderabadi Dry Fruit / Haleem Mix", "Darjeeling First-Flush Tea", "Coorg / Chikmagalur Filter Coffee", "Kashmiri Kahwa & Saffron", "Karnataka / Telangana Millet Mix", "Kerala Banana Chips & Halwa"],
        "Pack Size": ["100 g / 1 g Saffron", "200 g", "250 g", "400 g", "500 g", "750 g", "1 kg", "2 kg", "Tin / Glass Jar", "Festival Gift Box"],
    },
    "Handicrafts": {
        "Craft": ["Kondapalli Wooden Toys", "Channapatna Lacquer Toys", "Etikoppaka Wooden Crafts", "Odisha Pattachitra", "Kutch Lippan Mirror Art", "Assam Cane & Bamboo", "Bastar Iron Craft", "Nirmal Wood Painting", "Thanjavur Dancing Doll", "Bankura Terracotta Horse"],
        "Origin & Type": ["GI-Tagged Authentic", "100% Natural Organic Colors", "Kids Safe Toy Set", "Showpiece Figurine", "Wall Décor Panel", "Desktop Pen Holder", "Coaster & Tray Set", "Single Collectible", "Set of 3 / 5 Pieces", "Gift-Wrapped Box"],
    },
    "Traditional products": {
        "Item": ["Pure Kansa (Bronze) Thali Set", "Hammered Pure Copper Bottle", "Copper Water Dispenser Matka", "Pre-Seasoned Cast Iron Tawa", "Cast Iron Kadai / Skillet", "Soapstone (Kalchatti) Cookware", "Earthen Clay Handi & Curd Pot", "Brass Coffee Davara Tumbler", "Khadi Herbal Soap & Oil", "Wooden Cold-Pressed Churner"],
        "Capacity / Size": ["500 ml – 750 ml", "1 Litre Bottle", "2–3 Litres", "5 Litre Matka", "8–10 Litre Dispenser", "8–9 inch Skillet", "10–11 inch Dosa Tawa", "12 inch Family Tawa", "5-Piece Thali Set", "Lead-Free Food Safe"],
    },
}


CATEGORY_SUBCATEGORY_SPECS: dict[tuple[str, str], dict[str, list[str]]] = {
    ("Pet Supplies", "Accessories"): {
        "Item": [
            "No-Pull Reflective Harness", "Padded Collar & Leash", "Retractable Extendable Leash",
            "Orthopedic Bolster Pet Bed", "Cooling Summer Pet Mat", "Stainless Steel Anti-Skid Bowl",
            "Elevated Double Diner Stand", "Slow-Feeder Puzzle Bowl", "2.5L Automatic Water Fountain",
            "Smart Wi-Fi Timed Feeder", "Covered Hooded Cat Litter Box", "Bentonite / Tofu Cat Litter",
            "Sisal Cat Scratching Post / Tree", "Airline-Approved Pet Carrier", "Car Seat Cover & Seatbelt Tether",
        ],
        "Size & Feature": [
            "XS (Toy / Kitten)", "S (Small Breed)", "M (Medium Breed)", "L (Large Breed)",
            "XL (Giant Breed)", "5 kg Litter", "10 kg Litter", "20 kg Litter",
            "Chew-Resistant Heavy Duty", "Washable Removable Cover", "Foldable Travel-Friendly",
        ],
    },
    ("Music & Entertainment", "Accessories"): {
        "Item": [
            "Acoustic / Electric Guitar Strings", "Bass / Ukulele Strings", "Trigger Guitar Capo",
            "Clip-On Chromatic Digital Tuner", "Heavy Tripod Mic Boom Stand", "Desktop Podcast Mic Arm",
            "Double-Layer Pop Filter & Shock Mount", "Braided XLR / 6.35mm Audio Cable",
            "Keyboard X-Stand & Padded Bench", "Universal Piano Sustain Pedal",
            "Padded Guitar Gig Bag / Hard Case", "Wall Guitar Hanger & Floor Stand",
            "Drumsticks (5A / 7A) & Practice Pad", "Guitar Picks, Strap & Winder Kit",
        ],
        "Compatibility & Type": [
            "Acoustic Guitar", "Electric Guitar / Bass", "Ukulele / Violin", "61/88-Key Keyboard & Piano",
            "Dynamic / Condenser Microphone", "Drums & Percussion", "Bronze / Phosphor Bronze",
            "Nickel Wound", "3m / 5m / 10m Shielded Cable", "Heavy-Duty Steel Construction",
        ],
    },
}


SPEC_DEPENDENCIES: dict[str, dict[str, dict[str, dict[str, list[str]]]]] = {
    "Water purifiers": {
        "Purification": {
            "Gravity / Non-Electric": {
                "Storage Capacity": ["10 Litres", "12 Litres", "15 Litres", "20 Litres+"],
                "Mounting & Features": ["Countertop / Table-Top", "Detachable Storage Tank", "Food-Grade ABS Body"],
            },
            "Commercial 25–50 LPH RO": {
                "Storage Capacity": ["15 Litres", "20 Litres+", "Tankless Direct-Flow"],
                "Mounting & Features": ["Wall-Mounted", "Countertop / Table-Top", "304 Stainless Steel Tank", "1-Year Free Service"],
            },
            "Hot + Cold + Ambient RO": {
                "Storage Capacity": ["5 Litres", "6 Litres", "7 Litres", "8 Litres", "10 Litres"],
                "Mounting & Features": ["Countertop / Table-Top", "Wall-Mounted", "Digital TDS & Filter Alert", "304 Stainless Steel Tank"],
            },
        },
    },
    "Kitchen appliances": {
        "Appliance": {
            "Mixer Grinder (3/4 Jars)": {"Capacity / Power": ["500W Motor", "750W Heavy Duty", "1000W+ Commercial"]},
            "Juicer Mixer Grinder": {"Capacity / Power": ["500W Motor", "750W Heavy Duty", "1000W+ Commercial"]},
            "Cold Press Slow Juicer": {"Capacity / Power": ["500W Motor", "750W Heavy Duty"]},
            "Solo / Grill Microwave": {"Capacity / Power": ["20–23 Litres", "28–32 Litres"]},
            "Convection Microwave / OTG": {"Capacity / Power": ["20–23 Litres", "28–32 Litres", "40–60 Litres OTG"]},
            "Digital Air Fryer": {"Capacity / Power": ["4–6 Litres Air Fryer", "1800W–2200W Induction"]},
            "Induction Cooktop": {"Capacity / Power": ["1800W–2200W Induction"]},
            "Auto-Clean Kitchen Chimney": {"Capacity / Power": ["1200–1500 m³/hr Suction", "60 cm / 90 cm Chimney"]},
            "Built-In Gas Hob": {"Capacity / Power": ["60 cm / 90 cm Chimney"]},
        },
    },
    "Vacuum cleaners": {
        "Type": {
            "Cordless Stick Vacuum": {"Capacity / Suction": ["0.4–0.6 L Dustbin", "0.8–1.2 L Dustbin", "15–25 kPa Stick Suction", "HEPA H13 Filtration"], "Power": ["12V–18V Cordless", "22V–29V Li-Ion Cordless", "40–60 min Runtime"]},
            "2-in-1 Stick + Handheld": {"Capacity / Suction": ["0.4–0.6 L Dustbin", "0.8–1.2 L Dustbin", "15–25 kPa Stick Suction", "HEPA H13 Filtration"], "Power": ["12V–18V Cordless", "22V–29V Li-Ion Cordless", "40–60 min Runtime"]},
            "Robotic Vacuum & Mop": {"Capacity / Suction": ["0.4–0.6 L Dustbin", "3000–5000 Pa Robotic", "6000+ Pa LiDAR Mapping", "HEPA H13 Filtration"], "Power": ["40–60 min Runtime", "Auto-Empty Docking Station"]},
            "Wet & Dry Drum Vacuum": {"Capacity / Suction": ["8–10 L Wet & Dry", "15–20 L Wet & Dry", "21–30 L Heavy Duty", "HEPA H13 Filtration"], "Power": ["1000W–1200W", "1400W", "1600W", "1800W", "2000W", "2200W+"]},
            "Handheld Car / Sofa Vacuum": {"Capacity / Suction": ["0.4–0.6 L Dustbin", "15–25 kPa Stick Suction"], "Power": ["12V–18V Cordless", "22V–29V Li-Ion Cordless"]},
            "Canister / Bagless": {"Capacity / Suction": ["1.5–2.5 L Bagless", "HEPA H13 Filtration"], "Power": ["1000W–1200W", "1400W", "1600W", "1800W", "2000W"]},
            "Bagged Canister": {"Capacity / Suction": ["1.5–2.5 L Bagless", "HEPA H13 Filtration"], "Power": ["1000W–1200W", "1400W", "1600W", "1800W"]},
            "Industrial Heavy-Duty": {"Capacity / Suction": ["21–30 L Heavy Duty", "HEPA H13 Filtration"], "Power": ["1800W", "2000W", "2200W+"]},
        },
    },
    "Geysers and heaters": {
        "Type": {
            "Vertical Storage Geyser": {"Capacity / Wattage": ["5–6 Litres", "10 Litres", "15 Litres", "25 Litres", "35–50 Litres", "2000W Geyser / Heater"], "Star Rating & Safety": ["3 Star", "4 Star", "5 Star", "8 Bar High-Rise Pressure", "Glass-Lined Inner Tank", "Copper Heating Element", "Auto Thermal Cut-off", "Shockproof ABS Outer Body", "Digital Temp Display"]},
            "Horizontal Storage Geyser": {"Capacity / Wattage": ["10 Litres", "15 Litres", "25 Litres", "35–50 Litres", "2000W Geyser / Heater"], "Star Rating & Safety": ["3 Star", "4 Star", "5 Star", "8 Bar High-Rise Pressure", "Glass-Lined Inner Tank", "Copper Heating Element", "Auto Thermal Cut-off", "Shockproof ABS Outer Body"]},
            "Instant Water Geyser": {"Capacity / Wattage": ["1 Litre Instant", "3 Litres Instant", "5–6 Litres", "3000W / 4500W Instant"], "Star Rating & Safety": ["8 Bar High-Rise Pressure", "Copper Heating Element", "Auto Thermal Cut-off", "Shockproof ABS Outer Body"]},
            "Gas Water Geyser": {"Capacity / Wattage": ["5–6 Litres", "10 Litres"], "Star Rating & Safety": ["Copper Heating Element", "Auto Thermal Cut-off"]},
            "Oil-Filled Radiator (OFR)": {"Capacity / Wattage": ["2000W Geyser / Heater", "9-Fin / 11-Fin / 13-Fin OFR"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Tip-Over Safety Switch"]},
            "PTC Ceramic Fan Heater": {"Capacity / Wattage": ["2000W Geyser / Heater"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Shockproof ABS Outer Body", "Tip-Over Safety Switch"]},
            "Quartz / Halogen Room Heater": {"Capacity / Wattage": ["2000W Geyser / Heater"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Tip-Over Safety Switch"]},
            "Carbon / Infrared Heater": {"Capacity / Wattage": ["2000W Geyser / Heater"], "Star Rating & Safety": ["Auto Thermal Cut-off", "Tip-Over Safety Switch"]},
        },
    },
    "Air coolers and fans": {
        "Type": {
            "Desert Air Cooler": {"Capacity / Sweep": ["40–55 Litres", "60–75 Litres", "80–100+ Litres", "Honeycomb Cooling Pads", "Remote + Inverter Compatible"]},
            "Personal / Room Cooler": {"Capacity / Sweep": ["12–20 Litres", "25–35 Litres", "40–55 Litres", "Honeycomb Cooling Pads", "Remote + Inverter Compatible"]},
            "Tower Air Cooler": {"Capacity / Sweep": ["12–20 Litres", "25–35 Litres", "40–55 Litres", "Honeycomb Cooling Pads", "Remote + Inverter Compatible"]},
            "Window Air Cooler": {"Capacity / Sweep": ["40–55 Litres", "60–75 Litres", "Honeycomb Cooling Pads"]},
            "Commercial Tent Cooler": {"Capacity / Sweep": ["80–100+ Litres", "Honeycomb Cooling Pads"]},
            "BLDC Ceiling Fan": {"Capacity / Sweep": ["900 mm (36-inch) Fan", "1200 mm (48-inch) Fan", "1400 mm (56-inch) Fan", "Remote + Inverter Compatible"]},
            "Standard Induction Ceiling Fan": {"Capacity / Sweep": ["900 mm (36-inch) Fan", "1200 mm (48-inch) Fan", "1400 mm (56-inch) Fan"]},
        },
    },
    "Printers and networking": {
        "Device Type": {
            "Color Ink Tank Printer": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Auto Duplex + ADF", "A3 Wide Format", "Wireless + Mobile App Print", "20–35 PPM High Speed"]},
            "Mono Laser Printer": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Auto Duplex + ADF", "Wireless + Mobile App Print", "Ethernet LAN Port", "20–35 PPM High Speed"]},
            "Color Laser Printer": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Auto Duplex + ADF", "Wireless + Mobile App Print", "Ethernet LAN Port", "20–35 PPM High Speed"]},
            "Inkjet Cartridge Printer": {"Function & Speed": ["Print Only", "All-in-One (Print/Scan/Copy)", "Wireless + Mobile App Print"]},
            "Thermal Label Printer": {"Function & Speed": ["Print Only", "Wireless + Mobile App Print", "Ethernet LAN Port"]},
            "Wi-Fi 5 Dual-Band Router": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps"]},
            "Wi-Fi 6 AX Router": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps", "AX3000 (3000 Mbps)", "AX5400+ Gigabit"]},
            "Wi-Fi 6E / 7 Tri-Band": {"Function & Speed": ["Ethernet LAN Port", "AX3000 (3000 Mbps)", "AX5400+ Gigabit"]},
            "Mesh Wi-Fi 2/3-Pack": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps", "AX3000 (3000 Mbps)", "AX5400+ Gigabit"]},
            "4G/5G SIM Router & Extender": {"Function & Speed": ["Ethernet LAN Port", "1200–1800 Mbps", "AX3000 (3000 Mbps)"]},
        },
    },
    "Laptops and desktops": {
        "Type": {
            "Gaming Laptop": {"Processor": ["Intel Core i5", "Intel Core i7", "Intel Core i9", "AMD Ryzen 5", "AMD Ryzen 7", "AMD Ryzen 9"], "Storage & Graphics": ["512 GB NVMe SSD", "1 TB NVMe SSD", "2 TB NVMe SSD", "NVIDIA RTX 3050 / 4050", "NVIDIA RTX 4060 / 4070", "NVIDIA RTX 4080 / 4090"]},
            "Thin & Light Ultrabook": {"Processor": ["Intel Core i5", "Intel Core i7", "Intel Core Ultra 5 / 7", "AMD Ryzen 5", "AMD Ryzen 7", "Apple M2 / M3 / M4"], "Storage & Graphics": ["256 GB NVMe SSD", "512 GB NVMe SSD", "1 TB NVMe SSD", "Integrated Intel Iris / UHD", "AMD Radeon Integrated"]},
            "Chromebook": {"Processor": ["Intel Core i3", "Intel Core i5", "AMD Ryzen 3"], "RAM": ["4 GB DDR4", "8 GB DDR4", "8 GB DDR5"], "Storage & Graphics": ["256 GB NVMe SSD", "Integrated Intel Iris / UHD"]},
        },
    },
    "Power tools": {
        "Tool": {
            "Cordless Drill / Driver": {"Power": ["12V Cordless", "18V / 20V Brushless", "With Tool Kit Case"]},
            "Hammer Impact Drill": {"Power": ["18V / 20V Brushless", "500W – 650W", "750W – 850W", "With Tool Kit Case"]},
            "Angle Grinder (4-inch)": {"Power": ["18V / 20V Brushless", "750W – 850W", "900W – 1100W", "1200W – 1500W"]},
            "High-Pressure Car Washer": {"Power": ["1200W – 1500W", "1600W – 2000W+", "100–130 Bar Pressure"]},
            "Rotary Hammer (SDS)": {"Power": ["750W – 850W", "900W – 1100W", "1200W – 1500W", "With Tool Kit Case"]},
        },
    },
    "Gym equipment": {
        "Equipment": {
            "Motorised Treadmill": {"Weight / Power": ["1.5 HP – 2.0 HP Motor", "2.5 HP – 3.5 HP Motor", "4.0 HP+ Commercial", "100 kg Max User Weight", "120–150 kg Max Weight", "Foldable Space-Saver"]},
            "Manual Walking Pad": {"Weight / Power": ["1.5 HP – 2.0 HP Motor", "100 kg Max User Weight", "Foldable Space-Saver"]},
            "Spin / Upright Exercise Bike": {"Weight / Power": ["6–8 kg Flywheel", "100 kg Max User Weight", "120–150 kg Max Weight"]},
            "PVC / Rubber Dumbbell Set": {"Weight / Power": ["5–10 kg Pair", "15–20 kg Set", "30–50 kg Home Kit"]},
            "Adjustable Cast Iron Dumbbells": {"Weight / Power": ["15–20 kg Set", "30–50 kg Home Kit"]},
        },
    },
    "Medical devices": {
        "Device": {
            "Glucometer + Test Strips": {"Power & Features": ["25 / 50 / 100 Glucometer Strips", "Large Backlit LCD", "3–5 Year Warranty"]},
            "Upper-Arm Digital BP Monitor": {"Power & Features": ["USB-C + AA Battery", "AC Power Adapter Included", "100-Reading Memory", "WHO Hypertension Indicator", "Large Backlit LCD", "Voice Announcement", "3–5 Year Warranty"]},
            "Bluetooth Smart BP Monitor": {"Power & Features": ["USB-C + AA Battery", "Rechargeable Li-Ion", "100-Reading Memory", "WHO Hypertension Indicator", "Large Backlit LCD", "3–5 Year Warranty"]},
            "Piston Compressor Nebulizer": {"Power & Features": ["AC Power Adapter Included", "Adult + Child Mask", "3–5 Year Warranty"]},
            "Portable Mesh Nebulizer": {"Power & Features": ["USB-C + AA Battery", "Rechargeable Li-Ion", "Adult + Child Mask"]},
        },
    },
}


def rules_for(subcategory: str) -> dict[str, dict[str, dict[str, list[str]]]]:
    """Return cascading option filter rules for a given sub-category, if any."""
    return SPEC_DEPENDENCIES.get(subcategory, {})


def specs_for(category_name: str, subcategory: str, fallback_specs: dict[str, list[str]] | None = None) -> dict[str, list[str]]:
    """Return specification options for a given sub-category."""
    if (category_name, subcategory) in CATEGORY_SUBCATEGORY_SPECS:
        return CATEGORY_SUBCATEGORY_SPECS[(category_name, subcategory)]
    if subcategory in SUBCATEGORY_SPECS:
        return SUBCATEGORY_SPECS[subcategory]
    return {k: v for k, v in (fallback_specs or {}).items() if k != "Brand"}
