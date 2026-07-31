import os
import sys

# Set path so we can import from app
sys.path.append(os.path.abspath(os.path.join(os.path.dirname(__file__), "..")))

from app.database.connection import SessionLocal, init_db
from app.core.security import get_password_hash
from app.database.models import Admin, Student, FoodStall, Category, MenuItem, Order, OrderItem, PickupSlot

def seed():
    print("Clearing old menu items, categories, and food stalls...")
    db = SessionLocal()

    # Clear existing transactional & menu data
    db.query(OrderItem).delete()
    db.query(Order).delete()
    db.query(PickupSlot).delete()
    db.query(MenuItem).delete()
    db.query(Category).delete()
    db.query(FoodStall).delete()
    db.commit()

    print("Seeding database with initial Admin & Students...")
    
    # 1. Seed Admin
    existing_admin = db.query(Admin).filter(Admin.email == "admin@canteen.com").first()
    if not existing_admin:
        admin = Admin(
            name="Principal Admin",
            email="admin@canteen.com",
            password_hash=get_password_hash("admin123"),
            role="SuperAdmin"
        )
        db.add(admin)
        print("Seeded admin account: admin@canteen.com / admin123")
    
    # 2. Seed Students
    students_data = [
        {
            "registration_number": "STU001",
            "name": "John Doe",
            "phone_number": "+15550199999",
            "email": "john@student.com",
            "password": "student123"
        },
        {
            "registration_number": "STU002",
            "name": "Jane Smith",
            "phone_number": "+15550199998",
            "email": "jane@student.com",
            "password": "student123"
        },
        {
            "registration_number": "STU003",
            "name": "Rahul Sharma",
            "phone_number": "+919876543210",
            "email": "rahul@student.com",
            "password": "student123"
        },
        {
            "registration_number": "STU004",
            "name": "Ananya Patel",
            "phone_number": "+919876543211",
            "email": "ananya@student.com",
            "password": "student123"
        },
        {
            "registration_number": "STU005",
            "name": "Alex Chen",
            "phone_number": "+15550199997",
            "email": "alex@student.com",
            "password": "student123"
        }
    ]
    
    for s_info in students_data:
        existing_stu = db.query(Student).filter(Student.registration_number == s_info["registration_number"]).first()
        if not existing_stu:
            stu = Student(
                registration_number=s_info["registration_number"],
                name=s_info["name"],
                phone_number=s_info["phone_number"],
                email=s_info["email"],
                password_hash=get_password_hash(s_info["password"]),
                status="Active"
            )
            db.add(stu)
            print(f"Seeded student: {s_info['name']}")

    # 3. Seed New Food Stalls
    stalls_data = [
        {
            "name": "BH1 Tripti",
            "description": "Authentic South Indian Breakfast, Dosa, Idli, Thalis & Snacks",
            "logo_url": "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=150"
        },
        {
            "name": "Food Factory",
            "description": "Delicious Chinese, Fried Rice, Noodles, Tandoori Breads & Snacks",
            "logo_url": "https://images.unsplash.com/photo-1569718212165-3a8278d5f624?w=150"
        }
    ]

    stall_objects = {}
    for s_data in stalls_data:
        stall = FoodStall(
            name=s_data["name"],
            description=s_data["description"],
            logo_url=s_data["logo_url"],
            is_open=True
        )
        db.add(stall)
        db.flush()
        stall_objects[s_data["name"]] = stall
        print(f"Created Food Stall: {stall.name}")

    # 4. Raw Initial Menu Data
    menu_dataset = [
        # BH1 TRIPTI
        {
            "stall": "BH1 Tripti",
            "category": "DOSA & IDLI",
            "items": [
                ("Plain Dosa", 50, True),
                ("Podi Dosa", 60, True),
                ("Masala Dosa", 60, True),
                ("Ghee Dosa", 70, True),
                ("Thattu Dosa", 60, True),
                ("Uthappam", 70, True),
                ("Onion Dosa", 60, True),
                ("Tripti Special Dosa", 80, True),
                ("Onion Masala Dosa", 65, True),
                ("Paneer Dosa", 100, True),
                ("Butter Dosa", 70, True),
                ("Idli (3 pcs)", 40, True),
                ("Ghee Podi Dosa", 70, True),
                ("Ramassery Idli - 2 pcs", 50, True)
            ]
        },
        {
            "stall": "BH1 Tripti",
            "category": "SOUTH BREAKFAST",
            "items": [
                ("Idiyappam + Kadala/Veg Curry", 70, True),
                ("Puttu (Steam Cake) + Kadala Curry", 70, True),
                ("Porotta + Kadala/Veg Curry", 70, True),
                ("Rava/Vermicelli Uppuma", 60, True)
            ]
        },
        {
            "stall": "BH1 Tripti",
            "category": "BIRIYANI RICE & THALI",
            "items": [
                ("Biriyani", 70, True),
                ("Thali (Rice 'Kerala or North'+Sambar/Dal+Poriyal)", 70, True),
                ("Tomato Rice", 70, True),
                ("Lemon Rice", 70, True),
                ("Curd Rice", 70, True),
                ("Gobhi Rice", 70, True),
                ("Fried Rice", 70, True),
                ("Jeera Rice", 70, True)
            ]
        },
        {
            "stall": "BH1 Tripti",
            "category": "SOUTH SNACKS",
            "items": [
                ("Onion Vada", 10, True),
                ("Dal Vada (Nippattu)", 10, True),
                ("Medu Vada (Uzhunnu Vada)", 10, True),
                ("Bread pokko Vada", 15, True),
                ("Sugheen Vada", 15, True),
                ("Samosa", 15, True),
                ("Pazham Pori", 20, True),
                ("Punugulu (5 pcs)", 10, True),
                ("Snacks Combo + (Chutney)", 50, True)
            ]
        },
        {
            "stall": "BH1 Tripti",
            "category": "SOUTH TEA & PACKED SNACKS",
            "items": [
                ("South Tea", 15, True)
            ]
        },

        # FOOD FACTORY
        {
            "stall": "Food Factory",
            "category": "CHINESE",
            "items": [
                ("Chilly Chicken", 210, False),
                ("Chilly Chicken (Boneless)", 240, False),
                ("Garlic Chicken", 210, False),
                ("Garlic Chicken (Boneless)", 240, False),
                ("Chicken 65", 210, False),
                ("Chicken 65 (Boneless)", 240, False),
                ("Lemon Chicken", 210, False),
                ("Lemon Chicken (Boneless)", 240, False),
                ("Chicken Lollypop", 200, False),
                ("Chicken Pakoda", 210, False),
                ("Chicken Pakoda (Boneless)", 240, False),
                ("Masala Fried Chicken", 220, False),
                ("Masala Fried Chicken (Boneless)", 250, False),
                ("Crispy Chicken Spicy (Chaap Style)", 220, False),
                ("Crispy Chicken Spicy (Boneless)", 250, False),
                ("Chilly Chicken (Bravo)", 250, False),
                ("Chilly Chicken (Bravo, Boneless)", 280, False),
                ("Chilly Potato", 110, True),
                ("Honey Chilly Potato", 130, True),
                ("Dragon Paneer", 150, True),
                ("Cheese Chilly", 150, True)
            ]
        },
        {
            "stall": "Food Factory",
            "category": "FRIED RICE & NOODLES",
            "items": [
                ("Fried Rice - Veg", 110, True),
                ("Fried Rice - Egg", 130, False),
                ("Fried Rice - Chicken", 150, False),
                ("Hakka Noodles - Veg", 110, True),
                ("Hakka Noodles - Egg", 130, False),
                ("Hakka Noodles - Chicken", 150, False),
                ("Chilly Garlic Noodles - Veg", 110, True),
                ("Chilly Garlic Noodles - Egg", 130, False),
                ("Chilly Garlic Noodles - Chicken", 150, False)
            ]
        },
        {
            "stall": "Food Factory",
            "category": "ROTI / BREADS",
            "items": [
                ("Tawa Roti", 5, True),
                ("Tandoori Roti", 10, True),
                ("Butter Tandoori Roti", 15, True),
                ("Plain Naan", 30, True),
                ("Butter Naan", 40, True),
                ("Garlic Naan", 50, True),
                ("Chilly Parantha", 50, True),
                ("Lachha Parantha", 50, True)
            ]
        },
        {
            "stall": "Food Factory",
            "category": "SALAD",
            "items": [
                ("Onion Salad", 15, True),
                ("Green Salad", 25, True)
            ]
        },
        {
            "stall": "Food Factory",
            "category": "EGGS",
            "items": [
                ("Boiled Eggs", 10, False),
                ("Plain Omlette", 50, False),
                ("Masala Omlette", 60, False),
                ("Plain Bhurji", 50, False),
                ("Masala Bhurji", 60, False),
                ("Egg Curry", 130, False)
            ]
        },
        {
            "stall": "Food Factory",
            "category": "SNACKS",
            "items": [
                ("Chicken Seekh", 220, False),
                ("Tandoori Chicken", 220, False),
                ("Afgani Chicken", 240, False),
                ("Chicken Achari Tikka", 240, False),
                ("Chicken Malai Tikka", 250, False),
                ("Pahari Chicken", 250, False),
                ("Bhatti Ka Murg", 250, False),
                ("Chicken Tikka", 250, False),
                ("Jahangir Chicken", 250, False),
                ("Reshami Chicken", 250, False)
            ]
        }
    ]

    def get_food_image_url(name, category):
        name_lower = name.lower()
        cat_lower = category.lower()
        
        if "dosa" in name_lower:
            return "https://images.unsplash.com/photo-1668236543090-82eba5ee5976?w=600&auto=format&fit=crop"
        elif "idli" in name_lower:
            return "https://images.unsplash.com/photo-1589301760014-d929f3979dbc?w=600&auto=format&fit=crop"
        elif "uthappam" in name_lower:
            return "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&auto=format&fit=crop"
        elif "biriyani" in name_lower or "biryani" in name_lower:
            return "https://images.unsplash.com/photo-1563379091339-03b21ab4a4f8?w=600&auto=format&fit=crop"
        elif "thali" in name_lower:
            return "https://images.unsplash.com/photo-1613478223719-2ab802602423?w=600&auto=format&fit=crop"
        elif "fried rice" in name_lower or "rice" in name_lower:
            return "https://images.unsplash.com/photo-1603133872878-684f208fb84b?w=600&auto=format&fit=crop"
        elif "noodle" in name_lower or "noodles" in name_lower:
            return "https://images.unsplash.com/photo-1585032226651-759b368d7246?w=600&auto=format&fit=crop"
        elif "samosa" in name_lower:
            return "https://images.unsplash.com/photo-1601050690597-df0568f70950?w=600&auto=format&fit=crop"
        elif "vada" in name_lower:
            return "https://images.unsplash.com/photo-1626777552726-4a6b54c97e46?w=600&auto=format&fit=crop"
        elif "tea" in name_lower or "chai" in name_lower:
            return "https://images.unsplash.com/photo-1576092768241-dec231879fc3?w=600&auto=format&fit=crop"
        elif "naan" in name_lower or "roti" in name_lower or "parantha" in name_lower:
            return "https://images.unsplash.com/photo-1626074353765-517a681e40be?w=600&auto=format&fit=crop"
        elif "paneer" in name_lower or "cheese" in name_lower:
            return "https://images.unsplash.com/photo-1567188040759-fb8a883dc6d8?w=600&auto=format&fit=crop"
        elif "lollypop" in name_lower or "pakoda" in name_lower or "fried chicken" in name_lower:
            return "https://images.unsplash.com/photo-1527477396000-e27163b481c2?w=600&auto=format&fit=crop"
        elif "potato" in name_lower:
            return "https://images.unsplash.com/photo-1518013431117-eb1465fa5752?w=600&auto=format&fit=crop"
        elif "tandoori" in name_lower or "tikka" in name_lower or "seekh" in name_lower or "bhatti" in name_lower:
            return "https://images.unsplash.com/photo-1599487488170-d11ec9c172f0?w=600&auto=format&fit=crop"
        elif "chicken" in name_lower:
            return "https://images.unsplash.com/photo-1563245372-f21724e3856d?w=600&auto=format&fit=crop"
        elif "egg" in name_lower or "omlette" in name_lower or "bhurji" in name_lower:
            return "https://images.unsplash.com/photo-1525351484163-7529414344d8?w=600&auto=format&fit=crop"
        elif "salad" in name_lower:
            return "https://images.unsplash.com/photo-1512621776951-a57141f2eefd?w=600&auto=format&fit=crop"
        elif "puttu" in name_lower or "idiyappam" in name_lower or "porotta" in name_lower or "uppuma" in name_lower:
            return "https://images.unsplash.com/photo-1626777552726-4a6b54c97e46?w=600&auto=format&fit=crop"
        else:
            return "https://images.unsplash.com/photo-1546069901-ba9599a7e63c?w=600&auto=format&fit=crop"

    total_items = 0
    for section in menu_dataset:
        stall_name = section["stall"]
        cat_name = section["category"]
        stall_obj = stall_objects[stall_name]

        # Create Category object
        cat_obj = Category(
            stall_id=stall_obj.id,
            name=cat_name
        )
        db.add(cat_obj)
        db.flush()

        for item_name, price, is_veg in section["items"]:
            img_url = get_food_image_url(item_name, cat_name)
            menu_item = MenuItem(
                stall_id=stall_obj.id,
                category_id=cat_obj.id,
                name=item_name,
                description=f"Freshly prepared {item_name} at {stall_name}.",
                price=price,
                image_url=img_url,
                is_available=True,
                is_veg=is_veg,
                category=cat_name,
                preparation_time=10
            )
            db.add(menu_item)
            total_items += 1

    db.commit()
    print(f"Successfully seeded database with {len(stalls_data)} stalls and {total_items} menu items with HD Food Images!")
    db.close()

if __name__ == "__main__":
    from app.database.connection import engine, Base
    print("Dropping existing database schema...")
    Base.metadata.drop_all(bind=engine)
    init_db()
    seed()
