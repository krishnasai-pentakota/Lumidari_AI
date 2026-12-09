"""Site content. Every page is generated from the data in this file by build.py."""
import json
from pathlib import Path

WA_NUMBER = "916305051175"
PHONE_DISPLAY = "+91 63050 51175"
EMAIL = "pentakotakrishnasai17@gmail.com"
SITE_URL = "https://krishnasai-pentakota.github.io/Lumidari_AI/"

# ---------------------------------------------------------------------------
# Real client reviews. Add the exact words the owner approved, and they show
# on the home page and on that build's page. Leave empty to hide the block.
REVIEWS = {
    "timbertrack": [],  # e.g. {"text": "...", "name": "Owner", "role": "Aditya Traders"}
    "clinic": [],
}

# ---------------------------------------------------------------------------
# Businesses shown in the top menu, in order.
BUSINESSES = [
    {
        "slug": "hotels", "menu": "Hotels & stays", "icon": "i-bed",
        "label": "hotel / room stay",
        "title": "Hotels, resorts and room stays",
        "kick": "For hotels, resorts and homestays in tourist spots",
        "h1": "More bookings, fewer phone calls",
        "lead": "Guests heading to Ooty, Araku, Lonavala or Goa often plan the trip on WhatsApp late at night. If nobody replies, they book the next place on the list. "
                "We set up replies that go out straight away, one calendar for phone, walk-in and booking-site rooms, and a review request after checkout.",
        "card": "Late-night enquiries, double bookings and advances kept in a notebook.",
        "sample": "Hilltop Retreat, Ooty",
        "problems": [
            ("Enquiries come at night and go unanswered", "A WhatsApp assistant that replies in seconds with rooms, prices, photos and the route, any hour of the day.", "i-moon"),
            ("The same questions, fifty times a day", "Ready answers for price, food, check-in time, route and what to bring. Your staff only handle real bookings.", "i-chat"),
            ("Double bookings between phone, walk-ins and booking sites", "One room calendar for every source. A room taken on the phone is gone everywhere.", "i-cal"),
            ("Advances tracked in a notebook", "Payment links, advance and balance per booking, and a clear list of who still owes.", "i-rupee"),
            ("Guests get lost on the ghat road", "A route page with map pins, landmarks and the last network point, sent automatically before arrival.", "i-pin"),
            ("Happy guests leave without a review", "A thank-you message after checkout with a one-tap Google review link.", "i-star"),
        ],
        "arch": [
            ("Where guests find you", [
                ("Google Maps", "i-local", "Your Google listing with photos, rooms and a WhatsApp button, so people searching nearby find you first."),
                ("Instagram and reels", "i-social", "Every post links to your WhatsApp with a ready message, so likes turn into enquiries."),
                ("Booking sites", "i-web", "Rooms sold on booking sites are blocked in your own calendar too."),
                ("QR at the gate", "i-qr", "Walk-in guests scan to see rooms and prices without waiting for the manager."),
            ]),
            ("What answers them", [
                ("WhatsApp assistant", "i-wa", "Answers price, photos, route and food questions, shows free rooms for the dates and takes the booking."),
                ("Your website", "i-web", "Rooms, photos, route and a booking form that uses the same calendar."),
            ]),
            ("One system behind it", [
                ("Room calendar", "i-cal", "Every room, every night, from every source, in one place."),
                ("Payments", "i-rupee", "Advance, balance and refunds per booking."),
                ("Guest records", "i-users", "Who came, when, from where, and what they liked, for repeat offers."),
            ]),
            ("What you see", [
                ("Owner's phone", "i-chart", "Today's check-ins, rooms free tonight and money received, at a glance."),
                ("Staff alerts", "i-bell", "Housekeeping and kitchen get the guest count and arrival time."),
                ("Reviews", "i-star", "Review requests go out after checkout; you see the new ones."),
            ]),
        ],
        "before": [
            ("Missed messages", "Guests wait till morning for a price and book somewhere else."),
            ("Notebook calendar", "Rooms double booked on long weekends."),
            ("Advances on paper", "Nobody is sure who paid what."),
            ("No follow-up", "Guests never come back, never review."),
        ],
        "after": [
            ("Instant replies", "Prices, photos and free rooms in seconds, day or night."),
            ("One calendar", "Phone, walk-in and booking sites in one view."),
            ("Clear payments", "Advance and balance tracked for every booking."),
            ("Reviews and repeat guests", "Thank-you, review link and festival offers sent for you."),
        ],
        "chat": {
            "name": "Hilltop Retreat", "sub": "Sample resort · Ooty", "av": "H",
            "turns": [
                {"bot": "Namaste! Welcome to Hilltop Retreat, Ooty.\nHow can I help you?", "opts": ["Rooms and prices", "Photos and route", "Talk to the owner"], "pick": 0},
                {"bot": "Which dates are you planning?", "opts": ["This Saturday", "Next weekend", "Other dates"], "pick": 0},
                {"bot": "Saturday 12 Dec, 1 night. Free rooms:\n\n*Cottage* (2 guests) · Rs 3,500\n*Family room* (4 guests) · Rs 5,200\n*Tent* (2 guests) · Rs 2,200\n\nBreakfast included.", "opts": ["Cottage", "Family room", "Tent"], "pick": 1},
                {"bot": "Family room on Sat 12 Dec. How many guests?", "opts": ["2 adults + 2 kids", "4 adults"], "pick": 0},
                {"bot": "To hold the room, pay an advance of Rs 1,500 on the payment link. The balance is paid at check-in.", "opts": ["I have paid"], "pick": 0},
                {"bot": "Booked! Code *HR-7Q2M*\nFamily room · Sat 12 Dec · 2 adults + 2 kids\nCheck-in from 12 PM.\n\nRoute: Coimbatore to Ooty, about 3 hours up the ghat road. We will send the map pin on Friday.", "opts": []},
            ],
            "owner": "New booking HR-7Q2M · Family room · Sat 12 Dec · advance Rs 1,500 received",
        },
    },
    {
        "slug": "restaurants", "menu": "Restaurants", "icon": "i-food",
        "label": "restaurant",
        "title": "Restaurants in busy small towns",
        "kick": "For restaurants and tiffin centres in busy towns like Yelamanchili and Anakapalle",
        "h1": "Take lunch-hour orders without missing calls",
        "lead": "At 1 PM the phone keeps ringing, the counter is full and the delivery apps take a big cut. "
                "We set up ordering on your own WhatsApp number, a token screen for the counter and a sales summary on your phone every night.",
        "card": "Phone orders in the rush, app commissions and a crowded billing counter.",
        "sample": "Sri Sai Tiffins & Meals, Yelamanchili",
        "problems": [
            ("The phone rings nonstop at lunch time", "Customers order on WhatsApp from a menu with prices. Orders arrive in a clean list, not on a missed call.", "i-phone"),
            ("Delivery apps take a big share of every order", "Your own WhatsApp ordering for regulars and nearby customers, with no commission on those orders.", "i-rupee"),
            ("Crowd and confusion at the counter", "Token numbers on a counter screen: who is being served, whose order is ready.", "i-tv"),
            ("The menu changes daily, customers don't know", "Today's specials go out to customers who asked for them, with one tap.", "i-book"),
            ("No idea what sold best this week", "A daily sales summary on your phone: items, totals and busy hours.", "i-chart"),
            ("New people in town can't find you", "A strong Google listing with photos, timings, menu and reviews.", "i-local"),
        ],
        "arch": [
            ("Where customers find you", [
                ("Google Maps", "i-local", "Timings, menu, photos and reviews where hungry people search."),
                ("Regulars on WhatsApp", "i-wa", "Your regulars save your number and order directly."),
                ("Table QR", "i-qr", "Scan to see today's menu and order from the table."),
            ]),
            ("What answers them", [
                ("WhatsApp ordering", "i-chat", "Menu, prices, pickup time and order confirmation, all automatic."),
                ("Table booking", "i-cal", "Family tables for weekends and festivals booked in advance."),
            ]),
            ("One system behind it", [
                ("Order list", "i-files", "Every order with items, time and status in one list for the kitchen."),
                ("Menu and stock", "i-box", "Mark items sold out once; the menu updates everywhere."),
            ]),
            ("What you see", [
                ("Counter token screen", "i-tv", "Who is being served now and whose parcel is ready."),
                ("Daily summary", "i-chart", "Sales, top items and busy hours on the owner's phone every night."),
                ("Offers to regulars", "i-mega", "Festival and weekend specials to customers who said yes."),
            ]),
        ],
        "before": [
            ("Missed calls", "Orders lost when the phone rings during the rush."),
            ("Big commission", "A large share of app orders goes to the app."),
            ("Crowded counter", "Customers keep asking: is my parcel ready?"),
            ("Guesswork", "No clear view of which items and hours make money."),
        ],
        "after": [
            ("Orders on WhatsApp", "A clear list for the kitchen, no missed calls."),
            ("Your own ordering", "Regulars order direct, no commission on those orders."),
            ("Token screen", "Customers watch the screen, not the cashier."),
            ("Daily numbers", "Sales and best sellers on your phone every night."),
        ],
        "chat": {
            "name": "Sri Sai Tiffins & Meals", "sub": "Sample restaurant · Yelamanchili", "av": "S",
            "turns": [
                {"bot": "Welcome to Sri Sai Tiffins & Meals!\nToday's lunch is ready.", "opts": ["Order for pickup", "See today's menu", "Book a table"], "pick": 0},
                {"bot": "What would you like?\n\nVeg meals · Rs 120\nChicken biryani · Rs 220\nIdli (4) · Rs 50\nMasala dosa · Rs 70", "opts": ["2 chicken biryani", "2 veg meals", "Idli and dosa"], "pick": 0},
                {"bot": "2 x Chicken biryani = Rs 440.\nWhen will you pick it up?", "opts": ["In 20 minutes", "In 45 minutes"], "pick": 0},
                {"bot": "Order *SST-104* confirmed.\nReady at 1:20 PM. Your token number will show on the counter screen. Pay at the counter or by UPI.", "opts": []},
            ],
            "owner": "Kitchen list: SST-104 · 2 x Chicken biryani · pickup 1:20 PM",
        },
    },
    {
        "slug": "optical", "menu": "Optical stores", "icon": "i-glasses",
        "label": "optical store",
        "title": "Optical stores",
        "kick": "For optical stores and eye-care shops",
        "h1": "Keep every prescription and tell customers when glasses are ready",
        "lead": "Prescriptions on paper slips, customers calling to ask if their glasses are ready, and nobody reminded about their yearly eye test. "
                "We save each customer's eye power history by phone number and send the order and check-up messages for you.",
        "card": "Paper prescriptions, 'is it ready?' calls and missed yearly check-ups.",
        "sample": "Clear Vision Opticals, Anakapalle",
        "problems": [
            ("Prescriptions on paper slips get lost", "Each customer's eye power history saved by phone number, ready in seconds at the counter.", "i-files"),
            ("Customers call to ask: are my glasses ready?", "A WhatsApp message goes out by itself when the lenses arrive and the order is ready.", "i-bell"),
            ("Nobody comes back for the yearly eye test", "Reminders go out a year after each test, with a link to book a slot.", "i-cal"),
            ("Lab orders and balances tracked in a register", "Every order with lab, due date, advance and balance in one list.", "i-rupee"),
            ("Customers can't see new frames without visiting", "New frame photos sent on WhatsApp to customers who asked for them.", "i-image"),
            ("Hard to stand out from the shop next door", "A Google listing and a simple website with your brands, eye-test timings and reviews.", "i-local"),
        ],
        "arch": [
            ("Where customers find you", [
                ("Google Maps", "i-local", "Timings, brands, eye-test hours and reviews."),
                ("Walk-ins", "i-users", "Every walk-in gets saved by phone number at the first visit."),
                ("Doctor referrals", "i-files", "Prescriptions from eye doctors entered once and kept."),
            ]),
            ("What answers them", [
                ("WhatsApp assistant", "i-wa", "Order status, eye-test booking and shop timings, any time."),
                ("Eye-test booking", "i-cal", "Slots for the optometrist, no crowding at the counter."),
            ]),
            ("One system behind it", [
                ("Prescription history", "i-files", "Right and left eye, SPH, CYL, AXIS and ADD for every visit."),
                ("Order tracker", "i-box", "Lab, due date, advance and balance for every pair."),
            ]),
            ("What you see", [
                ("Ready alerts", "i-bell", "Customers are told the moment their order is ready."),
                ("Yearly reminders", "i-clock", "Customers due for a check-up, reminded automatically."),
                ("Owner summary", "i-chart", "Sales, pending orders and balances due."),
            ]),
        ],
        "before": [
            ("Paper slips", "Old prescriptions lost; the customer is tested again."),
            ("Phone calls", "Staff spend hours answering 'is it ready?'."),
            ("Register for orders", "Lab delays and balances missed."),
            ("No reminders", "Customers forget their yearly eye test."),
        ],
        "after": [
            ("Saved history", "Every eye power by phone number, in seconds."),
            ("Ready messages", "Customers told automatically when the order is ready."),
            ("Order tracker", "Every pair, lab and balance in one list."),
            ("Repeat visits", "Yearly reminders bring customers back."),
        ],
        "chat": {
            "name": "Clear Vision Opticals", "sub": "Sample optical store · Anakapalle", "av": "C",
            "turns": [
                {"bot": "Hi! Welcome to Clear Vision Opticals.\nHow can we help?", "opts": ["Is my order ready?", "Book an eye test", "See new frames"], "pick": 0},
                {"bot": "Please send your order number or the phone number used at the shop.", "opts": ["Order CV-2381"], "pick": 0},
                {"bot": "Order *CV-2381*\nProgressive lenses with a black metal frame.\n\nStatus: *Ready for pickup*\nBalance: Rs 1,200\nShop open till 9 PM today.", "opts": ["I will come today", "Remind me tomorrow"], "pick": 0},
                {"bot": "See you today! Your next eye check-up is due in December 2027. We will remind you a week before.", "opts": []},
            ],
            "owner": "CV-2381 · customer coming today · balance Rs 1,200",
        },
    },
    {
        "slug": "dental", "menu": "Dental clinics", "icon": "i-tooth",
        "label": "dental clinic",
        "title": "Dental clinics",
        "kick": "For dental clinics",
        "h1": "Fewer calls during treatment, fewer missed sittings",
        "lead": "Patients call during treatments, forget their next sitting and skip the six-month cleaning. "
                "We built the booking system and WhatsApp assistant for a real clinic, and can set up the same for a dental practice.",
        "card": "Calls during treatment, missed sittings and forgotten check-ups.",
        "sample": "Smile Dental Care",
        "problems": [
            ("The phone rings while the doctor is treating", "Patients book, move or cancel on WhatsApp and the website. The front desk stays free.", "i-phone"),
            ("Patients forget their next sitting", "Root canal, braces and implant patients get a reminder before every sitting.", "i-bell"),
            ("Six-month check-ups are forgotten", "Recall reminders for cleaning and check-ups bring patients back.", "i-clock"),
            ("Treatment plans and payments on paper", "Each patient's plan, sittings done and balance in one record.", "i-files"),
            ("Too many patients in one hour, empty chair the next", "Slots with a limit per hour, so the day is spread evenly.", "i-cal"),
            ("New patients can't judge the clinic online", "A clean website and Google listing with doctors, timings and genuine reviews. No medical claims.", "i-local"),
        ],
        "arch": [
            ("Where patients find you", [
                ("Google Maps", "i-local", "Doctors, timings and reviews where patients search."),
                ("Website", "i-web", "Treatments explained simply, with a booking button."),
                ("Clinic banner QR", "i-qr", "Scan to book or leave a review, like the banner we made for a real clinic."),
            ]),
            ("What answers them", [
                ("WhatsApp assistant", "i-wa", "Book, move or cancel a visit. Never answers medical questions; it points to the clinic phone."),
                ("Online booking", "i-cal", "Day, time and a booking code, with a limit per hour."),
            ]),
            ("One system behind it", [
                ("Appointment book", "i-cal", "One set of booking rules for website, WhatsApp and the front desk."),
                ("Patient records", "i-lock", "Visits, treatment plan and balance. Only signed-in clinic staff can see them."),
            ]),
            ("What you see", [
                ("Doctor's dashboard", "i-crm", "Today's list by time slot: arrived, done, no-show."),
                ("Waiting-room TV", "i-tv", "Who is now and who is next, with no private details."),
                ("Reminders", "i-bell", "Next sitting and six-month recall reminders go out on their own."),
            ]),
        ],
        "before": [
            ("Phone interruptions", "Calls in the middle of treatment."),
            ("Missed sittings", "Treatments drag on for months."),
            ("No recalls", "Patients return only when in pain."),
            ("Paper plans", "Balances and sittings hard to track."),
        ],
        "after": [
            ("Online booking", "Patients book themselves; the front desk stays calm."),
            ("Sitting reminders", "Patients come on time for every sitting."),
            ("Recall reminders", "Cleaning and check-up visits come back on schedule."),
            ("One record", "Plan, sittings and balance per patient."),
        ],
        "chat": {
            "name": "Smile Dental Care", "sub": "Sample dental clinic", "av": "S",
            "turns": [
                {"bot": "Hello! Welcome to Smile Dental Care.\nI can book your visit or show your next sitting.", "opts": ["Book a visit", "My next sitting", "Clinic timings"], "pick": 0},
                {"bot": "What is the visit for?", "opts": ["Tooth pain", "Cleaning", "Braces consultation"], "pick": 0},
                {"bot": "Choose a day:", "opts": ["Tomorrow, Wed", "Thu 17 Dec", "Fri 18 Dec"], "pick": 0},
                {"bot": "Wednesday. Choose a time:", "opts": ["10:30 AM", "5:00 PM", "6:30 PM"], "pick": 1},
                {"bot": "Booked: Wednesday, 5:00 PM.\nBooking code *SD-4K1M*\nWe will remind you 2 hours before.\n\nFor severe swelling or bleeding, please call the clinic directly.", "opts": []},
            ],
            "owner": "New booking SD-4K1M · Wed 5:00 PM · tooth pain",
        },
    },
    {
        "slug": "stores", "menu": "Department stores", "icon": "i-cart",
        "label": "department store / supermarket",
        "title": "Department stores and supermarkets",
        "kick": "For department stores, supermarkets and kirana shops",
        "h1": "Track stock and khata credit on your phone",
        "lead": "Items run out before anyone notices, credit (khata) balances live in a notebook and home-delivery orders come in as phone calls. "
                "We set up one system for stock, credit and WhatsApp orders. The credit ledger works like the party ledger we built for a timber trader.",
        "card": "Stock run-outs, khata credit in a notebook and phone orders.",
        "sample": "Lakshmi Super Market",
        "problems": [
            ("Items run out before anyone notices", "Low-stock alerts on the owner's phone, with a ready list to reorder.", "i-box"),
            ("Credit (khata) balances in a notebook", "A ledger for every credit customer with polite WhatsApp reminders. Like the party ledger we built for TimberTrack.", "i-book"),
            ("Home-delivery orders come as phone calls", "Customers send their list on WhatsApp; you get a clean order to pack.", "i-wa"),
            ("Offers reach nobody", "Weekly offers sent to customers who asked for them, with photos and prices.", "i-mega"),
            ("No clear picture of daily sales", "A daily summary: sales, credit given, cash collected and top items.", "i-chart"),
            ("Staff mistakes at billing", "Simple screens for staff, prices locked, with each day's cash counted.", "i-lock"),
        ],
        "arch": [
            ("Where customers find you", [
                ("Google Maps", "i-local", "Timings, delivery area and photos of the store."),
                ("Regulars on WhatsApp", "i-wa", "Your regulars order and ask for offers directly."),
                ("Bill QR", "i-qr", "Scan on the bill to join offers and see your credit balance."),
            ]),
            ("What answers them", [
                ("WhatsApp orders", "i-chat", "List in, bill total and delivery time out."),
                ("Credit balance", "i-rupee", "Customers can check what they owe at any time."),
            ]),
            ("One system behind it", [
                ("Stock list", "i-box", "Items, quantity and reorder level."),
                ("Customer ledger", "i-book", "Credit, payments and balance for every customer."),
            ]),
            ("What you see", [
                ("Low-stock alerts", "i-bell", "What to reorder today."),
                ("Daily summary", "i-chart", "Sales, credit given and cash collected."),
                ("Offers", "i-mega", "Weekly offers to customers who said yes."),
            ]),
        ],
        "before": [
            ("Empty shelves", "Fast items run out on the busiest day."),
            ("Khata notebook", "Credit forgotten, uncomfortable to ask for."),
            ("Phone orders", "Lists written on paper during the rush."),
            ("No offers", "Customers don't know what's new."),
        ],
        "after": [
            ("Stock alerts", "Reorder before it runs out."),
            ("Clear ledger", "Balances and reminders sent for you."),
            ("WhatsApp orders", "A clean list to pack and deliver."),
            ("Weekly offers", "Regulars hear about offers and come back."),
        ],
        "chat": {
            "name": "Lakshmi Super Market", "sub": "Sample store", "av": "L",
            "turns": [
                {"bot": "Namaste! Lakshmi Super Market here.\nWhat would you like to do?", "opts": ["Send my order list", "This week's offers", "My credit balance"], "pick": 0},
                {"bot": "Type your list or send a photo of it.", "opts": ["2 kg rice, 1 L oil, 1 kg sugar, toothpaste"], "pick": 0},
                {"bot": "Your bill: *Rs 642*\nFree home delivery above Rs 500, within 1 hour.\nPay on delivery or by UPI.", "opts": ["Confirm delivery", "Add to my credit"], "pick": 0},
                {"bot": "Order *LS-219* is being packed.\nDelivery by 6:30 PM. Thank you!", "opts": []},
            ],
            "owner": "Pack LS-219 · 4 items · Rs 642 · deliver by 6:30 PM",
        },
    },
]

PROMOTION = {
    "slug": "promotion", "menu": "Digital promotion", "icon": "i-mega",
    "label": "business (digital promotion)",
    "title": "Digital promotion and ads",
    "card": "Ads, posts and promotion that bring real customers. Coming soon.",
}

BUILDS = {
    "timbertrack": {
        "name": "TimberTrack", "client": "Aditya Traders", "page": "timbertrack.html",
        "kind": "Business app for a timber trader",
        "line": "A timber trader ran the business on paper, Excel and phone calls. Now trucks, mills and money owed are in one app.",
        "poster": "media/timbertrack-poster.webp",
        "facts": [("2 apps", "Loads App and Mills App"), ("1 record", "per truck, planning to paid"), ("1,500+ km", "per load, yard to buyer")],
    },
    "clinic": {
        "name": "Sri Ratna's Homoeo Clinic", "client": "Two branches, Anakapalle and Yelamanchili", "page": "clinic.html",
        "kind": "Website, booking, WhatsApp assistant and dashboard",
        "line": "Patients could only book by phone. Now they book on the website or WhatsApp, and the doctor sees the day's list before the clinic opens.",
        "poster": "media/build-story-poster.webp",
        "facts": [("17 days", "to a live WhatsApp assistant"), ("2 branches", "in one booking system"), ("6 seats", "per hour, never overbooked")],
    },
}


def clinic_chat():
    """The real clinic WhatsApp assistant script, recorded with a sample patient."""
    raw = json.loads((Path(__file__).parent / "clinic_bot.json").read_text())
    turns = []
    for i, step in enumerate(raw):
        msg = step["bot"][-1]
        body = msg["body"]
        if msg["type"] == "list":
            body += "\n\n" + "\n".join(f"{r['title']} · {r.get('description', '')}" for r in msg["rows"])
            opts = [r["title"] for r in msg["rows"]]
        else:
            opts = [b["title"] for b in msg.get("buttons", [])]
        nxt = raw[i + 1]["patient"] if i + 1 < len(raw) else None
        if nxt and nxt not in opts:
            opts = opts + [nxt]  # typed answer, e.g. "Skin allergy"
        t = {"bot": body, "opts": opts if nxt else [], "pick": opts.index(nxt) if nxt else 0}
        if msg.get("footer"):
            t["foot"] = msg["footer"]
        turns.append(t)
    turns[0]["bot"] = turns[0]["bot"].replace("Namaste Ravi!", "Namaste!")
    return {"name": "Sri Ratna's Homoeo Clinic", "sub": "Real assistant · sample patient", "av": "S", "turns": turns,
            "owner": "New booking SR-7K3Q · Anakapalle · Wed 11 AM · on the doctor's dashboard"}


def wa_problems():
    """Problems per business for the WhatsApp enquiry builder."""
    data = {b["slug"]: {"label": b["label"], "menu": b["menu"], "problems": [p[0] for p in b["problems"]]} for b in BUSINESSES}
    data["promotion"] = {"label": "business", "menu": "Digital promotion", "problems": [
        "I want more customers from Instagram and Facebook", "I want to run Google or Meta ads", "My Google listing gets few calls"]}
    data["other"] = {"label": "business", "menu": "Other business", "problems": [
        "Too much paperwork and manual updates", "Missed enquiries and calls", "No clear view of sales and payments",
        "Customers don't come back", "I need a website or WhatsApp assistant"]}
    return data


# ---------------------------------------------------------------------------
# Sample owner dashboards and dashboard assistant chats, one per business.
def _ask(name, turns):
    return {"name": name, "sub": "Dashboard assistant · sample", "av": "L", "turns": turns}


DASH = {
    "hotels": {
        "heading": "The front desk on one screen",
        "title": "Hilltop Retreat · Today", "who": "Owner and front desk",
        "kpis": [("Rooms booked tonight", "14 / 18", "+3 since morning"), ("Check-ins today", "6", "2 arriving after 6 PM"),
                 ("Advance received", "Rs 38,500", "this week"), ("New reviews", "4.7 ★", "5 new this week")],
        "chart": ("Bookings by source, this week", ["WhatsApp", "Website", "Walk-in", "Booking sites", "Phone"], [21, 9, 4, 7, 3]),
        "table": ("Arriving today", ["Guest", "Room", "Time", "Balance"],
                  [("Priya S.", "Family room", "12:30 PM", "Rs 3,700"), ("Arjun K.", "Cottage 2", "3:00 PM", "Paid"),
                   ("Meena R.", "Tent 1", "6:30 PM", "Rs 700")]),
        "alerts": ["Cottage 4 needs housekeeping before 2 PM", "2 guests asked for a bonfire tonight"],
        "ask": _ask("Ask your dashboard", [
            {"bot": "Good morning! Ask me anything about your bookings.", "opts": ["How many rooms are free this weekend?", "Who still owes a balance?"], "pick": 0},
            {"bot": "This weekend (Sat 12 Dec):\n*4 rooms free*: 2 cottages, 1 family room, 1 tent.\nLast weekend you were full by Thursday.", "opts": ["Send an offer to past guests"], "pick": 0},
            {"bot": "Done. A weekend offer went to *126 past guests* who said yes to offers. I will show you the replies here.", "opts": []},
        ]),
    },
    "restaurants": {
        "heading": "Kitchen and counter on one screen",
        "title": "Sri Sai Tiffins & Meals · Today", "who": "Owner and counter",
        "kpis": [("Sales today", "Rs 42,300", "+12% vs last Tuesday"), ("Orders", "318", "96 on WhatsApp"),
                 ("Busiest hour", "1-2 PM", "74 orders"), ("Avg. wait", "11 min", "down from 18")],
        "chart": ("Orders by hour, 8 AM to 9 PM", ["8a", "10a", "12p", "1p", "2p", "7p", "8p", "9p"], [22, 18, 41, 74, 52, 38, 45, 28]),
        "table": ("Top items today", ["Item", "Sold", "Sales", "Stock"],
                  [("Chicken biryani", "84", "Rs 18,480", "Low"), ("Veg meals", "96", "Rs 11,520", "OK"), ("Masala dosa", "61", "Rs 4,270", "OK")]),
        "alerts": ["Chicken stock low for dinner", "Token 214 waiting 15 min"],
        "ask": _ask("Ask your dashboard", [
            {"bot": "Hi! Ask me about today's sales or stock.", "opts": ["What sold best this week?", "How much came from WhatsApp?"], "pick": 0},
            {"bot": "This week's top 3:\n1. Chicken biryani · 512 plates\n2. Veg meals · 488\n3. Masala dosa · 301\nBiryani sells out by 2 PM on Sundays.", "opts": ["Remind me to order more chicken"], "pick": 0},
            {"bot": "Reminder set for *Saturday 7 PM*: order extra chicken for Sunday lunch.", "opts": []},
        ]),
    },
    "optical": {
        "heading": "Each order, from eye test to pickup",
        "title": "Clear Vision Opticals · This week", "who": "Owner and counter",
        "kpis": [("Orders ready", "12", "customers told on WhatsApp"), ("Waiting on lab", "7", "2 past due date"),
                 ("Eye tests booked", "23", "8 from reminders"), ("Balance to collect", "Rs 18,600", "on 12 orders")],
        "chart": ("Eye tests per day", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [3, 4, 2, 5, 3, 6, 0]),
        "table": ("Orders to follow up", ["Order", "Customer", "Lab", "Status"],
                  [("CV-2381", "Ravi K.", "City Lab", "Ready"), ("CV-2390", "Sita P.", "Prime Lens", "2 days late"), ("CV-2394", "Kiran M.", "City Lab", "In lab")]),
        "alerts": ["CV-2390 is late: call Prime Lens", "31 customers due for yearly check-up"],
        "ask": _ask("Ask your dashboard", [
            {"bot": "Hello! Ask me about orders, eye tests or customers.", "opts": ["Which orders are late?", "Who is due for a check-up?"], "pick": 0},
            {"bot": "1 order is late:\n*CV-2390* · Sita P. · progressive lenses\nPrime Lens promised Fri 4 Dec.", "opts": ["Tell the customer"], "pick": 0},
            {"bot": "Sent to Sita P. on WhatsApp: \"Your lenses are taking 2 more days. We will message you when ready.\"", "opts": []},
        ]),
    },
    "dental": {
        "heading": "Both chairs for the whole day",
        "title": "Smile Dental Care · Today", "who": "Doctor and front desk",
        "kpis": [("Appointments", "18", "3 slots free after 5 PM"), ("Arrived", "7", "1 waiting now"),
                 ("Sittings due this week", "11", "reminders sent"), ("Recall visits", "6", "from 6-month reminders")],
        "chart": ("Visits by treatment, this month", ["Check-up", "Cleaning", "Fillings", "Root canal", "Braces"], [42, 31, 26, 14, 9]),
        "table": ("Next patients", ["Time", "Patient", "For", "Status"],
                  [("4:00 PM", "Anil R.", "Root canal · sitting 2", "Arrived"), ("4:30 PM", "Lakshmi D.", "Cleaning", "Booked"), ("5:00 PM", "New patient", "Tooth pain", "Booked")]),
        "alerts": ["Anil R. balance Rs 2,500 after today", "No-show: 11:30 AM slot"],
        "ask": _ask("Ask your dashboard", [
            {"bot": "Good evening, doctor. Ask me about today or this week.", "opts": ["Who missed a sitting this month?", "How many free slots tomorrow?"], "pick": 0},
            {"bot": "3 patients missed a sitting:\nRamesh T. · root canal\nFarah S. · braces adjustment\nVenu G. · crown fitting", "opts": ["Send them a booking link"], "pick": 0},
            {"bot": "Sent. Each got a WhatsApp message with free times this week. 1 has already booked for Thursday.", "opts": []},
        ]),
    },
    "stores": {
        "heading": "Stock, credit and sales, without the notebook",
        "title": "Lakshmi Super Market · Today", "who": "Owner and billing staff",
        "kpis": [("Sales today", "Rs 64,800", "+8% vs last week"), ("WhatsApp orders", "27", "22 delivered"),
                 ("Credit to collect", "Rs 1,12,400", "from 58 customers"), ("Items low", "9", "reorder list ready")],
        "chart": ("Sales this week (Rs thousand)", ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"], [52, 48, 55, 61, 58, 79, 65]),
        "table": ("Low stock", ["Item", "Left", "Sells per day", "Order"],
                  [("Sunflower oil 1 L", "14", "9", "Today"), ("Sona masoori 25 kg", "6", "3", "Tomorrow"), ("Toothpaste 150 g", "11", "5", "Tomorrow")]),
        "alerts": ["12 credit customers over 30 days", "Delivery LS-219 out at 6:10 PM"],
        "ask": _ask("Ask your dashboard", [
            {"bot": "Namaste! Ask me about sales, stock or credit.", "opts": ["Who owes the most credit?", "What should I reorder?"], "pick": 0},
            {"bot": "Top 3 credit balances:\nSrinivas K. · Rs 8,450 · 41 days\nPadma V. · Rs 6,200 · 35 days\nRaju B. · Rs 5,900 · 18 days", "opts": ["Send polite reminders"], "pick": 0},
            {"bot": "Polite reminders sent with a UPI link to the 12 customers over 30 days. Padma V. has already paid Rs 3,000.", "opts": []},
        ]),
    },
}
