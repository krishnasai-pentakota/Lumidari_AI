"""Builds the Lumidari website.

    python3 src/build.py

Reads the templates in src/templates and the data in src/content.py, and writes
plain HTML pages to the repository root plus assets/site.css and assets/site.js.
"""
import hashlib
import json
import shutil
from pathlib import Path
from urllib.parse import quote

from jinja2 import Environment, FileSystemLoader, select_autoescape

import content as C

SRC = Path(__file__).parent
OUT = SRC.parent

GENERAL_ARCH = [
    ("Where customers find you", [
        ("Google Maps", "i-local", "A complete Google listing with photos, timings and a WhatsApp button."),
        ("Instagram and posts", "i-social", "Every post links to WhatsApp with a ready message."),
        ("QR on banners and bills", "i-qr", "One scan to book, order, pay or leave a review."),
    ]),
    ("What answers them", [
        ("WhatsApp assistant", "i-wa", "Answers the common questions with tap buttons, any hour, and hands the rest to you."),
        ("Your website", "i-web", "Fast, simple and built for phones, with the same booking or order rules."),
    ]),
    ("One system behind it", [
        ("Bookings and orders", "i-cal", "One list for every booking or order, from every source."),
        ("Records and payments", "i-files", "Customers, bills, advances and balances, entered once."),
    ]),
    ("What you see", [
        ("Owner's dashboard", "i-chart", "The whole business at a glance on your phone."),
        ("Staff screens", "i-users", "Each person sees only what they need. Money stays hidden from staff."),
        ("Reminders and reports", "i-bell", "Reminders, PDFs and daily summaries go out on their own."),
    ]),
]

TT_ARCH = [
    ("At the yard and mills", [
        ("Yard staff's phone", "i-phone", "Add the truck, driver photo, each sawmill's wood and weigh slip. No prices on their phone."),
        ("Mill supervisor", "i-users", "Fills the mill's day book: attendance, production, loads in and out, cash."),
    ]),
    ("Two apps", [
        ("Loads App", "i-load", "Every truck from planning to paid: tally, PDF, bill, payments and ledger."),
        ("Mills App", "i-book", "Each mill's daily book, weekly pay and profit or loss."),
    ]),
    ("One database with rules", [
        ("Roles and logins", "i-lock", "Owners, accountant, yard staff and mill staff each see only their part. Enforced by the database itself."),
        ("Photos and slips", "i-image", "Driver photos and weigh slips stored with their load."),
        ("History and backups", "i-shield", "Every change recorded; nightly backups."),
    ]),
    ("What the owner sees", [
        ("Owner's home", "i-chart", "Every truck, every mill and every rupee owed at a glance."),
        ("Dispatch PDF on WhatsApp", "i-wa", "When staff mark Load completed, the owner gets the dispatch details."),
        ("Party ledger", "i-rupee", "What each buyer owes, with a running balance."),
    ]),
]

CLINIC_ARCH = [
    ("Where patients find it", [
        ("Google Maps", "i-local", "Both branches with a booking link."),
        ("Banner QR", "i-qr", "One QR to book, one to leave a Google review."),
        ("Saved number", "i-wa", "Patients message the clinic's WhatsApp."),
    ]),
    ("What answers them", [
        ("Website booking", "i-web", "Branch, day and hour with a booking code."),
        ("WhatsApp assistant", "i-chat", "The same booking in a few taps. Never answers medical questions."),
    ]),
    ("One booking book", [
        ("Seat limits", "i-cal", "Six seats per hour, checked by the database. No double bookings."),
        ("Patient records", "i-lock", "Only signed-in clinic staff can see them."),
    ]),
    ("What the clinic sees", [
        ("Doctor's dashboard", "i-crm", "Today's list by slot: arrived, done, no-show, new or second visit."),
        ("Waiting-room TV", "i-tv", "Who is now and who is next, with no private details."),
    ]),
]

REPLY_ARCH = [
    ("The customer", [
        ("Says hi on WhatsApp", "i-wa", "From a saved number, a QR code or a button on Google or your website."),
    ]),
    ("WhatsApp Business Platform", [
        ("Official WhatsApp API", "i-shield", "Meta's official platform for businesses. Your number gets a verified business profile."),
    ]),
    ("Your assistant", [
        ("Your rules", "i-book", "Timings, prices, slots and answers you approve. It never makes things up."),
        ("Buttons and lists", "i-chat", "Customers tap instead of typing, so nothing is misunderstood."),
        ("Hand-over to a person", "i-users", "Anything unusual goes to you or your staff."),
    ]),
    ("Your business", [
        ("Booking or order saved", "i-cal", "Lands in your system, with a code."),
        ("Staff alert", "i-bell", "The right person is told straight away."),
        ("Reminder later", "i-clock", "Before the visit, when the order is ready, or a year later."),
    ]),
]


def wa_text(label="business", problem=None):
    who = f"I run a {label}" if label != "business" else "I run a business"
    lines = [f"Hi Lumidari, {who}."]
    if problem:
        lines.append(f"My main problem: {problem}.")
    lines.append("I would like a free business audit.")
    return "\n".join(lines)


def wa_url(label="business", problem=None):
    return f"https://wa.me/{C.WA_NUMBER}?text={quote(wa_text(label, problem))}"


def main():
    env = Environment(loader=FileSystemLoader(SRC / "templates"), autoescape=select_autoescape(["html"]),
                      trim_blocks=True, lstrip_blocks=True)
    env.globals["wa_url"] = wa_url

    assets = OUT / "assets"
    assets.mkdir(exist_ok=True)
    css = (SRC / "assets/base.css").read_text() + "\n" + (SRC / "assets/site.css").read_text()
    (assets / "site.css").write_text(css)
    shutil.copy(SRC / "assets/site.js", assets / "site.js")
    ver = hashlib.sha1((css + (SRC / "assets/site.js").read_text()).encode()).hexdigest()[:8]

    common = dict(businesses=C.BUSINESSES, promotion=C.PROMOTION, builds=C.BUILDS, site_url=C.SITE_URL,
                  wa_number=C.WA_NUMBER, phone=C.PHONE_DISPLAY, email=C.EMAIL, ver=ver,
                  wa_data=json.dumps(C.wa_problems(), ensure_ascii=False).replace("</", "<\\/"),
                  clinic_chat=C.clinic_chat(), general_arch=GENERAL_ARCH, tt_arch=TT_ARCH,
                  clinic_arch=CLINIC_ARCH, reply_arch=REPLY_ARCH)

    pages = [
        ("index.html", "home.html", "home", None, "Lumidari · We turn business problems into simple tools",
         "Apps, websites and WhatsApp assistants for local businesses: hotels, restaurants, optical stores, dental clinics and department stores. Free business audit.",
         C.REVIEWS["timbertrack"] + C.REVIEWS["clinic"]),
        ("timbertrack.html", "timbertrack.html", "timbertrack", "other", "TimberTrack for Aditya Traders · Lumidari",
         "How we replaced a timber trader's messy files with one app: Loads App and Mills App.", C.REVIEWS["timbertrack"]),
        ("clinic.html", "clinic.html", "clinic", "dental", "Sri Ratna's Homoeo Clinic · Lumidari",
         "Website, online booking, WhatsApp assistant, doctor's dashboard and waiting-room TV for a two-branch clinic.", C.REVIEWS["clinic"]),
        ("whatsapp-replies.html", "replies.html", "replies", "other", "How automated WhatsApp replies work · Lumidari",
         "What happens when a customer says hi, and which level of WhatsApp automation fits your business.", []),
        ("audit.html", "audit.html", "audit", "other", "Free business audit · Lumidari",
         "Three quick questions, sent to us on WhatsApp. We find what is slowing your business down.", []),
        ("promotion.html", "promotion.html", "promotion", "promotion", "Digital promotion (coming soon) · Lumidari",
         "Posts, reels, ads and WhatsApp offers that bring real customers. Coming soon.", []),
        ("404.html", "404.html", "404", None, "Page not found · Lumidari", "Page not found.", []),
    ]
    for b in C.BUSINESSES:
        pages.append((f"{b['slug']}.html", "business.html", b["slug"], b["slug"], f"{b['title']} · Lumidari",
                      b["lead"], []))

    for out, tpl, pid, biz, title, desc, revs in pages:
        b = next((x for x in C.BUSINESSES if x["slug"] == pid), None)
        html = env.get_template(tpl).render(page_id=pid, biz=biz, title=title, desc=desc, b=b,
                                            review_list=revs, dash=C.DASH.get(pid), **common)
        (OUT / out).write_text(html)
        print("wrote", out)


if __name__ == "__main__":
    main()
