"""Builds the Tutorveda landing pages (SEO pages for Lucknow) and sitemap.xml.

Run from the repo folder:  python tools/build_pages.py
Edit the PAGES list below to change text or add a page, then run again.
"""
import html
import json
import os
from datetime import date
from urllib.parse import quote

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
SITE = "https://tutorveda.in"
WA = "918881502560"
PHONE1, PHONE1_TXT = "+918881502560", "+91 88815 02560"
PHONE2, PHONE2_TXT = "+916389242560", "+91 63892 42560"
INSTA = "https://www.instagram.com/tutor_veda/"
TODAY = date.today().isoformat()

AREAS = [
    "Gomti Nagar", "Indira Nagar", "Aliganj", "Hazratganj", "Mahanagar", "Alambagh", "Ashiyana",
    "Jankipuram", "Vikas Nagar", "Rajajipuram", "Chinhat", "Kapoorthala", "Nishatganj",
    "Sushant Golf City", "Vrindavan Yojana", "Telibagh", "Aminabad", "Charbagh", "Faizabad Road", "Sitapur Road",
]

WHY = [
    ("Verified tutors", "We check every tutor's ID, qualification and teaching experience before matching."),
    ("Free demo class", "Meet the tutor and attend a demo first. Decide only when you are happy."),
    ("Home or online", "One-to-one classes at your home in Lucknow, or live online classes."),
    ("Replace anytime", "Not satisfied? Tell us and we arrange another tutor at no extra cost."),
]

STEPS = [
    ("Share your need", "Tell us the class, subject, board and your area on WhatsApp or the demo form."),
    ("Get matched", "We shortlist a suitable verified tutor near you, usually within a day."),
    ("Free demo", "The tutor takes a demo class so you can judge the teaching style."),
    ("Start classes", "Fix the timing and fee, and regular classes begin."),
]

# Each page: slug, title (browser tab / Google), desc (Google snippet), h1, tag, lead,
# about (paragraphs), cover_title, cover (bullet list), faqs, wa (WhatsApp text).
PAGES = [
    {
        "slug": "home-tutor-lucknow", "crumb": "Home tutor in Lucknow",
        "title": "Home Tutor in Lucknow | Verified Home Tuition, Class 1–12 | Tutorveda",
        "desc": "Find a verified home tutor in Lucknow for Class 1 to 12, CBSE, ICSE, UP Board, JEE and NEET. One-to-one classes at home, free demo class. Call or WhatsApp Tutorveda.",
        "h1": 'Home tutor in <span class="gt">Lucknow</span> for every class and subject',
        "tag": "Free demo class in Lucknow",
        "lead": "Tutorveda arranges verified, experienced home tutors across Lucknow for Class 1 to 12, all boards and entrance exams. Your child learns one-to-one at home, at a time that suits your family.",
        "about": [
            "Finding a good home tutor in Lucknow usually means asking around, calling many people and hoping the teacher is reliable. Tutorveda makes it simple: tell us the class, subject, board and your locality, and we match you with a tutor who has taught that syllabus before.",
            "We work with tutors for CBSE, ICSE / ISC and UP Board schools, and for competitive preparation such as JEE, NEET and Olympiads. Every tutor is verified before they are matched, and you get a free demo class before you decide.",
            "Home tuition works best when the tutor and student are a good fit. If you feel the match is not right, tell us and we will arrange another tutor at no extra cost.",
        ],
        "cover_title": "What we offer in Lucknow",
        "cover": ["Home tutors for Nursery to Class 12", "CBSE, ICSE / ISC and UP Board", "Maths, Science, English, Hindi, Social Science",
                  "Physics, Chemistry, Biology, Accountancy, Economics", "JEE and NEET preparation", "Online one-to-one classes",
                  "Male and female tutors", "Weekday and weekend timings"],
        "faqs": [
            ("Which areas of Lucknow do you cover?", "We arrange home tutors across Lucknow, including Gomti Nagar, Indira Nagar, Aliganj, Hazratganj, Alambagh, Ashiyana, Jankipuram, Vikas Nagar and nearby areas. Share your locality and we will confirm a tutor near you."),
            ("How much does a home tutor in Lucknow cost?", "Fees depend on the class, subject, board, number of days per week and the tutor's experience. We tell you the exact fee before classes start, with no hidden charges."),
            ("Is the demo class free?", "Yes. The first demo class is free, so you can judge the tutor before you decide."),
            ("Can I get a female home tutor?", "Yes. Mention your preference while booking and we will match a female tutor where available."),
            ("Do you also provide online tuition?", "Yes. Live one-to-one online classes are available if you prefer learning from home on a laptop or tablet."),
        ],
        "wa": "Hello Tutorveda, I need a home tutor in Lucknow.",
    },
    {
        "slug": "maths-tutor-lucknow", "crumb": "Maths tutor in Lucknow",
        "title": "Maths Home Tutor in Lucknow | Class 1–12, JEE Maths | Tutorveda",
        "desc": "Experienced maths home tutors in Lucknow for Class 1 to 12, CBSE, ICSE and UP Board, plus JEE maths. Concept-first teaching, practice and tests. Free demo class.",
        "h1": 'Maths home tutor in <span class="gt">Lucknow</span>',
        "tag": "Maths · Class 1 to 12 · JEE",
        "lead": "Maths becomes easier with the right teacher. Our maths tutors in Lucknow teach concepts step by step, give regular practice and track your child's progress before every test.",
        "about": [
            "Many students lose marks in maths not because they cannot do it, but because a few basics were never clear. A one-to-one maths tutor finds those gaps, fixes them, and builds speed with regular practice.",
            "Our maths tutors cover the NCERT and board syllabus for CBSE, ICSE and UP Board, from tables and fractions in primary classes to algebra, trigonometry, coordinate geometry and calculus in Class 11 and 12. For JEE aspirants we provide tutors who focus on problem-solving and previous-year questions.",
        ],
        "cover_title": "Topics our maths tutors teach",
        "cover": ["Number system, fractions and decimals", "Algebra and linear equations", "Geometry and mensuration", "Trigonometry",
                  "Coordinate geometry", "Probability and statistics", "Calculus for Class 11–12", "JEE Main / Advanced maths",
                  "Board exam practice and sample papers", "Weekly tests and doubt sessions"],
        "faqs": [
            ("Do you have maths tutors for Class 10 board exams?", "Yes. Our tutors cover the full Class 10 syllabus, sample papers and previous-year questions for CBSE, ICSE and UP Board."),
            ("Can the tutor help with JEE maths?", "Yes. We have tutors who teach JEE Main and Advanced level maths alongside the Class 11–12 board syllabus."),
            ("How many classes a week are needed?", "Most students take 3 to 5 classes a week. We suggest a plan after the demo, based on your child's level."),
            ("Is the first class free?", "Yes. The demo class is free."),
        ],
        "wa": "Hello Tutorveda, I need a maths home tutor in Lucknow.",
    },
    {
        "slug": "physics-tutor-lucknow", "crumb": "Physics tutor in Lucknow",
        "title": "Physics Home Tutor in Lucknow | Class 9–12, JEE, NEET | Tutorveda",
        "desc": "Physics home tutors in Lucknow for Class 9 to 12, CBSE, ICSE and UP Board, JEE and NEET. Clear concepts, numericals and board practice. Free demo class.",
        "h1": 'Physics home tutor in <span class="gt">Lucknow</span>',
        "tag": "Physics · Class 9 to 12 · JEE / NEET",
        "lead": "Physics needs both concepts and numericals. Our physics tutors in Lucknow explain the 'why' behind every formula and then practise numericals until your child can solve them alone.",
        "about": [
            "From motion and force in Class 9 to electrostatics, optics and modern physics in Class 12, physics builds chapter on chapter. A personal tutor makes sure no chapter is left weak before the next one begins.",
            "For JEE and NEET students, our tutors focus on problem-solving speed, derivations and previous-year questions, while keeping the board syllabus on track.",
        ],
        "cover_title": "What our physics tutors cover",
        "cover": ["Motion, force and laws of motion", "Work, energy and power", "Gravitation", "Thermodynamics", "Waves and sound",
                  "Electrostatics and current electricity", "Magnetism and EMI", "Optics", "Modern physics", "Numericals and derivations"],
        "faqs": [
            ("Do you provide physics tutors for NEET?", "Yes. We have tutors who teach physics for NEET with a focus on concepts and MCQ practice."),
            ("Can one tutor teach both physics and maths?", "Yes, for many classes we can arrange a tutor who teaches both. Tell us your requirement while booking."),
            ("Which boards do you cover?", "CBSE, ICSE / ISC and UP Board."),
            ("Is a demo class available?", "Yes, the first demo class is free."),
        ],
        "wa": "Hello Tutorveda, I need a physics home tutor in Lucknow.",
    },
    {
        "slug": "chemistry-tutor-lucknow", "crumb": "Chemistry tutor in Lucknow",
        "title": "Chemistry Home Tutor in Lucknow | Class 9–12, NEET, JEE | Tutorveda",
        "desc": "Chemistry home tutors in Lucknow for Class 9 to 12: physical, organic and inorganic chemistry for boards, NEET and JEE. Free demo class with Tutorveda.",
        "h1": 'Chemistry home tutor in <span class="gt">Lucknow</span>',
        "tag": "Chemistry · Class 9 to 12 · NEET / JEE",
        "lead": "Physical, organic and inorganic chemistry each need a different approach. Our chemistry tutors in Lucknow make reactions, mechanisms and numericals easy to remember and apply.",
        "about": [
            "Students often find organic chemistry confusing and physical chemistry calculation-heavy. A one-to-one tutor explains reaction mechanisms with clear logic, builds short notes for revision and practises numericals regularly.",
            "Our tutors follow the NCERT syllabus that boards, NEET and JEE are based on, so your child prepares for school exams and entrance exams together.",
        ],
        "cover_title": "What our chemistry tutors cover",
        "cover": ["Atomic structure and chemical bonding", "Mole concept and stoichiometry", "Periodic table", "Chemical equilibrium",
                  "Electrochemistry", "Organic reactions and mechanisms", "Coordination compounds", "Inorganic chemistry (p, d, f block)",
                  "NCERT-based revision notes", "NEET and JEE MCQ practice"],
        "faqs": [
            ("Do your chemistry tutors teach organic chemistry well?", "Yes. Our tutors focus on mechanisms and patterns so that reactions make sense instead of being memorised."),
            ("Is the coaching useful for NEET?", "Yes. NEET chemistry is NCERT-based, and our tutors cover it with MCQ practice."),
            ("Can I get a tutor for both chemistry and biology?", "Yes, for NEET students we can often arrange a tutor or a pair of tutors for both subjects."),
            ("Is the first class free?", "Yes, the demo class is free."),
        ],
        "wa": "Hello Tutorveda, I need a chemistry home tutor in Lucknow.",
    },
    {
        "slug": "biology-tutor-lucknow", "crumb": "Biology tutor in Lucknow",
        "title": "Biology Home Tutor in Lucknow | Class 9–12 & NEET Biology | Tutorveda",
        "desc": "Biology home tutors in Lucknow for Class 9 to 12 and NEET: botany, zoology and human physiology with diagrams and NCERT practice. Free demo class.",
        "h1": 'Biology home tutor in <span class="gt">Lucknow</span>',
        "tag": "Biology · Class 9 to 12 · NEET",
        "lead": "Biology carries the most marks in NEET. Our biology tutors in Lucknow teach botany, zoology and human physiology with diagrams, NCERT line-by-line reading and regular MCQ practice.",
        "about": [
            "Biology is a scoring subject when it is studied in the right order and revised often. A personal tutor plans chapters, explains processes with diagrams, and asks questions until the concept is clear.",
            "For NEET aspirants our tutors stick closely to NCERT, because most NEET biology questions come from it, and add previous-year questions and timed practice.",
        ],
        "cover_title": "What our biology tutors cover",
        "cover": ["Cell biology", "Plant physiology", "Human physiology", "Genetics and evolution", "Reproduction",
                  "Ecology and environment", "Biotechnology", "Diagrams and labelling", "NCERT line-by-line revision", "NEET MCQ practice"],
        "faqs": [
            ("Do you have biology tutors for NEET?", "Yes. Our NEET biology tutors follow NCERT closely and practise previous-year questions."),
            ("Do you teach Class 9 and 10 science as well?", "Yes. For Class 9 and 10 we arrange science tutors who teach physics, chemistry and biology together."),
            ("Can I get a female biology tutor?", "Yes, mention your preference while booking."),
            ("Is the demo class free?", "Yes."),
        ],
        "wa": "Hello Tutorveda, I need a biology home tutor in Lucknow.",
    },
    {
        "slug": "english-tutor-lucknow", "crumb": "English tutor in Lucknow",
        "title": "English Home Tutor in Lucknow | Grammar, Writing, Spoken English | Tutorveda",
        "desc": "English home tutors in Lucknow for Class 1 to 12: grammar, literature, writing skills and spoken English. CBSE, ICSE and UP Board. Free demo class.",
        "h1": 'English home tutor in <span class="gt">Lucknow</span>',
        "tag": "English · Grammar · Writing · Speaking",
        "lead": "Good English helps in every subject. Our English tutors in Lucknow build grammar, reading, writing and speaking skills, and prepare students for school and board exams.",
        "about": [
            "Our English tutors cover the school syllabus, including literature chapters, grammar and writing formats such as letters, notices and essays, for CBSE, ICSE and UP Board.",
            "For students who want to speak confidently, tutors add regular conversation practice, vocabulary and pronunciation, so improvement shows in class participation and interviews too.",
        ],
        "cover_title": "What our English tutors cover",
        "cover": ["Grammar from basics", "Reading comprehension", "Literature: prose and poetry", "Letter, notice and essay writing",
                  "Vocabulary building", "Spoken English and pronunciation", "ICSE English language and literature", "Board exam practice"],
        "faqs": [
            ("Do you offer spoken English classes?", "Yes. Tutors can focus on speaking, vocabulary and confidence, for students and adults."),
            ("Do you cover ICSE English?", "Yes, including English Language and Literature for ICSE and ISC."),
            ("Are online English classes available?", "Yes, live one-to-one online classes are available."),
            ("Is the demo class free?", "Yes."),
        ],
        "wa": "Hello Tutorveda, I need an English home tutor in Lucknow.",
    },
    {
        "slug": "primary-tutor-lucknow", "crumb": "Class 1–8 tutor in Lucknow",
        "title": "Home Tutor for Class 1 to 8 in Lucknow | Nursery, Primary, Middle | Tutorveda",
        "desc": "Patient home tutors in Lucknow for Nursery, KG and Class 1 to 8. All subjects, homework help and strong basics. CBSE, ICSE and UP Board. Free demo class.",
        "h1": 'Home tutor for <span class="gt">Class 1 to 8</span> in Lucknow',
        "tag": "Nursery · Primary · Middle school",
        "lead": "Strong basics in the early years make every later class easier. Our tutors in Lucknow teach young children with patience, help with homework and build reading, writing and maths skills.",
        "about": [
            "For Nursery to Class 5, our tutors focus on reading, handwriting, tables, basic maths and good study habits, with lessons that keep young children interested.",
            "For Class 6 to 8, tutors cover all subjects including maths, science, English, Hindi and social studies, help with school projects and prepare children for unit tests and exams.",
        ],
        "cover_title": "What our tutors help with",
        "cover": ["Reading and phonics", "Handwriting", "Tables and basic maths", "All subjects for Class 1 to 8", "Daily homework help",
                  "School projects", "Unit test and exam preparation", "Good study habits"],
        "faqs": [
            ("Can one tutor teach all subjects?", "Yes. For Class 1 to 8, one tutor usually teaches all main subjects."),
            ("Do you have tutors for Nursery and KG?", "Yes, we arrange patient tutors for pre-primary children too."),
            ("How long is each class?", "Usually 1 to 1.5 hours, depending on the child's age and needs."),
            ("Is the demo class free?", "Yes."),
        ],
        "wa": "Hello Tutorveda, I need a home tutor for my child (Class 1–8) in Lucknow.",
    },
    {
        "slug": "class-10-tutor-lucknow", "crumb": "Class 9–10 tutor in Lucknow",
        "title": "Home Tutor for Class 9 & 10 in Lucknow | CBSE, ICSE, UP Board | Tutorveda",
        "desc": "Home tutors in Lucknow for Class 9 and 10 board exam preparation: maths, science, English and social science for CBSE, ICSE and UP Board. Free demo class.",
        "h1": 'Home tutor for <span class="gt">Class 9 &amp; 10</span> in Lucknow',
        "tag": "Board exam preparation",
        "lead": "Class 10 boards are a big step. Our tutors in Lucknow complete the syllabus on time, revise it twice and practise sample papers so your child walks into the exam confident.",
        "about": [
            "Our tutors plan the year around the board exam: chapters first, then revision, then sample papers and previous-year questions. Regular tests show where more practice is needed.",
            "We have tutors for maths and science (physics, chemistry, biology), English, Hindi and social science, for CBSE, ICSE and UP Board students.",
        ],
        "cover_title": "How our tutors prepare students",
        "cover": ["Full syllabus completion", "Two rounds of revision", "Sample papers and previous-year papers", "Chapter-wise tests",
                  "Answer-writing practice", "Maths and science specialists", "English, Hindi and social science", "Pre-board preparation"],
        "faqs": [
            ("Can I get separate tutors for maths and science?", "Yes, or one tutor for both if you prefer. Tell us while booking."),
            ("Do you cover UP Board Class 10?", "Yes, along with CBSE and ICSE."),
            ("When should home tuition for Class 10 start?", "The earlier the better, ideally from the start of the session, but tutors can also help with revision close to exams."),
            ("Is the demo class free?", "Yes."),
        ],
        "wa": "Hello Tutorveda, I need a home tutor for Class 9/10 in Lucknow.",
    },
    {
        "slug": "class-12-tutor-lucknow", "crumb": "Class 11–12 tutor in Lucknow",
        "title": "Home Tutor for Class 11 & 12 in Lucknow | Science, Commerce | Tutorveda",
        "desc": "Subject-expert home tutors in Lucknow for Class 11 and 12: physics, chemistry, maths, biology, accountancy, economics and English. Boards and entrance exams. Free demo.",
        "h1": 'Home tutor for <span class="gt">Class 11 &amp; 12</span> in Lucknow',
        "tag": "Science · Commerce · Humanities",
        "lead": "Class 11 and 12 need subject experts. Our tutors in Lucknow teach science and commerce subjects in depth and balance board exams with entrance preparation.",
        "about": [
            "In Class 11 and 12 each subject needs a teacher who knows it deeply. We match a specialist tutor for each subject, so your child gets focused attention on the subjects that matter most.",
            "For science students we also cover JEE and NEET preparation alongside the board syllabus. For commerce students we arrange tutors for accountancy, economics, business studies and maths.",
        ],
        "cover_title": "Subjects for Class 11 and 12",
        "cover": ["Physics", "Chemistry", "Mathematics", "Biology", "Accountancy", "Economics", "Business Studies", "English",
                  "Computer Science", "Board and entrance preparation together"],
        "faqs": [
            ("Do you have commerce tutors?", "Yes, for accountancy, economics, business studies and maths."),
            ("Can the tutor prepare my child for JEE or NEET too?", "Yes. We arrange tutors who cover the board syllabus and entrance preparation together."),
            ("Do you cover ISC and UP Board?", "Yes, along with CBSE."),
            ("Is the demo class free?", "Yes."),
        ],
        "wa": "Hello Tutorveda, I need a home tutor for Class 11/12 in Lucknow.",
    },
    {
        "slug": "jee-tutor-lucknow", "crumb": "JEE home tutor in Lucknow",
        "title": "JEE Home Tutor in Lucknow | Physics, Chemistry, Maths | Tutorveda",
        "desc": "One-to-one JEE Main and Advanced home tutors in Lucknow for physics, chemistry and maths. Concept building, problem solving and test practice. Free demo class.",
        "h1": 'JEE home tutor in <span class="gt">Lucknow</span>',
        "tag": "JEE Main · JEE Advanced",
        "lead": "Coaching classes move fast and doubts pile up. A one-to-one JEE tutor in Lucknow clears doubts the same day, strengthens weak chapters and builds problem-solving speed.",
        "about": [
            "Our JEE tutors work alongside school and coaching, or as the main preparation. They plan chapters, solve problems of increasing difficulty and use previous-year papers and mock tests to track progress.",
            "We arrange separate subject tutors for physics, chemistry and maths, so each subject gets an expert.",
        ],
        "cover_title": "How our JEE tutors help",
        "cover": ["Concept building chapter by chapter", "Same-day doubt solving", "Problem-solving practice", "Previous-year JEE questions",
                  "Mock tests and analysis", "Time management", "Class 11 and 12 syllabus together", "Revision plans before the exam"],
        "faqs": [
            ("Can a home tutor replace JEE coaching?", "For many students, yes. Others use a home tutor alongside coaching to clear doubts and strengthen weak chapters."),
            ("Do you provide tutors for all three subjects?", "Yes, physics, chemistry and maths, usually as separate subject experts."),
            ("Are online JEE classes available?", "Yes, live one-to-one online classes are available."),
            ("Is the demo class free?", "Yes."),
        ],
        "wa": "Hello Tutorveda, I need a JEE home tutor in Lucknow.",
    },
    {
        "slug": "neet-tutor-lucknow", "crumb": "NEET home tutor in Lucknow",
        "title": "NEET Home Tutor in Lucknow | Biology, Chemistry, Physics | Tutorveda",
        "desc": "One-to-one NEET home tutors in Lucknow for biology, chemistry and physics. NCERT-focused teaching, MCQ practice and mock tests. Free demo class.",
        "h1": 'NEET home tutor in <span class="gt">Lucknow</span>',
        "tag": "NEET UG preparation",
        "lead": "NEET rewards strong NCERT knowledge and lots of practice. Our NEET tutors in Lucknow cover biology, chemistry and physics with NCERT-focused teaching and regular MCQ tests.",
        "about": [
            "Most NEET questions come straight from NCERT. Our tutors read NCERT line by line with students, explain diagrams and processes, and practise MCQs chapter by chapter.",
            "Physics and chemistry numericals get extra practice, because that is where many NEET students lose marks. Regular mock tests track progress before the exam.",
        ],
        "cover_title": "How our NEET tutors help",
        "cover": ["NCERT line-by-line biology", "Chemistry: physical, organic, inorganic", "Physics concepts and numericals", "Chapter-wise MCQ practice",
                  "Previous-year NEET questions", "Mock tests and analysis", "Short notes for revision", "Doubt solving"],
        "faqs": [
            ("Can a home tutor help with NEET along with school?", "Yes. Tutors cover the Class 11–12 board syllabus and NEET preparation together."),
            ("Do you have tutors for all three NEET subjects?", "Yes, biology, chemistry and physics."),
            ("Are female tutors available?", "Yes, mention your preference while booking."),
            ("Is the demo class free?", "Yes."),
        ],
        "wa": "Hello Tutorveda, I need a NEET home tutor in Lucknow.",
    },
]

NAV = [("index.html", "Home"), ("about.html", "About us"), ("home-tutor-lucknow.html", "Home tutors in Lucknow"), ("index.html#jobs", "Tuition jobs"), ("reviews.html", "Reviews"), ("contact.html", "Contact us")]

LEGAL_NAME = "TUTORVEDA"
ADDRESS = "Azeez Nagar, Madiyaon, Sitapur Road, Lucknow, Uttar Pradesh – 226021"
STREET, POSTCODE = "Azeez Nagar, Madiyaon, Sitapur Road", "226021"
EMAIL = "info@tutorveda.in"
EMAIL2 = "tutorveda41@gmail.com"
WA_BIZ, WA_BIZ_TXT = "918881653064", "+91 88816 53064"
FACEBOOK = "https://www.facebook.com/share/1Hsv4mQ8JY/"  # put the Facebook page link here, e.g. "https://www.facebook.com/..."

WA_SVG = '<svg viewBox="0 0 24 24" aria-hidden="true"><path d="M12 2a10 10 0 0 0-8.6 15.1L2 22l5-1.3A10 10 0 1 0 12 2zm5.3 14.1c-.2.6-1.3 1.2-1.8 1.2-.5.1-1 .1-3.3-.8-2.8-1.1-4.5-4-4.7-4.2-.1-.2-1.1-1.5-1.1-2.8s.7-2 1-2.3c.2-.3.5-.3.7-.3h.5c.2 0 .4 0 .6.5l.8 2c.1.2.1.4 0 .5l-.4.6-.4.4c-.1.1-.3.3-.1.6.2.3.7 1.2 1.6 2 1.1 1 2 1.3 2.3 1.4.3.1.5.1.6-.1l.9-1c.2-.3.4-.2.6-.1l1.9.9c.3.1.5.2.5.3.1.2.1.7-.2 1.2z"/></svg>'


def esc(s):
    return html.escape(s, quote=True)


def wa_link(text):
    return f"https://wa.me/{WA}?text={quote(text)}"


def plain(h1):
    return html.unescape(h1.replace('<span class="gt">', "").replace("</span>", ""))


def social():
    return [INSTA] + ([FACEBOOK] if FACEBOOK else [])


ORG = {"@type": "EducationalOrganization", "@id": f"{SITE}/#org", "name": "Tutorveda", "legalName": LEGAL_NAME, "url": f"{SITE}/",
       "logo": f"{SITE}/logo.png", "telephone": PHONE1.replace("+91", "+91-"), "email": EMAIL,
       "address": {"@type": "PostalAddress", "streetAddress": STREET, "postalCode": POSTCODE, "addressLocality": "Lucknow", "addressRegion": "Uttar Pradesh", "addressCountry": "IN"},
       "areaServed": {"@type": "City", "name": "Lucknow"}, "sameAs": social()}


def head(title, desc, url, ld):
    ld_html = "\n".join(f'<script type="application/ld+json">{json.dumps(x, ensure_ascii=False)}</script>' for x in ld)
    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>{esc(title)}</title>
<meta name="description" content="{esc(desc)}">
<link rel="canonical" href="{url}">
<meta name="theme-color" content="#1546a0">
<link rel="icon" type="image/png" href="logo.png?v=2">
<meta property="og:type" content="website">
<meta property="og:site_name" content="Tutorveda">
<meta property="og:url" content="{url}">
<meta property="og:title" content="{esc(title)}">
<meta property="og:description" content="{esc(desc)}">
<meta property="og:image" content="{SITE}/og.png">
<meta name="twitter:card" content="summary_large_image">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Sora:wght@700;800&family=Plus+Jakarta+Sans:wght@400;600;700;800&display=swap" rel="stylesheet">
<link rel="stylesheet" href="css/pages.css?v=3">
{ld_html}
</head>
<body>
<header class="top"><div class="wrap">
 <a class="logo" href="index.html"><img src="logo.png?v=2" alt="Tutorveda logo" width="46" height="46"><span><b>Tutor<i>veda</i></b><small>Home tutors in Lucknow</small></span></a>
 <nav aria-label="Main">{"".join(f'<a href="{h}">{esc(t)}</a>' for h, t in NAV)}</nav>
 <a class="btn o" href="index.html#demo">Book free demo</a>
</div></header>
"""


def foot(wa):
    tuition = "".join(f'<li><a href="{q["slug"]}.html">{esc(q["crumb"])}</a></li>' for q in PAGES)
    fb = f'<li><a href="{FACEBOOK}">👍 Facebook</a></li>' if FACEBOOK else ""
    return f"""
<footer><div class="wrap">
 <div class="cols">
  <div><h4>Tutorveda</h4><p style="margin:0 0 12px">Verified home and online tutors in Lucknow for Class 1 to 12, all boards, JEE and NEET.</p>
   <ul><li><a href="about.html">About us</a></li><li><a href="contact.html">Contact us</a></li><li><a href="tutor.html">Join as a tutor</a></li><li><a href="index.html#jobs">Tuition jobs</a></li><li><a href="reviews.html">Parent reviews</a></li></ul></div>
  <div><h4>Tuition in Lucknow</h4><ul>{tuition}</ul></div>
  <div><h4>Contact</h4><ul><li><a href="tel:{PHONE1}">📞 {PHONE1_TXT}</a></li><li><a href="tel:{PHONE2}">📞 {PHONE2_TXT}</a></li><li><a href="https://wa.me/{WA}">💬 WhatsApp: {PHONE1_TXT}</a></li><li><a href="https://wa.me/{WA_BIZ}">💬 WhatsApp Business: {WA_BIZ_TXT}</a></li><li><a href="mailto:{EMAIL}">✉️ {EMAIL}</a></li><li><a href="mailto:{EMAIL2}">✉️ {EMAIL2}</a></li><li><a href="{INSTA}">📷 Instagram</a></li>{fb}<li>📍 {esc(ADDRESS)}</li></ul></div>
 </div>
 <div class="legal">© {date.today().year} {LEGAL_NAME}. All rights reserved. · <a href="privacy-policy.html">Privacy Policy</a> · <a href="terms.html">Terms &amp; Conditions</a> · <a href="refund-policy.html">Refund Policy</a> · <a href="disclaimer.html">Disclaimer</a></div>
</div></footer>
<div class="fab"><a href="{wa}" aria-label="Chat on WhatsApp">{WA_SVG}</a></div>
</body>
</html>
"""


def page_html(p):
    url = f"{SITE}/{p['slug']}.html"
    others = [q for q in PAGES if q["slug"] != p["slug"]]
    ld = [
        {"@context": "https://schema.org", "@type": "Service", "name": plain(p["h1"]), "serviceType": "Home tuition",
         "description": p["desc"], "url": url, "provider": ORG, "areaServed": {"@type": "City", "name": "Lucknow"}},
        {"@context": "https://schema.org", "@type": "FAQPage", "mainEntity": [
            {"@type": "Question", "name": q, "acceptedAnswer": {"@type": "Answer", "text": a}} for q, a in p["faqs"]]},
        {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
            {"@type": "ListItem", "position": 1, "name": "Tutorveda", "item": f"{SITE}/"},
            {"@type": "ListItem", "position": 2, "name": p["crumb"], "item": url}]},
    ]
    about = "".join(f"<p>{esc(t)}</p>" for t in p["about"])
    cover = "".join(f"<li>{esc(t)}</li>" for t in p["cover"])
    why = "".join(f'<div class="card"><h3>{esc(a)}</h3><p>{esc(b)}</p></div>' for a, b in WHY)
    steps = "".join(f"<div><b>{esc(a)}</b><span>{esc(b)}</span></div>" for a, b in STEPS)
    areas = "".join(f"<span>{esc(a)}</span>" for a in AREAS)
    faqs = "".join(f"<details{' open' if i == 0 else ''}><summary>{esc(q)}</summary><p>{esc(a)}</p></details>" for i, (q, a) in enumerate(p["faqs"]))
    links = "".join(f'<a href="{q["slug"]}.html">{esc(q["crumb"])}</a>' for q in others)
    wa = wa_link(p["wa"])
    return head(p["title"], p["desc"], url, ld) + f"""
<main>
<section class="hero"><div class="wrap">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Tutorveda</a> › <span>{esc(p['crumb'])}</span></nav>
 <span class="tag">{esc(p['tag'])}</span>
 <h1>{p['h1']}</h1>
 <p class="lead">{esc(p['lead'])}</p>
 <div class="cta"><a class="btn b" href="index.html#demo">Book a free demo class</a><a class="btn wa" href="{wa}">Chat on WhatsApp</a><a class="btn w" href="tel:{PHONE1}">Call {PHONE1_TXT}</a></div>
 <ul class="ticks"><li>Verified tutors</li><li>Free demo class</li><li>Home or online</li><li>CBSE · ICSE · UP Board</li></ul>
</div></section>

<section class="sec"><div class="wrap prose">
 <h2>About this service</h2>
 {about}
 <h3 style="margin-top:28px">{esc(p['cover_title'])}</h3>
 <ul class="list">{cover}</ul>
</div></section>

<section class="sec alt"><div class="wrap">
 <h2>Why parents in Lucknow choose <span class="gt">Tutorveda</span></h2>
 <div class="grid">{why}</div>
</div></section>

<section class="sec"><div class="wrap">
 <h2>How it works</h2>
 <p class="sub">Getting a tutor takes four simple steps.</p>
 <div class="steps">{steps}</div>
</div></section>

<section class="sec alt"><div class="wrap">
 <h2>Areas we cover in Lucknow</h2>
 <p class="sub">Home tutors are available across Lucknow. If your area is not listed, message us; we will still try to find a tutor near you.</p>
 <div class="areas">{areas}</div>
</div></section>

<section class="sec"><div class="wrap">
 <h2>Frequently asked questions</h2>
 <div class="faq">{faqs}</div>
</div></section>

<section class="sec alt"><div class="wrap">
 <h2>Other tuition services in Lucknow</h2>
 <div class="links">{links}</div>
</div></section>

<section class="sec"><div class="wrap">
 <div class="band"><div><h2>Book a free demo class today</h2><p>Tell us the class, subject and your area in Lucknow. We will call you back.</p></div>
 <div class="cta" style="display:flex;flex-wrap:wrap;gap:12px"><a class="btn w" href="index.html#demo">Book free demo</a><a class="btn wa" href="{wa}">WhatsApp us</a></div></div>
</div></section>
</main>
""" + foot(wa)


# ---------------- company and legal pages ----------------
def info_page(slug, title, desc, h1, body, updated=True):
    url = f"{SITE}/{slug}.html"
    ld = [{"@context": "https://schema.org", "@type": "WebPage", "name": h1, "url": url, "publisher": ORG},
          {"@context": "https://schema.org", "@type": "BreadcrumbList", "itemListElement": [
              {"@type": "ListItem", "position": 1, "name": "Tutorveda", "item": f"{SITE}/"},
              {"@type": "ListItem", "position": 2, "name": h1, "item": url}]}]
    note = f'<p class="sub">Last updated: {date.today().strftime("%d %B %Y")}</p>' if updated else ""
    return head(title, desc, url, ld) + f"""
<main>
<section class="hero"><div class="wrap">
 <nav class="crumbs" aria-label="Breadcrumb"><a href="index.html">Tutorveda</a> › <span>{esc(h1)}</span></nav>
 <h1 style="margin-top:22px">{esc(h1)}</h1>
 {note}
</div></section>
<section class="sec"><div class="wrap prose legaltext">
{body}
</div></section>
</main>
""" + foot(wa_link("Hello Tutorveda, I have a question."))


CONTACT_LINES = f"""<ul>
<li><b>Business name:</b> {LEGAL_NAME}</li>
<li><b>Address:</b> {esc(ADDRESS)}</li>
<li><b>Phone:</b> <a href="tel:{PHONE1}">{PHONE1_TXT}</a>, <a href="tel:{PHONE2}">{PHONE2_TXT}</a></li>
<li><b>WhatsApp:</b> <a href="https://wa.me/{WA}">{PHONE1_TXT}</a> · <b>WhatsApp Business:</b> <a href="https://wa.me/{WA_BIZ}">{WA_BIZ_TXT}</a></li>
<li><b>Email:</b> <a href="mailto:{EMAIL}">{EMAIL}</a>, <a href="mailto:{EMAIL2}">{EMAIL2}</a></li>
</ul>"""

INFO = [
    ("about", "About Us | Tutorveda – Home Tutors in Lucknow",
     "About Tutorveda (TUTORVEDA), a home and online tuition service in Lucknow connecting parents with verified tutors for Class 1 to 12, JEE and NEET.",
     "About Us", f"""
<h2>Who we are</h2>
<p><b>Tutorveda</b> (registered business name <b>{LEGAL_NAME}</b>) is a home and online tuition service based in Lucknow, Uttar Pradesh. We connect parents and students with verified, experienced tutors for one-to-one classes at home or online.</p>
<p>Our aim is simple: every child should get a teacher who explains clearly, is patient and keeps them on track, without parents having to search for weeks.</p>
<h2>What we do</h2>
<ul>
<li>Home tutors in Lucknow for Nursery to Class 12</li>
<li>CBSE, ICSE / ISC and UP Board syllabus</li>
<li>Subject tutors for Maths, Science, Physics, Chemistry, Biology, English, Hindi, Accountancy, Economics and more</li>
<li>Preparation for JEE, NEET and other entrance exams</li>
<li>Live one-to-one online classes</li>
<li>Tuition jobs for qualified tutors who want to teach</li>
</ul>
<h2>How we work</h2>
<p>Parents share the class, subject, board and locality. We shortlist a suitable tutor whose identity, qualification and experience we have checked, and arrange a <b>free demo class</b>. Classes start only when the parent is satisfied. If the match is not right, we arrange another tutor.</p>
<p>Tutors register on our <a href="tutor.html">tutor portal</a> with their ID proof, qualification and photo. Their profile appears on our website only after our team reviews and approves it.</p>
<h2>Our office</h2>
{CONTACT_LINES}
<p><a class="btn b" href="contact.html">Contact us</a></p>
"""),
    ("contact", "Contact Us | Tutorveda – Home Tutors in Lucknow",
     f"Contact Tutorveda for home tutors in Lucknow. Call {PHONE1_TXT}, WhatsApp, or email {EMAIL}. Office: {ADDRESS}.",
     "Contact Us", f"""
<p>We are happy to help parents looking for a tutor and tutors looking for tuition jobs. Reach us in any of these ways:</p>
<div class="grid">
 <div class="card"><h3>📞 Call us</h3><p><a href="tel:{PHONE1}">{PHONE1_TXT}</a><br><a href="tel:{PHONE2}">{PHONE2_TXT}</a></p></div>
 <div class="card"><h3>💬 WhatsApp</h3><p><a href="https://wa.me/{WA}">{PHONE1_TXT}</a><br>Business: <a href="https://wa.me/{WA_BIZ}">{WA_BIZ_TXT}</a></p></div>
 <div class="card"><h3>✉️ Email</h3><p><a href="mailto:{EMAIL}">{EMAIL}</a><br><a href="mailto:{EMAIL2}">{EMAIL2}</a></p></div>
 <div class="card"><h3>📍 Office address</h3><p>{LEGAL_NAME}<br>{esc(ADDRESS)}</p></div>
</div>
<h2 style="margin-top:36px">Find us</h2>
<iframe title="Tutorveda office on the map" src="https://www.google.com/maps?q={quote(ADDRESS)}&amp;output=embed" loading="lazy" style="width:100%;max-width:900px;height:340px;border:0;border-radius:18px;margin-top:16px"></iframe>
<h2 style="margin-top:36px">Working hours</h2>
<p>Monday to Saturday, 9:00 AM to 8:00 PM. WhatsApp messages are answered as soon as possible, including Sundays.</p>
<h2>Follow us</h2>
<p><a href="{INSTA}">Instagram: @tutor_veda</a>{f' · <a href="{FACEBOOK}">Facebook</a>' if FACEBOOK else ''}</p>
<p><a class="btn b" href="index.html#demo">Book a free demo class</a></p>
""", False),
    ("privacy-policy", "Privacy Policy | Tutorveda",
     "How Tutorveda (TUTORVEDA) collects, uses and protects the personal information of parents, students and tutors.",
     "Privacy Policy", f"""
<p>This Privacy Policy explains how <b>{LEGAL_NAME}</b> ("Tutorveda", "we", "us") collects, uses and protects personal information when you use <a href="{SITE}/">tutorveda.in</a>, contact us, or register as a tutor.</p>
<h2>Information we collect</h2>
<ul>
<li><b>Parents and students:</b> name, mobile number, class, subject, board, locality and any message you send us through forms, phone or WhatsApp.</li>
<li><b>Tutors:</b> name, contact details, qualification, experience, subjects, locality, photo, ID proof and qualification documents uploaded on the tutor portal.</li>
<li><b>Basic technical data:</b> such as browser type and pages visited, used only to keep the website working well.</li>
</ul>
<h2>How we use it</h2>
<ul>
<li>To contact you and arrange a suitable tutor or tuition job.</li>
<li>To verify tutors before their profile is approved.</li>
<li>To send service updates by phone, SMS, email or WhatsApp. You can ask us to stop at any time.</li>
<li>To improve our services and keep the website secure.</li>
</ul>
<h2>Sharing</h2>
<p>We do not sell your personal information. We share only what is needed to arrange tuition: for example, a parent's requirement and locality with a matched tutor, or a tutor's approved public profile (name, photo, subjects, experience) on our website. Tutor ID proofs and documents are kept private and are seen only by our team. We may disclose information if required by law.</p>
<h2>Storage and security</h2>
<p>Data is stored with secure cloud providers with access controls. Tutor documents are kept in private storage. No method of storage is 100% secure, but we take reasonable steps to protect your information.</p>
<h2>Your choices</h2>
<p>You can ask us to access, correct or delete your information, or withdraw a tutor profile, by contacting us using the details below.</p>
<h2>WhatsApp communication</h2>
<p>When you message us on WhatsApp or share your number in our forms, you agree that we may reply to you on WhatsApp about your enquiry. We do not send promotional messages without your consent, and you can opt out by replying "STOP".</p>
<h2>Contact</h2>
{CONTACT_LINES}
"""),
    ("terms", "Terms & Conditions | Tutorveda",
     "Terms and conditions for using Tutorveda (TUTORVEDA) services and the tutorveda.in website.",
     "Terms & Conditions", f"""
<p>These terms apply to the use of <a href="{SITE}/">tutorveda.in</a> and the tuition services arranged by <b>{LEGAL_NAME}</b> ("Tutorveda"). By using the website or our services you agree to them.</p>
<h2>Our service</h2>
<p>Tutorveda connects parents and students with independent tutors for home and online tuition. We verify tutors' identity and qualifications before matching, but the teaching itself is delivered by the tutor.</p>
<h2>For parents and students</h2>
<ul>
<li>A demo class is offered free of charge before regular classes start.</li>
<li>The fee, timing and number of classes are agreed before regular classes begin.</li>
<li>Please share correct details about the class, subject and location so we can find the right tutor.</li>
<li>For the safety of children, a parent or guardian should be present at home during home tuition, especially for young students.</li>
</ul>
<h2>For tutors</h2>
<ul>
<li>Information and documents submitted must be true and belong to you. False documents lead to removal.</li>
<li>Tutors must behave professionally, be punctual and follow the agreed schedule.</li>
<li>Tutorveda may approve, edit, hide or remove a tutor profile at its discretion.</li>
</ul>
<h2>Website use</h2>
<p>Do not misuse the website, submit false enquiries or try to access data that is not yours. Content on this website belongs to Tutorveda and may not be copied without permission. Board names and logos belong to their respective owners and are used only to indicate the syllabus we teach.</p>
<h2>Limitation of liability</h2>
<p>We work hard to match the right tutor, but results depend on many factors, including the student's effort. Tutorveda is not liable for indirect losses arising from the use of the service.</p>
<h2>Changes</h2>
<p>We may update these terms from time to time. The latest version is always on this page.</p>
<h2>Governing law</h2>
<p>These terms are governed by the laws of India, and courts in Lucknow, Uttar Pradesh have jurisdiction.</p>
<h2>Contact</h2>
{CONTACT_LINES}
"""),
    ("refund-policy", "Refund Policy | Tutorveda",
     "Refund and cancellation policy for Tutorveda (TUTORVEDA) tuition services.",
     "Refund & Cancellation Policy", f"""
<h2>Free demo class</h2>
<p>The demo class is free. You pay nothing if you decide not to continue after the demo.</p>
<h2>Tuition fees</h2>
<p>Tuition fees are agreed before regular classes start. If fees are paid in advance for a period and classes are stopped, the fee for classes not yet taken is refundable or adjustable, after deducting the classes already held.</p>
<h2>Tutor replacement</h2>
<p>If you are not satisfied with a tutor, tell us and we will arrange a replacement at no extra cost before considering a refund.</p>
<h2>Cancellations</h2>
<p>To cancel or pause classes, inform us by phone, WhatsApp or email at least 24 hours in advance.</p>
<h2>How refunds are made</h2>
<p>Approved refunds are processed within 7 working days to the original payment method or by bank transfer / UPI.</p>
<h2>Contact for refunds</h2>
{CONTACT_LINES}
"""),
    ("disclaimer", "Disclaimer | Tutorveda",
     "Disclaimer for the Tutorveda (TUTORVEDA) website tutorveda.in.",
     "Disclaimer", f"""
<p>The information on <a href="{SITE}/">tutorveda.in</a> is provided by <b>{LEGAL_NAME}</b> for general information about our tuition services.</p>
<ul>
<li>Tutors are independent educators. We verify their identity, qualification and experience, but we do not guarantee specific marks, ranks or exam results.</li>
<li>Tutor profiles are based on information provided by the tutors and checked by our team; details such as availability may change.</li>
<li>Board names and logos (CBSE, CISCE, UP Board, IB, Cambridge, NIOS) belong to their respective organisations and are shown only to indicate the syllabus our tutors teach. Tutorveda is not affiliated with these boards.</li>
<li>Links to other websites are provided for convenience; we are not responsible for their content.</li>
</ul>
<h2>Contact</h2>
{CONTACT_LINES}
"""),
]


def sitemap():
    urls = ([("", "weekly", "1.0")]
            + [(f"{p['slug']}.html", "monthly", "0.9" if p["slug"] == "home-tutor-lucknow" else "0.8") for p in PAGES]
            + [("about.html", "monthly", "0.7"), ("contact.html", "monthly", "0.7"), ("tutor.html", "monthly", "0.5")]
            + [(f"{slug}.html", "yearly", "0.3") for slug in ("privacy-policy", "terms", "refund-policy", "disclaimer")])
    body = "".join(f"  <url>\n    <loc>{SITE}/{u}</loc>\n    <lastmod>{TODAY}</lastmod>\n    <changefreq>{c}</changefreq>\n    <priority>{pr}</priority>\n  </url>\n" for u, c, pr in urls)
    return f'<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n{body}</urlset>\n'


def write(name, text):
    with open(os.path.join(ROOT, name), "w", encoding="utf-8", newline="\n") as f:
        f.write(text)


if __name__ == "__main__":
    for p in PAGES:
        write(f"{p['slug']}.html", page_html(p))
    for slug, title, desc, h1, body, *rest in INFO:
        write(f"{slug}.html", info_page(slug, title, desc, h1, body, *rest))
    write("sitemap.xml", sitemap())
    print(f"Built {len(PAGES)} tuition pages, {len(INFO)} company pages + sitemap.xml")
