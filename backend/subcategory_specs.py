"""Product specification options for every sub-category.

Each sub-category maps to 2-4 specification fields (size, capacity, type,
wattage, material, etc.) so users can narrow down the exact product they want
before searching for top stores and online vendors.
"""
from __future__ import annotations

SUBCATEGORY_SPECS: dict[str, dict[str, list[str]]] = {
    # 1. Electronics & IT
    "Mobiles and smartphones": {
        "RAM": ["4 GB", "6 GB", "8 GB", "12 GB", "16 GB"],
        "Storage": ["64 GB", "128 GB", "256 GB", "512 GB", "1 TB"],
        "Network": ["5G", "4G LTE"],
        "Display": ["AMOLED / OLED", "LCD / IPS"],
    },
    "Laptops and desktops": {
        "Type": ["Thin & Light Laptop", "Gaming Laptop", "Business Laptop", "Desktop PC / All-in-One"],
        "Processor": ["Intel Core i3 / Ryzen 3", "Intel Core i5 / Ryzen 5", "Intel Core i7 / Ryzen 7", "Apple M-Series"],
        "RAM": ["8 GB", "16 GB", "32 GB"],
        "Storage": ["512 GB SSD", "1 TB SSD"],
    },
    "Tablets and accessories": {
        "Type": ["Wi-Fi Tablet", "5G / LTE Tablet", "Stylus / Keyboard Case"],
        "Screen Size": ["8–9 inch", "10–11 inch", "12+ inch"],
        "Storage": ["64 GB", "128 GB", "256 GB", "512 GB"],
    },
    "Televisions and home theatre": {
        "Screen Size / Type": ["32 inch", "43 inch", "50–55 inch", "65 inch+", "Soundbar / Home Theatre"],
        "Panel": ["4K QLED / OLED", "4K LED", "Full HD / HD Ready"],
        "Smart OS": ["Google TV / Android TV", "WebOS / Tizen"],
    },
    "Cameras and photography": {
        "Camera Type": ["Mirrorless", "DSLR", "Action Camera", "Security / CCTV Camera", "Camera Lens / Tripod"],
        "Resolution": ["24 MP / 4K", "30+ MP / 4K 60fps", "Full HD 1080p"],
    },
    "Printers and networking": {
        "Device Type": ["Ink Tank Printer", "Laser Printer", "Wi-Fi 6 Router", "Mesh Wi-Fi System"],
        "Function": ["Print Only", "All-in-One (Print/Scan/Copy)", "Dual-Band / Tri-Band"],
    },
    "Smartwatches and wearables": {
        "Type": ["Bluetooth Calling Smartwatch", "AMOLED Fitness Watch", "GPS Sports Watch", "Fitness Band"],
        "Display Size": ["1.3–1.43 inch AMOLED", "1.8–1.96 inch", "Compact Band"],
        "Water Resistance": ["IP67 / IP68", "5 ATM Swimproof"],
    },
    "Computer components": {
        "Component": ["SSD / NVMe Drive", "RAM Module", "Graphics Card (GPU)", "Processor (CPU)", "Motherboard / PSU", "Monitor"],
        "Capacity / Spec": ["500 GB / 1 TB", "16 GB / 32 GB DDR5", "8 GB+ VRAM", "24–27 inch IPS"],
    },

    # 2. Home Appliances
    "Refrigerators and freezers": {
        "Capacity": ["Under 200 Litres", "200–300 Litres", "300–450 Litres", "500+ Litres (Side-by-Side)"],
        "Door Type": ["Single Door", "Double Door (Frost Free)", "Side-by-Side / French Door", "Deep Freezer"],
        "Energy Rating": ["3 Star", "4 Star", "5 Star"],
    },
    "Washing machines": {
        "Capacity": ["6.5 kg", "7 kg", "8 kg", "9 kg+"],
        "Type": ["Front Load Fully Automatic", "Top Load Fully Automatic", "Semi-Automatic"],
        "Motor": ["Inverter Direct Drive", "Standard"],
    },
    "Air conditioners": {
        "Capacity": ["1 Ton", "1.5 Ton", "2 Ton"],
        "Type": ["Split Inverter AC", "Window AC", "Hot & Cold AC"],
        "Star Rating": ["3 Star", "4 Star", "5 Star"],
    },
    "Air coolers and fans": {
        "Type": ["Desert Air Cooler", "Personal / Room Cooler", "BLDC Ceiling Fan", "Pedestal / Table Fan"],
        "Capacity / Sweep": ["20–35 Litres", "40–65 Litres", "70+ Litres", "1200 mm Sweep"],
    },
    "Water purifiers": {
        "Purification": ["RO + UV + UF", "RO + UV + Mineral / Copper", "UV + UF (Non-RO)", "Gravity / Non-Electric"],
        "Storage Capacity": ["7 Litres", "8 Litres", "10 Litres", "12 Litres+", "Commercial (25+ LPH)"],
        "Mounting": ["Wall-mounted", "Countertop", "Under-sink"],
    },
    "Kitchen appliances": {
        "Appliance": ["Mixer Grinder", "Microwave / OTG", "Air Fryer", "Induction Cooktop", "Dishwasher", "Chimney"],
        "Capacity / Power": ["500W – 750W", "1000W+", "20–32 Litres", "4–6 Litres", "12–14 Place Settings"],
    },
    "Vacuum cleaners": {
        "Type": ["Cordless Stick", "Canister / Drum", "Robotic Vacuum & Mop", "Wet & Dry", "Handheld"],
        "Capacity / Suction": ["0.5–1 L (15–25 kPa)", "10–20 L Wet & Dry", "20+ L Heavy Duty", "3000+ Pa Robotic"],
        "Power": ["Cordless / Battery", "1200W – 1600W", "2000W+"],
    },
    "Geysers and heaters": {
        "Type": ["Storage Water Geyser", "Instant Water Geyser", "Gas Geyser", "Oil-Filled Room Heater", "Fan / Quartz Room Heater"],
        "Capacity / Wattage": ["3 Litres", "6 Litres", "10 Litres", "15 Litres", "25 Litres", "2000W Room Heater"],
        "Star Rating": ["5 Star", "4 Star", "3 Star"],
    },

    # 3. Fashion & Lifestyle
    "Men's clothing": {
        "Item": ["Formal Shirt", "Casual Shirt / T-Shirt", "Jeans / Trousers", "Kurta / Ethnic", "Jacket / Blazer"],
        "Size": ["S", "M", "L", "XL", "XXL"],
        "Fabric": ["100% Cotton", "Linen", "Denim", "Cotton Blend"],
    },
    "Women's clothing": {
        "Item": ["Kurti / Kurta Set", "Western Top / Dress", "Jeans / Trousers", "Winterwear"],
        "Size": ["XS", "S", "M", "L", "XL", "XXL"],
        "Fabric": ["Cotton", "Rayon", "Georgette", "Linen"],
    },
    "Kids' clothing": {
        "Age Group": ["0–2 years", "2–5 years", "6–9 years", "10–14 years"],
        "Item": ["T-Shirts & Shorts", "Frocks & Dresses", "Ethnic Wear", "Winterwear"],
    },
    "Sarees and ethnic wear": {
        "Fabric": ["Banarasi Silk", "Kanjivaram Silk", "Cotton Handloom", "Georgette / Chiffon", "Organza"],
        "Occasion": ["Bridal / Wedding", "Festive / Party", "Daily / Office Wear"],
    },
    "Footwear": {
        "Category": ["Men's Running / Sports Shoes", "Men's Formal Shoes", "Women's Heels / Sandals", "Casual Sneakers"],
        "Size (UK)": ["UK 5", "UK 6", "UK 7", "UK 8", "UK 9", "UK 10", "UK 11"],
    },
    "Watches": {
        "Type": ["Analog Quartz", "Automatic Mechanical", "Chronograph", "Digital Sports"],
        "Strap Material": ["Stainless Steel", "Genuine Leather", "Silicone / Resin"],
        "For": ["Men", "Women", "Unisex"],
    },
    "Handbags and luggage": {
        "Type": ["Women's Handbag / Tote", "Laptop Bag / Briefcase", "Sling / Crossbody Bag", "Duffel Bag"],
        "Material": ["Genuine Leather", "Vegan / PU Leather", "Canvas / Nylon"],
    },
    "Jewellery and accessories": {
        "Item": ["Necklace Set", "Earrings / Jhumkas", "Bangles / Bracelet", "Sunglasses / Belts"],
        "Style": ["Traditional / Kundan", "Oxidised Silver", "Modern / Minimal"],
    },

    # 4. Grocery & Food
    "Rice, wheat and grains": {
        "Product": ["Basmati Rice", "Sona Masoori / Non-Basmati Rice", "Whole Wheat Atta", "Millets / Quinoa"],
        "Pack Size": ["1 kg", "5 kg", "10 kg", "25 kg"],
    },
    "Pulses and lentils": {
        "Variety": ["Toor Dal", "Moong Dal", "Masoor Dal", "Chana Dal", "Kabuli Chana / Rajma"],
        "Pack Size": ["500 g", "1 kg", "2 kg", "5 kg"],
    },
    "Edible oils and ghee": {
        "Type": ["Sunflower Oil", "Mustard Oil (Kachi Ghani)", "Groundnut Oil", "Olive Oil", "Pure Cow / Buffalo Ghee"],
        "Pack Size": ["500 ml", "1 Litre", "5 Litres", "15 Litre Tin"],
    },
    "Spices and masalas": {
        "Type": ["Whole Spices", "Turmeric / Chilli / Coriander Powder", "Blended Masalas (Garam / Biryani)"],
        "Pack Size": ["100 g", "250 g", "500 g", "1 kg"],
    },
    "Snacks and beverages": {
        "Product": ["Assam / Darjeeling Tea", "Instant / Filter Coffee", "Namkeen / Dry Fruits", "Biscuits & Cookies", "Juices"],
        "Pack Size": ["250 g", "500 g", "1 kg", "Family / Bulk Pack"],
    },
    "Dairy products": {
        "Product": ["A2 / Full Cream Milk", "Paneer / Tofu", "Butter & Cheese", "Curd / Yogurt"],
        "Pack Size": ["200 g / 250 ml", "500 g / 500 ml", "1 kg / 1 Litre"],
    },
    "Fruits and vegetables": {
        "Type": ["Fresh Seasonal Fruits", "Leafy & Daily Vegetables", "Organic / Hydroponic Produce"],
        "Pack Size": ["500 g", "1 kg", "3 kg+ Combo Box"],
    },
    "Packaged and organic foods": {
        "Product": ["Organic Honey / Jaggery", "Breakfast Cereals / Oats", "Ready-to-Eat Meals", "Peanut Butter / Spreads"],
        "Pack Size": ["250 g", "500 g", "1 kg"],
    },

    # 5. Beauty & Personal Care
    "Skincare": {
        "Product": ["Face Serum", "Sunscreen SPF 50", "Moisturiser / Cream", "Face Wash / Cleanser"],
        "Skin Type": ["Oily / Acne-prone", "Dry", "Sensitive", "All Skin Types"],
        "Size": ["30 ml", "50 ml", "100 ml", "200 ml"],
    },
    "Haircare": {
        "Product": ["Shampoo", "Hair Oil", "Conditioner / Mask", "Hair Serum"],
        "Concern": ["Anti-Hair Fall", "Anti-Dandruff", "Dry / Frizzy Hair"],
        "Size": ["100 ml", "200 ml", "400 ml", "1 Litre"],
    },
    "Cosmetics and makeup": {
        "Product": ["Foundation / Concealer", "Matte Lipstick", "Kajal / Eyeliner", "Compact / Primer"],
        "Finish": ["Matte", "Dewy / Hydrating", "Waterproof"],
    },
    "Perfumes": {
        "Concentration": ["Eau de Parfum (EDP)", "Eau de Toilette (EDT)", "Attar / Concentrated Oil", "Body Mist / Deo"],
        "Volume": ["30 ml", "50 ml", "100 ml", "150 ml"],
        "For": ["Men", "Women", "Unisex"],
    },
    "Personal hygiene": {
        "Product": ["Electric Toothbrush", "Sanitary / Menstrual Care", "Handwash / Sanitizer", "Oral Irrigator"],
        "Pack Size": ["Single Unit", "Value / Refill Pack"],
    },
    "Grooming products": {
        "Product": ["Beard Trimmer", "Electric Shaver", "Hair Dryer", "Hair Straightener"],
        "Power / Runtime": ["60+ min Cordless", "90+ min USB-C", "1200W–2000W"],
    },
    "Bath and body care": {
        "Product": ["Body Wash / Shower Gel", "Body Lotion / Butter", "Handmade / Herbal Soap", "Body Scrub"],
        "Size": ["200 ml", "400 ml", "750 ml+"],
    },

    # 6. Home & Furniture
    "Sofas and living room furniture": {
        "Type": ["3-Seater Sofa", "L-Shaped Sectional Sofa", "Recliner", "Coffee Table / TV Unit"],
        "Material": ["Solid Sheesham / Teak Wood", "Fabric Upholstery", "Leatherette"],
    },
    "Beds and mattresses": {
        "Size": ["Single (72x36 in)", "Queen (78x60 in)", "King (78x72 in)"],
        "Product": ["Orthopedic Memory Foam Mattress", "Spring Mattress", "Wooden Bed with Storage", "Hydraulic Bed"],
        "Thickness": ["6 inch", "8 inch", "10 inch"],
    },
    "Dining furniture": {
        "Seating": ["2-Seater", "4-Seater", "6-Seater", "8-Seater"],
        "Material": ["Solid Sheesham Wood", "Marble Top", "Glass & Metal"],
    },
    "Kitchen storage": {
        "Type": ["Airtight Container Set", "Borosilicate Glass Containers", "Stainless Steel Dabba Set", "Kitchen Rack / Trolley"],
        "Set Size": ["Set of 6", "Set of 12", "Set of 18+"],
    },
    "Home décor": {
        "Item": ["Decorative Wall Clock", "Wall Art / Mirrors", "Ceramic Vases / Planters", "Indoor Fountain / Showpiece"],
        "Material": ["Metal", "Wood", "Ceramic / Resin"],
    },
    "Lighting": {
        "Type": ["LED Bulbs / Battens", "Ceiling Panel / Chandelier", "Smart Wi-Fi Bulb / Strip", "Floor / Table Lamp"],
        "Wattage": ["9W – 12W", "18W – 24W", "36W+"],
    },
    "Curtains and furnishings": {
        "Item": ["Blackout Window / Door Curtains", "Cotton Bedsheet Set", "Comforter / Duvet", "Cushion Covers"],
        "Size": ["5 ft Window", "7 ft / 9 ft Door", "Queen / King"],
    },
    "Bathroom accessories": {
        "Item": ["Shower Head / Mixer", "Wall Shelf / Towel Rack", "Soap Dispenser Set", "Anti-slip Bath Mat"],
        "Material": ["Stainless Steel 304", "Brass Chrome", "ABS Plastic"],
    },

    # 7. Industrial, Hardware & Electrical
    "Power tools": {
        "Tool": ["Cordless Drill / Driver", "Hammer Drill", "Angle Grinder", "Circular / Jigsaw", "Pressure Washer"],
        "Power": ["12V / 18V Cordless", "500W – 850W", "1000W+"],
    },
    "Hand tools": {
        "Type": ["Spanner / Wrench Set", "Screwdriver & Plier Kit", "Socket Set", "Measuring Tape / Laser Level"],
        "Pieces": ["10–25 Piece Kit", "40–100+ Piece Kit"],
    },
    "Electrical equipment": {
        "Product": ["MCB / Distribution Board", "Voltage Stabilizer", "Copper Wiring Cable", "Inverter / UPS"],
        "Capacity": ["1 kVA – 2 kVA", "3 kVA – 5 kVA", "1.5 sq mm – 4 sq mm"],
    },
    "Plumbing materials": {
        "Product": ["CPVC / UPVC Pipes & Fittings", "Submersible / Monoblock Water Pump", "Brass Valves & Taps", "Water Tank"],
        "Capacity / Size": ["0.5 HP – 1 HP Pump", "1.5 HP – 2 HP Pump", "500 L – 1000 L Tank", "1/2 inch – 1 inch"],
    },
    "Building materials": {
        "Product": ["Waterproofing Chemical", "Plywood / MDF Sheets", "Adhesives & Sealants", "Hardware Hinges & Locks"],
        "Grade": ["BWR / Marine Grade", "Exterior / Structural"],
    },
    "Safety equipment": {
        "Item": ["Safety Shoes (Steel Toe)", "Safety Helmet & Harness", "Fire Extinguisher", "Welding / Industrial Gloves"],
        "Capacity / Standard": ["2 kg – 6 kg ABC Extinguisher", "ISI / EN Certified"],
    },
    "Industrial machinery": {
        "Machine": ["Air Compressor", "Welding Machine", "CNC / Lathe Machine", "Diesel Generator"],
        "Capacity": ["2 HP – 5 HP", "10 HP+ (35+ CFM)", "200A – 400A", "5 kVA – 25 kVA"],
    },
    "Solar equipment": {
        "Product": ["Solar Charge Controller (MPPT)", "Solar DC Cable & MC4", "Solar Street Light", "Solar Mounting Structure"],
        "Capacity": ["30A – 60A", "30W – 100W Light", "1 kW – 5 kW Kit"],
    },

    # 8. Agriculture & Farming
    "Seeds and saplings": {
        "Crop Type": ["Vegetable Seeds (Hybrid)", "Paddy / Wheat / Maize Seeds", "Fruit Grafted Saplings", "Fodder Seeds"],
        "Pack Size": ["100 g", "500 g", "1 kg", "5 kg+"],
    },
    "Fertilizers": {
        "Type": ["Organic Vermicompost / Neem Cake", "NPK Water-Soluble", "Micronutrient Mix", "Bio-Fertilizer"],
        "Pack Size": ["1 kg", "5 kg", "25 kg", "50 kg Bag"],
    },
    "Crop protection products": {
        "Type": ["Organic Neem Oil Pesticide", "Fungicide", "Herbicide", "Insect Traps / Pheromone Lures"],
        "Pack Size": ["250 ml", "500 ml", "1 Litre", "5 Litres"],
    },
    "Irrigation equipment": {
        "System": ["Drip Irrigation Kit", "Sprinkler System", "HDPE / Lay-Flat Pipe", "Rain Gun"],
        "Coverage": ["0.5 Acre Kit", "1 Acre Kit", "2–5 Acre Kit"],
    },
    "Agricultural machinery": {
        "Machine": ["Power Tiller / Mini Weeder", "Brush Cutter", "Battery / Petrol Knapsack Sprayer", "Chaff Cutter"],
        "Capacity / Engine": ["16–20 L Sprayer", "52cc 2-Stroke / 4-Stroke", "5 HP – 9 HP"],
    },
    "Farm tools": {
        "Tool": ["Pruning Secateurs / Shears", "Soil pH & Moisture Meter", "Spade / Hoe / Sickle Set", "Tarpaulin Sheet"],
        "Size": ["Standard Handheld", "Heavy Duty"],
    },
    "Animal feed": {
        "Livestock": ["Dairy Cattle Feed", "Poultry Feed", "Goat / Sheep Feed", "Fish Feed"],
        "Pack Size": ["10 kg", "25 kg", "50 kg Bag"],
    },
    "Greenhouse equipment": {
        "Item": ["UV Stabilized Polyhouse Film", "Shade Net (50% / 75%)", "Fogger / Mist System", "Seedling Pro Trays"],
        "Size": ["200 Micron Film", "3m x 50m Roll", "Pack of 50 Trays"],
    },

    # 9. Automotive
    "Cars and two-wheelers": {
        "Vehicle Type": ["Electric Scooter", "125cc–160cc Commuter Bike", "350cc+ Cruiser Bike", "Hatchback / Compact SUV"],
        "Fuel / Range": ["100+ km EV Range", "Petrol / CNG", "EV / Hybrid"],
    },
    "Spare parts": {
        "Part": ["Brake Pads & Discs", "Air / Oil Filter", "Clutch Plate Kit", "Headlight / LED Bulb", "Spark Plug"],
        "Vehicle": ["Two-Wheeler", "Four-Wheeler (Car)"],
    },
    "Tyres and batteries": {
        "Product": ["Car Tubeless Tyre", "Bike / Scooter Tubeless Tyre", "Car Battery", "Two-Wheeler Battery"],
        "Size / Capacity": ["14–16 inch Tyre", "17–18 inch Tyre", "35Ah – 65Ah Battery", "4Ah – 9Ah Battery"],
    },
    "Lubricants": {
        "Type": ["Synthetic Car Engine Oil (5W-30 / 5W-40)", "Bike Engine Oil (10W-30 / 20W-40)", "Coolant & Brake Fluid"],
        "Pack Size": ["1 Litre", "3.5 Litres", "5 Litres"],
    },
    "Helmets": {
        "Type": ["Full Face Helmet", "Modular / Flip-Up Helmet", "Open Face Helmet"],
        "Certification": ["ISI + DOT / ECE", "ISI Certified"],
        "Size": ["M (57–58 cm)", "L (59–60 cm)", "XL (61–62 cm)"],
    },
    "Car accessories": {
        "Accessory": ["Dash Camera (Dual / 4K)", "Portable Tyre Inflator", "Android Stereo / CarPlay", "Seat Covers & Mats"],
        "Feature": ["Wi-Fi + GPS", "12V Digital Auto-Stop", "9–10 inch Display", "Custom Fit"],
    },
    "Vehicle maintenance products": {
        "Product": ["Car & Bike Wash Shampoo / Wax", "Microfibre Cloths & Polish", "Chain Lube & Cleaner", "OBD2 Scanner"],
        "Pack": ["500 ml – 1 Litre", "Complete Detailing Kit"],
    },

    # 10. Books, Education & Stationery
    "School textbooks": {
        "Board": ["CBSE (NCERT)", "ICSE / ISC", "State Board"],
        "Class": ["Class 1–5", "Class 6–8", "Class 9–10", "Class 11–12"],
    },
    "Competitive exam books": {
        "Exam": ["UPSC Civil Services", "JEE Main & Advanced", "NEET UG", "GATE / CAT", "SSC / Banking"],
        "Edition": ["2026–27 Latest Edition", "Previous Year Solved Papers"],
    },
    "Medical books": {
        "Subject": ["MBBS Anatomy / Physiology", "Pathology & Pharmacology", "NEET PG / INI-CET Prep", "Clinical Medicine"],
        "Edition": ["Latest International / Indian Edition"],
    },
    "Engineering books": {
        "Branch": ["Computer Science & AI", "Mechanical / Civil", "Electronics & Electrical"],
        "Type": ["University Textbook", "GATE / ESE Prep"],
    },
    "Office stationery": {
        "Item": ["A4 Copier Paper (75/80 GSM)", "Pens & Markers Pack", "Notebooks / Registers", "Files & Folders"],
        "Pack Size": ["Single Ream / Pack", "5-Ream Box / Bulk Pack"],
    },
    "Educational toys": {
        "Category": ["STEM Robotics / Electronics Kit", "Wooden Montessori Toys", "Math / Language Flashcards", "Science Experiment Kit"],
        "Age Group": ["3–5 years", "6–9 years", "10+ years"],
    },
    "Laboratory equipment": {
        "Equipment": ["Compound / Digital Microscope", "Chemistry Glassware Kit", "Digital Multimeter / Breadboard", "Analytical Balance"],
        "Level": ["School Lab", "College / Research Lab"],
    },
    "Online learning subscriptions": {
        "Domain": ["Coding & AI / Data Science", "Competitive Exam Prep (JEE/NEET/UPSC)", "School K-12", "Design & Business"],
        "Duration": ["3 Months", "6 Months", "1 Year"],
    },

    # 11. Sports & Fitness
    "Gym equipment": {
        "Equipment": ["Adjustable Dumbbell Set", "Motorised Treadmill", "Exercise Spin Bike", "Multi-Purpose Gym Bench", "Pull-Up Bar / Resistance Bands"],
        "Weight / Power": ["10–20 kg", "30–50 kg", "2 HP – 3 HP Motor", "120+ kg Max User Weight"],
    },
    "Yoga": {
        "Product": ["Anti-Slip Yoga Mat", "Natural Rubber / Cork Mat", "Yoga Blocks & Strap", "Meditation Cushion"],
        "Thickness": ["4 mm", "6 mm", "8 mm"],
    },
    "Cricket": {
        "Item": ["English Willow Bat", "Kashmir Willow Bat", "Full Cricket Kit", "Leather / Tennis Balls"],
        "Size": ["Short Handle (Adult)", "Size 5 / 6 (Junior)"],
    },
    "Badminton": {
        "Item": ["Carbon Graphite Racket", "Feather / Nylon Shuttlecocks", "Badminton Kit Bag & Grip"],
        "Weight / Tension": ["4U (80–84 g)", "3U (85–89 g)", "26–30 lbs Tension"],
    },
    "Football": {
        "Item": ["FIFA Quality / Match Football", "Football Studs / Turf Shoes", "Goalkeeper Gloves & Shin Guards"],
        "Size": ["Size 5 (Standard)", "Size 4 (Youth)"],
    },
    "Cycling": {
        "Type": ["MTB (21-Speed Gear)", "Hybrid / City Bike", "Road Bike", "Kids Cycle"],
        "Wheel Size": ["20 inch", "24 inch", "26 inch", "27.5 / 29 inch"],
        "Brakes": ["Dual Disc Brakes", "V-Brakes"],
    },

    # 12. Baby & Kids
    "Baby food": {
        "Type": ["Infant Milk Formula (Stage 1–4)", "Cereal / Rice Porridge", "Organic Fruit Puree"],
        "Age": ["0–6 months", "6–12 months", "12+ months"],
        "Pack Size": ["300 g – 400 g", "800 g+ Refill"],
    },
    "Diapers": {
        "Style": ["Pant Style", "Tape Style", "Cloth Diapers"],
        "Size": ["Newborn / S", "Medium (M)", "Large (L)", "XL / XXL"],
        "Pack Count": ["40–50 Count", "64–84 Count", "100+ Mega Pack"],
    },
    "Toys": {
        "Type": ["Building Blocks / LEGO", "Remote Control Car / Drone", "Soft Plush Toy", "Musical Infant Toy"],
        "Age": ["0–2 years", "3–6 years", "7+ years"],
    },
    "Strollers": {
        "Type": ["Compact Travel Stroller", "Reversible Handle Pram", "3-in-1 Travel System"],
        "Max Weight": ["Up to 15 kg", "Up to 22 kg"],
    },
    "Clothing": {
        "Age": ["0–6 months", "6–24 months", "2–6 years"],
        "Type": ["Organic Cotton Onesies / Rompers", "Daily Wear Sets", "Winter Sweaters"],
    },
    "Feeding products": {
        "Item": ["Anti-Colic Feeding Bottles", "Electric Bottle Sterilizer", "Silicone Baby Feeding Set", "High Chair"],
        "Material": ["BPA-Free PP", "Borosilicate Glass", "Food-Grade Silicone"],
    },

    # 13. Healthcare & Medical
    "Medical devices": {
        "Device": ["Digital BP Monitor", "Glucometer + Strips", "Compressor / Mesh Nebulizer", "Pulse Oximeter", "IR Thermometer"],
        "Power": ["USB / Rechargeable", "AA Battery / AC Adapter"],
    },
    "Diagnostic equipment": {
        "Equipment": ["ECG / Smart Health Monitor", "Digital Weighing & Body Fat Scale", "Stethoscope", "Otoscope"],
        "Grade": ["Home Monitoring", "Clinical / Doctor Grade"],
    },
    "Mobility aids": {
        "Product": ["Foldable Wheelchair", "Commode Chair", "Walking Stick / Quad Cane", "Walker / Rollator"],
        "Material": ["Lightweight Aluminium", "Chromed Steel"],
    },
    "Health accessories": {
        "Item": ["Orthopedic Knee / Lumbar Support", "Electric Heating Pad", "Cervical Memory Foam Pillow", "First Aid Kit"],
        "Size": ["S / M", "L / XL", "Universal"],
    },

    # 14. Toys & Games
    "Educational toys": {
        "Type": ["STEM / Coding Kit", "Magnetic Tiles", "Wooden Activity Cube", "Globe / Solar System"],
        "Age": ["3–5 years", "6–9 years", "10+ years"],
    },
    "Board games": {
        "Game Type": ["Strategy (Catan / Ticket to Ride / Chess)", "Family Classic (Monopoly / Scrabble)", "Party Card Game"],
        "Players": ["2 Players", "2–6 Players", "6+ Players"],
    },
    "Puzzles": {
        "Type": ["Jigsaw Puzzle", "Speed Cube (3x3 / 4x4)", "Wooden 3D Brain Teaser"],
        "Pieces": ["100–300 Pieces", "500–1000 Pieces", "2000+ Pieces"],
    },
    "Outdoor toys": {
        "Item": ["Kids Scooter (3-Wheel / 2-Wheel)", "Trampoline / Slide", "Water Gun / Inflatable Pool", "Badminton / Frisbee Set"],
        "Age": ["3–5 years", "6–10 years"],
    },

    # 15. Pet Supplies
    "Pet food": {
        "Pet": ["Dog", "Cat", "Bird / Fish"],
        "Life Stage": ["Puppy / Kitten", "Adult", "Senior"],
        "Pack Size": ["1 kg – 1.5 kg", "3 kg", "10 kg – 15 kg"],
    },
    "Grooming": {
        "Product": ["Anti-Tick / Oatmeal Shampoo", "Deshedding Brush / Comb", "Cordless Pet Trimmer", "Nail Clipper"],
        "Pet": ["Dog", "Cat", "Dog & Cat"],
    },
    "Accessories": {
        "Item": ["Harness & Leash", "Orthopedic Pet Bed", "Cat Litter Box & Litter", "Automatic Feeder / Fountain"],
        "Size": ["Small Breed", "Medium Breed", "Large Breed"],
    },
    "Veterinary supplies": {
        "Product": ["Deworming & Tick Spot-On", "Calcium / Coat Supplement", "Wound Spray & Ear Cleaner"],
        "Pet": ["Dog", "Cat"],
    },

    # 16. Jewellery & Precious Items
    "Gold jewellery": {
        "Item": ["Gold Chain / Necklace", "Gold Ring", "Gold Earrings / Bangles", "24K Gold Coin / Bar"],
        "Purity": ["22K (916 BIS Hallmarked)", "18K", "24K (999)"],
    },
    "Silver articles": {
        "Item": ["Silver Puja Thali / Diya", "Silver Coin / Bar", "925 Silver Jewellery", "Silver Dinnerware"],
        "Weight / Purity": ["999 Pure Silver (10g–100g)", "925 Sterling Silver"],
    },
    "Diamonds": {
        "Item": ["Diamond Ring", "Diamond Stud Earrings", "Diamond Pendant", "Mangalsutra"],
        "Certification": ["IGI / SGL Certified", "18K / 14K Gold Setting"],
    },
    "Imitation jewellery": {
        "Style": ["Bridal Kundan / Polki Set", "American Diamond (AD)", "Temple / Matte Gold Plated", "Oxidised Silver"],
        "Item": ["Full Necklace Set", "Earrings", "Bangles"],
    },

    # 17. Gifts & Handicrafts
    "Indian handicrafts": {
        "Craft": ["Brass Dhokra / Moradabad Art", "Jaipur Blue Pottery", "Saharanpur Wood Carving", "Bidriware / Terracotta"],
        "Use": ["Home Décor", "Corporate / Festive Gifting"],
    },
    "Paintings": {
        "Style": ["Madhubani / Warli Folk Art", "Pichwai / Tanjore Art", "Modern Canvas Painting"],
        "Size": ["12x18 inch", "18x24 inch", "24x36 inch+"],
    },
    "Handmade products": {
        "Item": ["Handmade Scented Soy Candles", "Macrame Wall Hanging", "Handwoven Bamboo Basket", "Artisan Ceramic Mugs"],
        "Pack": ["Single Piece", "Gift Set"],
    },
    "Gift hampers": {
        "Theme": ["Dry Fruits & Sweets Hamper", "Gourmet Coffee / Tea Box", "Luxury Spa & Wellness Set", "Corporate Tech Gift Set"],
        "Budget": ["Under ₹1,000", "₹1,000 – ₹2,500", "₹2,500+"],
    },

    # 18. Travel & Luggage
    "Suitcases": {
        "Size": ["Cabin (55 cm / 20 in)", "Medium Check-in (65 cm / 24 in)", "Large Check-in (75 cm / 28 in)", "Set of 3"],
        "Material": ["Polycarbonate Hard-Shell", "Polypropylene", "Soft-Sided Nylon"],
        "Lock": ["TSA Number Lock", "Standard Number Lock"],
    },
    "Backpacks": {
        "Type": ["Laptop Backpack", "Anti-Theft / USB Travel Backpack", "Rucksack / Trekking Pack"],
        "Capacity": ["20–30 Litres", "35–45 Litres", "50–70 Litres"],
    },
    "Travel accessories": {
        "Item": ["Universal Travel Adapter", "Memory Foam Neck Pillow", "Compression Packing Cubes", "Digital Luggage Scale"],
        "Pack": ["Single Item", "Travel Combo Kit"],
    },
    "Camping equipment": {
        "Item": ["Waterproof Camping Tent", "Sleeping Bag", "Portable Camping Stove / Lantern", "Folding Camp Chair"],
        "Capacity": ["2 Person", "4 Person", "6 Person"],
    },

    # 19. Office & Business Supplies
    "Office furniture": {
        "Item": ["Ergonomic Mesh Office Chair", "Executive Leatherette Chair", "Height-Adjustable Standing Desk", "Filing Cabinet"],
        "Features": ["Lumbar Support + 3D Armrest", "Electric Dual Motor", "Lockable Steel"],
    },
    "Printers": {
        "Type": ["High-Speed Laser Multifunction", "Color Ink Tank Business Printer", "Thermal Barcode / Label Printer"],
        "Connectivity": ["Wi-Fi + Ethernet + Duplex"],
    },
    "Stationery": {
        "Item": ["Bulk A4 Paper Cartons", "Whiteboard & Markers", "Paper Shredder", "Lamination / Binding Machine"],
        "Capacity": ["8–12 Sheet Shredder", "A3 / A4 Laminator", "Bulk Pack"],
    },
    "Packaging materials": {
        "Item": ["Corrugated Shipping Boxes", "Bubble Wrap & Stretch Film", "BOPP Packing Tape", "Tamper-Proof Courier Bags"],
        "Pack Size": ["Pack of 50", "Pack of 100+", "Industrial Roll"],
    },

    # 20. Renewable Energy
    "Solar panels": {
        "Wattage": ["100W – 200W", "330W – 400W", "540W – 550W+", "1 kW – 5 kW Rooftop Kit"],
        "Cell Type": ["Mono PERC Half-Cut", "TOPCon / Bifacial", "Polycrystalline"],
    },
    "Inverters": {
        "Capacity": ["1 kVA – 2 kVA", "3 kVA – 5 kVA", "5 kVA – 10 kVA"],
        "Type": ["Hybrid MPPT Solar Inverter", "On-Grid String Inverter", "Off-Grid PWM/MPPT"],
    },
    "Batteries": {
        "Capacity": ["100 Ah", "150 Ah", "200 Ah", "48V 100Ah Lithium"],
        "Type": ["C10 Solar Tubular Lead-Acid", "LiFePO4 Lithium-Ion"],
    },
    "Solar water heaters": {
        "Capacity": ["100 LPD", "200 LPD", "300 LPD", "500 LPD"],
        "Type": ["ETC (Evacuated Tube)", "FPC (Flat Plate, Hard Water)"],
    },
    "Solar pumps": {
        "Capacity": ["1 HP", "2 HP", "3 HP", "5 HP"],
        "Type": ["DC Submersible", "AC Surface / Submersible"],
    },

    # 21. Construction & Real Estate Supplies
    "Cement": {
        "Grade": ["OPC 53 Grade", "OPC 43 Grade", "PPC (Portland Pozzolana)", "White Cement"],
        "Quantity": ["50 kg Bag", "Bulk (50+ Bags)"],
    },
    "Steel": {
        "Product": ["TMT Bars (Fe 550D)", "TMT Bars (Fe 500D)", "MS Structural Steel / Pipes"],
        "Diameter": ["8 mm / 10 mm", "12 mm / 16 mm", "20 mm+"],
    },
    "Tiles": {
        "Type": ["Double-Charge Vitrified", "GVT / PGVT Marble Finish", "Ceramic Wall Tiles", "Outdoor Parking Tiles"],
        "Size": ["2x2 ft (600x600 mm)", "2x4 ft (600x1200 mm)", "12x18 inch"],
    },
    "Sanitaryware": {
        "Item": ["One-Piece Western Commode", "Wall-Hung WC + Concealed Tank", "Table-Top Wash Basin", "CP Brass Faucets"],
        "Finish": ["Glossy Ceramic White", "Matte Black / Chrome"],
    },
    "Paints": {
        "Type": ["Interior Luxury Emulsion", "Exterior Weatherproof Emulsion", "Waterproof Primer / Putty", "Wood & Metal Enamel"],
        "Pack Size": ["1 Litre", "4 Litres", "10 Litres", "20 Litres"],
    },
    "Doors and windows": {
        "Material": ["uPVC Sliding Window", "Teak / Flush Wooden Door", "WPC Waterproof Door", "Aluminium Casement"],
        "Size": ["Standard 7x3 ft Door", "4x4 ft / 5x4 ft Window"],
    },

    # 22. Music & Entertainment
    "Musical instruments": {
        "Instrument": ["Acoustic / Electric Guitar", "61-Key Digital Keyboard / Piano", "Electronic Drum Kit", "Tabla / Harmonium / Flute"],
        "Level": ["Beginner", "Intermediate / Stage"],
    },
    "Speakers": {
        "Type": ["Portable Bluetooth Speaker", "Party Tower Speaker", "Bookshelf / Studio Monitors", "Smart Speaker"],
        "Output": ["10W – 30W", "50W – 120W", "200W+"],
    },
    "Recording equipment": {
        "Item": ["USB / XLR Condenser Microphone", "2-Channel Audio Interface", "Closed-Back Studio Headphones", "Acoustic Foam Panels"],
        "Use": ["Podcast / Streaming", "Music Production"],
    },
    "Accessories": {
        "Item": ["Guitar Strings & Capo", "Mic Boom Stand & Pop Filter", "XLR / TRS Audio Cables", "Keyboard Sustain Pedal"],
    },

    # 23. Religious & Spiritual Products
    "Puja materials": {
        "Item": ["Complete Puja Samagri Kit", "Pure Camphor / Desi Ghee Diya", "Natural Dhoop & Agarbatti", "Havan Samagri"],
        "Pack": ["Monthly Pack", "Festive / Ceremony Kit"],
    },
    "Idols": {
        "Deity / Type": ["Ganesha / Lakshmi Brass Idol", "Shivling (Narmadeshwar / Brass)", "Marble / Resin Murti", "Car Dashboard Idol"],
        "Height": ["3–5 inch", "6–9 inch", "12+ inch"],
    },
    "Rudraksha": {
        "Mukhi": ["1 Mukhi", "5 Mukhi Mala", "7 Mukhi", "Gauri Shankar / Nepali"],
        "Certification": ["Lab-Certified Natural"],
    },
    "Devotional books": {
        "Text": ["Bhagavad Gita", "Ramcharitmanas / Sundarkand", "Hanuman Chalisa & Stotras", "Vedic / Mantra Compendium"],
        "Language": ["Hindi", "Sanskrit + English", "Regional"],
    },
    "Lamps": {
        "Type": ["Brass Akhand Diya", "Kuthuvilakku / Standing Diya", "Pancharti / Camphor Lamp", "Electric Temple Lamp"],
        "Material": ["Pure Heavy Brass", "German Silver / Copper"],
    },

    # 24. Regional & Traditional Products
    "Handloom": {
        "Weave": ["Pochampally Ikat", "Kanjeevaram / Dharmavaram", "Chanderi / Maheshwari", "Sambalpuri / Tussar"],
        "Product": ["Handloom Saree", "Kurta Fabric / Dupatta", "Bedspread"],
    },
    "Textiles": {
        "Craft": ["Kalamkari", "Bandhani / Leheriya", "Block Print (Bagru / Sanganeri)", "Phulkari / Chikankari"],
        "Product": ["Dress Material", "Stole / Shawl", "Table Linen"],
    },
    "Regional foods": {
        "Product": ["GI-Tagged Sweets & Pickles", "Artisan Papads & Fryums", "Single-Origin Spices / Honey", "Traditional Millet Mixes"],
        "Pack Size": ["250 g", "500 g", "1 kg Gift Box"],
    },
    "Handicrafts": {
        "Craft": ["Kondapalli / Channapatna Wooden Toys", "Pattachitra / Kalamkari Art", "Bamboo & Cane Craft", "Brass & Bell Metal"],
        "Origin": ["GI-Tagged Artisan Craft"],
    },
    "Traditional products": {
        "Item": ["Pure Kansa (Bronze) Dinnerware", "Copper Water Bottle & Matka", "Cast Iron Pre-Seasoned Tawa/Kadai", "Khadi Personal Care"],
        "Capacity / Size": ["1 Litre", "3–5 Litres", "10–12 inch"],
    },
}


def specs_for(category_name: str, subcategory: str, fallback_specs: dict[str, list[str]] | None = None) -> dict[str, list[str]]:
    """Return specification options for a given sub-category."""
    if subcategory in SUBCATEGORY_SPECS:
        return SUBCATEGORY_SPECS[subcategory]
    return {k: v for k, v in (fallback_specs or {}).items() if k != "Brand"}
