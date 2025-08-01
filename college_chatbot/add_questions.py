import sqlite3

# Connect to the chatbot database
conn = sqlite3.connect('chatbot.db')
cursor = conn.cursor()

# Create the faqs table if not already created
cursor.execute('''
    CREATE TABLE IF NOT EXISTS faqs (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        question TEXT NOT NULL,
        answer TEXT NOT NULL
    )
''')

# Classifier to reduce confusion between similar user questions
def classify_question(user_input):
    user_input = user_input.lower()

    if any(word in user_input for word in ["department", "faculty", "subjects"]):
        return "What departments are available in Ruia College?"
    elif any(word in user_input for word in ["courses", "course", "program", "ug", "pg", "bmm", "msc", "phd"]):
        return "What are the popular courses offered at Ruia College?"
    elif "computer science" in user_input or "mass media" in user_input or "bmm" in user_input:
        return "Can I study Computer Science or Mass Media at Ruia?"
    elif any(word in user_input for word in ["clubs", "activities", "student life", "committees"]):
        return "Are there student clubs at Ruia College?"
    elif any(word in user_input for word in ["contact", "call", "email", "phone", "reach", "address"]):
        return "How can I contact Ruia College?"
    elif any(word in user_input for word in ["fee", "fees", "payment", "how much"]):
        return "What is the fee structure at Ruia College?"
    elif any(word in user_input for word in ["document", "required documents", "certificates", "admission proof"]):
        return "What documents are needed for admission?"
    elif "bonafide" in user_input:
        return "How can I get a bonafide certificate?"
    elif "transcript" in user_input:
        return "How do I get transcripts?"
    else:
        return user_input  # If nothing matches, return original input

# Updated + polite FAQs list
faqs = [

    # 1. Greeting variants
    ("Hi", "👋 Hello! I'm Ruia CollegeBot. How can I help you today? Ask me anything about admissions, fees, documents, or facilities."),
    ("Hello", "😊 Hi there! Welcome to Ruia CollegeBot. I'm here to assist you with any college-related queries."),
    ("Hey", "Hey! 🙌 Need help with anything about Ruia College? I’ve got you covered."),

    # 2. Help/assistance
    ("Can you help me?", "Absolutely! 💡 Just type your question like 'When does admission start?' or 'Where is the office?' and I’ll guide you."),
    ("I need assistance", "Of course! 😄 I'm here to help with everything from admissions to transcripts. Just ask your question."),
    
    # 3. Thank-you/exit messages
    ("Thank you", "You're most welcome! 🙏 If you have more questions later, just drop by anytime."),
    ("Thanks", "Happy to help! 😊 Wishing you the best on your academic journey."),
    ("Bye", "👋 Goodbye! Come back anytime if you need more help."),
    ("Goodbye", "Take care! 👋 Feel free to return for any college-related information."),

    # 4. Admission queries (combined answer: timing + rules + process)
    ("How do I apply for admission?", 
     "📚 Admissions usually start in **July** every year and go till **August**.\nApply online via: https://www.ruiacollege.edu\n\nSteps:\n1️⃣ Register/Login\n2️⃣ Fill the form\n3️⃣ Upload required docs\n4️⃣ Pay the application fee\n\n📋 Rules: 75% attendance mandatory | All docs must be original or notarized."),

    ("What are the admission dates and rules?", 
     "📅 Admissions open from **July 1st to August 15th**. You must maintain **75% attendance** and submit valid documents.\n\nApply here: https://www.ruiacollege.edu/admissions"),

    # 5. Address/location-based questions
    ("Where is the college located?", 
     "📍 Ramnarain Ruia Autonomous College is located in **Matunga East, Mumbai - 400019**.\nNearest railway stations: Matunga, Dadar, King’s Circle.\n🌐 Website: https://www.ruiacollege.edu"),

    ("What is the address of Ruia College?", 
     "🏫 Ramnarain Ruia Autonomous College\n📍 Matunga (East), Mumbai - 400019\n📞 Phone: 022-24143098\n🌐 Visit: https://www.ruiacollege.edu"),

    ("How do I reach Ruia College?", 
     "🚆 You can reach Ruia College easily via:\n- Matunga Station (Western/Central)\n- Dadar Station (10 mins walk)\n📍 Exact Address: Matunga East, Mumbai – 400019"),

    # 6. Office/contact info
    ("What are the office hours of Ruia College?", 
     "⌛ College office is open:\n- 🗓️ Mon–Fri: 10:00 AM – 5:00 PM\n- 🗓️ Sat: 10:00 AM – 1:00 PM\n❌ Closed on Sundays & Public Holidays."),

    ("How can I contact the principal?", 
     "📞 Call: 022-2414 3098\n📧 Email: principal@ruiacollege.edu\n📍 Office: Main Admin Building, 1st Floor"),

    ("Is there a helpline number?", 
     "☎️ Yes! Call: +91-9876543210\n📧 Or email: helpdesk@yourcollege.edu for quick support."),

    ("How can I contact Ruia College?",
     "📞 Phone: 022-2414 3098\n📧 Email: principal@ruiacollege.edu\n🏫 Address: Ramnarain Ruia Autonomous College, Matunga (East), Mumbai – 400019\n🌐 Website: [www.ruiacollege.edu](https://www.ruiacollege.edu)"),

    # 7. Certificates and documents
    ("How can I get a bonafide certificate?", 
     "📄 Visit: https://yourcollege.edu/bonafide\nLogin with student ID > Fill the request form > Submit.\n⏱️ Processing time: 2–3 working days."),

    ("How do I get transcripts?", 
     "📜 Request transcripts online at: https://yourcollege.edu/transcripts\nFill the form, upload docs, and pay fees.\n🛵 They will be delivered to your address within 7–10 days."),

    # 8. Hostel, ID cards, scholarships
    ("Is hostel facility available?", 
     "🏠 Yes! Hostel applications open during admissions. Apply at: https://yourcollege.edu/hostel\nFor queries, email: hostel@yourcollege.edu"),

    ("How do I get my ID card?", 
     "🪪 ID cards are issued during orientation. Lost it?\n➡️ Visit the admin office or email idcard@yourcollege.edu for a reissue."),

    ("How can I apply for scholarships?", 
     "🎓 Apply here: https://yourcollege.edu/scholarships\nChoose a scheme > Fill the form > Upload required docs > Submit.\n📋 Deadlines vary, so check regularly."),

    # Academic departments
    ("What departments are available in Ruia College?",
     "🏢 Ruia College offers a wide range of academic departments:\n\n🔬 **Science Departments**:\n- Physics\n- Chemistry\n- Biology\n- Zoology\n- Botany\n- Mathematics\n- Statistics\n- Computer Science\n\n📚 **Arts Departments**:\n- English\n- Marathi\n- Hindi\n- History\n- Political Science\n- Psychology\n- Philosophy\n- Mass Media\n\nExplore more at: https://www.ruiacollege.edu/departments"),

    # Courses offered
    ("What are the popular courses offered at Ruia College?",
     "🎓 Ruia College offers various academic programs:\n\n📘 **Undergraduate (UG)**:\n- B.Sc. in Physics, Chemistry, Biology, Comp. Sci, etc.\n- B.A. in English, History, Psychology, etc.\n- BMM (Mass Media)\n- B.Voc (Vocational Programs)\n\n📗 **Postgraduate (PG)**:\n- M.Sc. in Sciences\n- M.A. in Arts\n\n📕 **Doctoral (Ph.D)**:\n- Research programs in select subjects\n\n📋 Full list: https://www.ruiacollege.edu/courses"),

    ("Can I study Computer Science or Mass Media at Ruia?",
     "💻 Yes! Ruia offers B.Sc. in Computer Science and BMM (Bachelor of Mass Media).\nThese programs include hands-on labs, projects, and industry exposure."),

    # Clubs & student life
    ("Are there student clubs at Ruia College?",
     "🎉 Yes! Ruia has vibrant student clubs for every interest:\n\n- 🔬 Science Association\n- 🎭 Drama Club\n- 🎨 Arts Circle\n- 🎵 Music Club\n- 📸 Photography Club\n- 💃 Dance & Cultural groups\n\n🎯 Join via: https://www.ruiacollege.edu/student-life/clubs"),

    ("How do I join college clubs or committees?",
     "📝 Club registrations open at the start of the academic year.\nCheck notice boards or the college website for signup forms.\nMost clubs require a short interview or orientation."),

    # Fee-related queries
    ("What is the fee structure at Ruia College?",
     "💰 Fee structure varies by course and category (General/OBC/SC/ST).\nVisit https://www.ruiacollege.edu/fees to view the latest detailed fee chart.\nModes of payment: UPI, Netbanking, Debit/Credit Card."),

    ("How can I pay my college fees?",
     "💸 Log in to https://student.ruiacollege.edu\nGo to 'Payments' > Select Course/Semester > Pay securely via online options.\n💬 For fee-related help, contact: accounts@ruiacollege.edu"),

    # Documents for admission
    ("What documents are needed for admission?",
     "📎 You’ll need to upload the following during admission:\n\n- 10th & 12th Marksheet\n- Transfer Certificate\n- Passport-size Photos\n- Government ID (Aadhaar/Passport)\n- Caste/Income Certificate (if applicable)\n\nUpload via: https://www.ruiacollege.edu/admissions"),

    ("Are original documents required for admission?",
     "🗂️ Yes, original documents will be verified during physical reporting.\nScanned copies must be uploaded online first.\n🛑 Incomplete or fake documents may lead to rejection."),

        # Exams, results, and timetable
    ("Where can I check my exam timetable?", 
     "📅 Please select your **Department** and **Year** to get the exact timetable.\n\nTimetables are usually posted here:\n➡️ https://www.ruiacollege.edu/examinations\nAlso check the 📱 *Ruia Diary* app for real-time updates."),

    ("How do I check my semester result?", 
     "📊 Results are uploaded on the student portal:\n➡️ https://student.ruiacollege.edu/login\nLogin with your credentials and go to 'Results' section.\nYou can also view result updates on the *Ruia Diary* app."),

    ("Where is the academic calendar?", 
     "📆 The academic calendar is available at:\n➡️ https://www.ruiacollege.edu/calendar\nIt includes exam dates, semester breaks, and key academic deadlines.\n📱 Also check the *Ruia Diary* app for the latest updates."),

    ("What is the exam pattern or rules?", 
     "📝 Exams follow university guidelines. Most theory papers are 100 marks (80 written + 20 internals).\n\n⏳ Minimum passing marks: 40%\n📋 Carry your ID and hall ticket.\nNo cheating or malpractice allowed.\nRead more: https://www.ruiacollege.edu/examinations"),

    # Train & Bus concessions
    ("How can I get a train concession?", 
     "🚆 Train concession forms are available in the college office.\nYou’ll need:\n- Admission Receipt\n- College ID Card\n- Recent Passport-size Photo\nSubmit the filled form to the railway counter.\nAsk office staff for specific instructions."),

    ("Can I get a bus pass as a student?", 
     "🚌 Yes, students can apply for bus concessions.\nCollect the form from the office, attach your fee receipt and ID card, and submit it to the transport office or the BEST app if online.\nCheck with the admin staff for assistance."),

    # Basic college rules
    ("What are the basic rules in Ruia College?", 
     "📌 General College Rules:\n- 📵 No mobile phone use in classrooms\n- 🎓 75% attendance mandatory per subject\n- 🕒 Be punctual for lectures\n- 🚫 Ragging is strictly prohibited\n- 🪪 Always carry your valid college ID card"),

    # Student Clubs
    ("What student clubs are available at Ruia College?", 
     "🎉 Ruia College offers a variety of student-run clubs:\n\n- 🎭 Drama Club\n- 🎨 Arts Circle\n- 🎵 Music Club\n- 📸 Photography Club\n- 💃 Dance & Cultural Cell\n- 🧠 Literary Club\n- 🧬 Science Association\n- 🧑‍⚕️ Crisis Management Cell (CMC)\n- 🇮🇳 NSS (National Service Scheme)\n- 🪖 NCC (National Cadet Corps)\n- 🕉️ RSS (Ramnarain Social Services)\n\nCheck announcements on https://www.ruiacollege.edu/student-life/clubs or the college notice boards."),

    ("How can I join student clubs or NSS/NCC?", 
     "📝 To join clubs like NSS, NCC, or Fine Arts, look out for registration announcements on:\n➡️ College notice boards\n➡️ https://www.ruiacollege.edu/student-life/clubs\nMost clubs conduct orientations and basic selection rounds."),

]

# Insert all questions
cursor.execute("DELETE FROM faqs")  # Clear old entries to avoid duplicates
for q, a in faqs:
    cursor.execute("INSERT INTO faqs (question, answer) VALUES (?, ?)", (q, a))

conn.commit()
conn.close()
print(f"✅ {len(faqs)} polite & formatted Q&A inserted into chatbot.db successfully!")
