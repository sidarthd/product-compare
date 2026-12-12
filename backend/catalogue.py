"""Product categories and sub-categories offered by the app.

Each category lists:
  * specs:    spec name -> possible values (used for DEMO products)
  * products: sub-category name -> typical price in INR (also the search keywords)

Prices are rough typical Indian market prices, used to generate demo products.
Add or edit categories here; the rest of the app picks them up automatically.
"""
from __future__ import annotations

W = "Warranty"

CATEGORIES: dict[str, dict] = {
    "Electronics & IT": {
        "specs": {
            "RAM / Memory": ["8 GB", "16 GB", "32 GB", "N/A"],
            "Storage": ["128 GB", "256 GB", "512 GB SSD", "1 TB SSD"],
            "Connectivity": ["Wi-Fi 6 / Bluetooth 5.3", "5G + Wi-Fi 6", "USB-C / HDMI"],
            W: ["1 year", "2 years"],
            "Brand": ["Samsung", "Apple", "HP", "Dell", "Lenovo", "Sony", "LG", "Canon"],
        },
        "products": {
            "Mobiles and smartphones": 22000,
            "Laptops and desktops": 58000,
            "Tablets and accessories": 24000,
            "Televisions and home theatre": 36000,
            "Cameras and photography": 55000,
            "Printers and networking": 12000,
            "Smartwatches and wearables": 4500,
            "Computer components": 14000,
        },
    },
    "Home Appliances": {
        "specs": {
            "Energy Rating": ["3 Star", "4 Star", "5 Star"],
            "Inverter Technology": ["Yes", "No"],
            "Capacity / Power": ["Standard", "Heavy Duty", "Compact"],
            W: ["1 year product / 5 year motor", "2 years product / 10 year compressor"],
            "Brand": ["LG", "Samsung", "Whirlpool", "Daikin", "Voltas", "Kent", "Philips", "Havells"],
        },
        "products": {
            "Refrigerators and freezers": 32000,
            "Washing machines": 26000,
            "Air conditioners": 38000,
            "Air coolers and fans": 8500,
            "Water purifiers": 12000,
            "Kitchen appliances": 4500,
            "Vacuum cleaners": 7500,
            "Geysers and heaters": 9000,
        },
    },
    "Fashion & Lifestyle": {
        "specs": {
            "Material / Fabric": ["100% Cotton", "Silk / Blend", "Genuine Leather", "Synthetic"],
            "Fit / Style": ["Regular", "Slim", "Ethnic", "Casual"],
            "Sizes": ["S–XXL", "Free Size", "UK 6–11"],
            "Occasion": ["Daily wear", "Formal", "Festive / Party"],
        },
        "products": {
            "Men's clothing": 1200,
            "Women's clothing": 1400,
            "Kids' clothing": 800,
            "Sarees and ethnic wear": 3200,
            "Footwear": 1800,
            "Watches": 2800,
            "Handbags and luggage": 2600,
            "Jewellery and accessories": 1500,
        },
    },
    "Grocery & Food": {
        "specs": {
            "Pack Size": ["500 g", "1 kg", "5 kg", "10 kg"],
            "Grade": ["Premium", "Standard", "Organic"],
            "Shelf Life": ["3 months", "6 months", "12 months"],
            "Diet": ["Vegetarian", "Vegan"],
        },
        "products": {
            "Rice, wheat and grains": 650,
            "Pulses and lentils": 190,
            "Edible oils and ghee": 850,
            "Spices and masalas": 220,
            "Snacks and beverages": 350,
            "Dairy products": 280,
            "Fruits and vegetables": 240,
            "Packaged and organic foods": 480,
        },
    },
    "Beauty & Personal Care": {
        "specs": {
            "Skin / Hair Type": ["All types", "Sensitive", "Dry", "Oily"],
            "Size / Volume": ["50 ml", "100 ml", "200 ml", "400 ml"],
            "Dermatologically Tested": ["Yes"],
            "Formulation": ["Paraben-free", "Sulphate-free", "Natural / Herbal"],
        },
        "products": {
            "Skincare": 550,
            "Haircare": 420,
            "Cosmetics and makeup": 650,
            "Perfumes": 1100,
            "Personal hygiene": 320,
            "Grooming products": 1400,
            "Bath and body care": 450,
        },
    },
    "Home & Furniture": {
        "specs": {
            "Material": ["Sheesham wood", "Engineered wood", "Stainless steel", "100% Cotton"],
            "Finish": ["Walnut", "Natural", "Matte", "Glossy"],
            "Assembly": ["Carpenter assembly included", "DIY", "Ready to use"],
            W: ["1 year", "3 years", "6 months"],
        },
        "products": {
            "Sofas and living room furniture": 26000,
            "Beds and mattresses": 24000,
            "Dining furniture": 18000,
            "Kitchen storage": 1400,
            "Home décor": 1200,
            "Lighting": 1100,
            "Curtains and furnishings": 1300,
            "Bathroom accessories": 950,
        },
    },
    "Industrial, Hardware & Electrical": {
        "specs": {
            "Grade": ["Industrial", "Commercial", "Heavy Duty"],
            "Power / Rating": ["Single Phase", "Three Phase", "Manual"],
            "Certification": ["ISI Certified", "CE / ISO 9001"],
            W: ["1 year", "2 years"],
        },
        "products": {
            "Power tools": 4500,
            "Hand tools": 1200,
            "Electrical equipment": 3500,
            "Plumbing materials": 1800,
            "Building materials": 6500,
            "Safety equipment": 1500,
            "Industrial machinery": 145000,
            "Solar equipment": 22000,
        },
    },
    "Agriculture & Farming": {
        "specs": {
            "Application": ["Field crops", "Horticulture", "Dairy / Livestock"],
            "Pack / Capacity": ["1 kg / 1 L", "10 kg / 10 L", "50 kg", "Machine unit"],
            "Grade": ["Hybrid / Certified", "Organic", "Commercial"],
            W: ["Seasonal", "1 year", "2 years"],
        },
        "products": {
            "Seeds and saplings": 650,
            "Fertilizers": 950,
            "Crop protection products": 800,
            "Irrigation equipment": 8500,
            "Agricultural machinery": 65000,
            "Farm tools": 1400,
            "Animal feed": 1600,
            "Greenhouse equipment": 24000,
        },
    },
    "Automotive": {
        "specs": {
            "Vehicle Type": ["Two-wheeler", "Four-wheeler", "Universal"],
            "Certification": ["ISI / DOT", "OEM Grade", "API SN"],
            "Material": ["Alloy / Steel", "ABS / Polycarbonate", "Synthetic"],
            W: ["6 months", "1 year", "3 years"],
        },
        "products": {
            "Cars and two-wheelers": 95000,
            "Spare parts": 2400,
            "Tyres and batteries": 5200,
            "Lubricants": 1100,
            "Helmets": 1800,
            "Car accessories": 2800,
            "Vehicle maintenance products": 950,
        },
    },
    "Books, Education & Stationery": {
        "specs": {
            "Format": ["Paperback", "Hardcover", "Kit / Box", "Digital subscription"],
            "Language": ["English", "Hindi", "Bilingual"],
            "Edition": ["Latest 2026 Edition", "Standard"],
        },
        "products": {
            "School textbooks": 450,
            "Competitive exam books": 680,
            "Medical books": 1800,
            "Engineering books": 950,
            "Office stationery": 500,
            "Educational toys": 1100,
            "Laboratory equipment": 4500,
            "Online learning subscriptions": 3500,
        },
    },
    "Sports & Fitness": {
        "specs": {
            "Use": ["Indoor / Home", "Outdoor", "Professional"],
            "Material": ["Steel / Cast Iron", "Carbon / Graphite", "Natural Rubber", "Synthetic Leather"],
            "Skill Level": ["Beginner", "Intermediate", "Pro"],
            W: ["6 months", "1 year", "3 years"],
        },
        "products": {
            "Gym equipment": 6500,
            "Yoga": 950,
            "Cricket": 2400,
            "Badminton": 1800,
            "Football": 1200,
            "Cycling": 11500,
        },
    },
    "Baby & Kids": {
        "specs": {
            "Suitable Age": ["0–6 months", "6–24 months", "2–6 years"],
            "Safety": ["BPA-free", "BIS certified", "Dermatologically tested"],
            "Pack / Size": ["Standard", "Value pack"],
        },
        "products": {
            "Baby food": 480,
            "Diapers": 950,
            "Toys": 850,
            "Strollers": 5800,
            "Clothing": 750,
            "Feeding products": 600,
        },
    },
    "Healthcare & Medical": {
        "specs": {
            "Usage": ["Home care", "Clinical / Diagnostic"],
            "Certification": ["CE / ISO 13485", "CDSCO Approved"],
            "Power": ["Battery / USB", "AC Mains", "Manual"],
            W: ["1 year", "2 years", "5 years"],
        },
        "products": {
            "Medical devices": 3200,
            "Diagnostic equipment": 4500,
            "Mobility aids": 5500,
            "Health accessories": 1200,
        },
    },
    "Toys & Games": {
        "specs": {
            "Age Group": ["3+ years", "6+ years", "12+ years"],
            "Material": ["Wood", "Non-toxic ABS plastic", "Cardboard"],
            "Players": ["Solo", "2–6 players"],
        },
        "products": {
            "Educational toys": 1100,
            "Board games": 850,
            "Puzzles": 550,
            "Outdoor toys": 1600,
        },
    },
    "Pet Supplies": {
        "specs": {
            "Pet Type": ["Dog", "Cat", "Dog & Cat", "Small Pets"],
            "Life Stage": ["Puppy / Kitten", "Adult", "All stages"],
            "Pack Size": ["500 ml / 1 kg", "3 kg", "10 kg"],
        },
        "products": {
            "Pet food": 1600,
            "Grooming": 550,
            "Accessories": 750,
            "Veterinary supplies": 900,
        },
    },
    "Jewellery & Precious Items": {
        "specs": {
            "Purity / Metal": ["22K Gold (BIS Hallmarked)", "925 Sterling Silver", "18K Gold + Diamond", "Gold-plated Brass"],
            "Certification": ["BIS Hallmark", "IGI / SGL Certified", "Standard"],
            "Occasion": ["Bridal", "Daily wear", "Festive / Gifting"],
        },
        "products": {
            "Gold jewellery": 45000,
            "Silver articles": 4200,
            "Diamonds": 55000,
            "Imitation jewellery": 1100,
        },
    },
    "Gifts & Handicrafts": {
        "specs": {
            "Craft / Material": ["Wood", "Brass", "Terracotta", "Handmade Paper / Fabric"],
            "Origin": ["Artisan-made in India", "Handcrafted"],
            "Packaging": ["Gift box included", "Standard"],
        },
        "products": {
            "Indian handicrafts": 1400,
            "Paintings": 2800,
            "Handmade products": 950,
            "Gift hampers": 1600,
        },
    },
    "Travel & Luggage": {
        "specs": {
            "Material": ["Polycarbonate", "Polypropylene", "Water-resistant Nylon"],
            "Capacity": ["25–35 L", "55 cm Cabin", "75 cm Check-in"],
            "Lock / Features": ["TSA Lock + 4 Spinner Wheels", "Padded Laptop Sleeve", "Weatherproof"],
            W: ["1 year", "3 years", "5 years"],
        },
        "products": {
            "Suitcases": 4200,
            "Backpacks": 1600,
            "Travel accessories": 750,
            "Camping equipment": 3800,
        },
    },
    "Office & Business Supplies": {
        "specs": {
            "Grade": ["Commercial / Office", "Enterprise"],
            "Pack / Unit": ["Single unit", "Bulk pack"],
            W: ["1 year", "3 years", "N/A"],
        },
        "products": {
            "Office furniture": 11000,
            "Printers": 15000,
            "Stationery": 650,
            "Packaging materials": 1400,
        },
    },
    "Renewable Energy": {
        "specs": {
            "Technology": ["Mono PERC Half-cut", "Bifacial", "MPPT Hybrid", "LiFePO4"],
            "Capacity": ["1 kW – 5 kW", "100 Ah – 200 Ah", "200 LPD"],
            "Certification": ["MNRE / BIS Approved"],
            W: ["5 years", "10 years", "25 years performance"],
        },
        "products": {
            "Solar panels": 15000,
            "Inverters": 28000,
            "Batteries": 16000,
            "Solar water heaters": 24000,
            "Solar pumps": 48000,
        },
    },
    "Construction & Real Estate Supplies": {
        "specs": {
            "Grade / Standard": ["IS 269 / OPC 53", "Fe 550D", "Vitrified / Ceramic", "Exterior / Interior"],
            "Unit": ["Per bag (50 kg)", "Per sq. ft.", "Per piece / set"],
            "Application": ["Residential", "Commercial / Structural"],
        },
        "products": {
            "Cement": 420,
            "Steel": 6500,
            "Tiles": 1200,
            "Sanitaryware": 5500,
            "Paints": 2800,
            "Doors and windows": 14000,
        },
    },
    "Music & Entertainment": {
        "specs": {
            "Connectivity": ["Bluetooth 5.3 / AUX", "XLR / TRS", "Acoustic"],
            "Use": ["Beginner / Home", "Studio", "Live / Stage"],
            W: ["1 year", "2 years"],
        },
        "products": {
            "Musical instruments": 8500,
            "Speakers": 4800,
            "Recording equipment": 11000,
            "Accessories": 950,
        },
    },
    "Religious & Spiritual Products": {
        "specs": {
            "Material": ["Pure Brass", "Copper", "Natural Rudraksha", "Organic Incense"],
            "Authenticity": ["Lab-certified", "Traditional craft"],
            "Packaging": ["Puja box", "Standard"],
        },
        "products": {
            "Puja materials": 450,
            "Idols": 1800,
            "Rudraksha": 1200,
            "Devotional books": 350,
            "Lamps": 750,
        },
    },
    "Regional & Traditional Products": {
        "specs": {
            "Origin": ["GI-tagged", "Handcrafted in India", "Artisan collective"],
            "Material": ["Handloom Cotton / Silk", "Natural Ingredients", "Wood / Clay"],
            "Pack / Edition": ["Single piece", "Gift pack"],
        },
        "products": {
            "Handloom": 2400,
            "Textiles": 1800,
            "Regional foods": 550,
            "Handicrafts": 1300,
            "Traditional products": 1100,
        },
    },
}


# Department each category is grouped under in the category dropdown.
DEPARTMENTS: dict[str, list[str]] = {
    "Electronics, IT & Appliances": [
        "Electronics & IT",
        "Home Appliances",
        "Music & Entertainment",
    ],
    "Fashion, Beauty & Lifestyle": [
        "Fashion & Lifestyle",
        "Beauty & Personal Care",
        "Jewellery & Precious Items",
    ],
    "Home, Living & Grocery": [
        "Home & Furniture",
        "Grocery & Food",
        "Baby & Kids",
        "Pet Supplies",
    ],
    "Sports, Travel & Hobbies": [
        "Sports & Fitness",
        "Toys & Games",
        "Travel & Luggage",
        "Books, Education & Stationery",
        "Gifts & Handicrafts",
        "Religious & Spiritual Products",
        "Regional & Traditional Products",
    ],
    "Health, Auto & Business": [
        "Healthcare & Medical",
        "Automotive",
        "Office & Business Supplies",
    ],
    "Industrial, Construction & Energy": [
        "Industrial, Hardware & Electrical",
        "Agriculture & Farming",
        "Renewable Energy",
        "Construction & Real Estate Supplies",
    ],
}

DEPARTMENT_OF: dict[str, str] = {c: d for d, cats in DEPARTMENTS.items() for c in cats}
