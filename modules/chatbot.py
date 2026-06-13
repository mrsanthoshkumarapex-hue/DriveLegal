def chatbot_response(question):

    question = question.lower()

    responses = {

        "helmet":
        "🪖 HELMET SAFETY RULES\n\nUnder MV Act Section 194D:\n• Fine: ₹1,000 for first offense\n• Penalty: ₹2,000 for subsequent violations\n• Mandatory for both rider and pillion passenger\n• Must meet ISI or DOT standards\n• Improper helmet use is also illegal\n• Why? Helmets reduce head injury risk by 71%\n• Non-compliance can lead to license suspension",

        "seatbelt":
        "🔒 SEATBELT SAFETY RULES\n\nUnder MV Act Section 194B:\n• Fine: ₹1,000 for driver\n• Fine: ₹1,000 per passenger (4-wheeler)\n• Mandatory for front and rear seats\n• Children under 14 must use child seats\n• Pregnant women exempted on medical grounds\n• Why? Seatbelts reduce fatal injury risk by 45%\n• Zero tolerance for non-compliance\n• Can be cited during routine checks",

        "overspeed":
        "⚡ OVERSPEEDING VIOLATIONS\n\nUnder MV Act Section 183:\n• Fine: ₹2,000 for exceeding speed limit by 10-20 km/h\n• Fine: ₹5,000 for exceeding by 20-40 km/h\n• Fine: ₹10,000+ for exceeding by 40+ km/h\n• License suspension for repeated violations\n• Can result in criminal charges\n• Speed varies: Urban (40-60 km/h), Highway (80-100 km/h)\n• Enforcement via speed guns and cameras\n• Impacts insurance premium negatively",

        "mobile":
        "📱 MOBILE PHONE WHILE DRIVING\n\nUnder MV Act Section 184:\n• Fine: ₹5,000 for first offense\n• Fine: ₹10,000+ for subsequent violations\n• License suspension possible (3-12 months)\n• Hands-free calling is permitted\n• GPS navigation with phone mounted is allowed\n• Why? Distracted driving causes 25% of accidents\n• Can be cited by traffic police during stops\n• Using navigation app without hands-free = violation",

        "drunk":
        "🚨 DRUNK DRIVING PENALTIES\n\nUnder MV Act Section 185:\n• Fine: ₹10,000 - ₹35,000 for first offense\n• Imprisonment: Up to 6 months\n• License cancellation/suspension\n• 2nd offense: ₹15,000 fine + 2 years imprisonment\n• Mandatory alcohol test via breathalyzer\n• Why? Drunk driving causes 30% of fatal accidents\n• Vehicle impounded for 3 months\n• Criminal record impacts future employment\n• Insurance claims may be rejected",

        "fine":
        "💰 TRAFFIC FINE INFORMATION\n\nTraffic fines depend on the specific violation:\n• Minor violations: ₹500 - ₹2,000\n• Major violations: ₹2,000 - ₹10,000\n• Serious crimes: ₹10,000 - ₹35,000+\n• Online payment available in many states\n• Non-payment leads to license suspension\n• Payment within 30 days recommended\n• Can challenge fine in traffic court\n• Plea for penalty reduction possible\nPlease mention the specific offense for detailed fine information.",

        "license":
        "📄 DRIVING LICENSE REQUIREMENTS\n\nUnder MV Act Section 181:\n• Driving without valid license: ₹5,000 fine\n• Imprisonment: Up to 3 months\n• License must be carried while driving\n• Renewal required before expiry date\n• International Permit needed for foreign travel\n• Different categories: LMV, HMV, Motorcycle, etc.\n• Age requirement: 18+ for auto, 16+ for two-wheeler\n• Medical fitness certificate required\n• Lost/damaged license: Apply for duplicate immediately",

        "insurance":
        "🛡️ VEHICLE INSURANCE REQUIREMENTS\n\nUnder MV Act Section 196:\n• Driving without valid insurance: ₹2,000 fine (1st offense)\n• Fine: ₹4,000 (subsequent offenses)\n• Third-party insurance is compulsory\n• Comprehensive coverage recommended\n• Insurance certificate must be carried\n• Valid for all India travel\n• Coverage includes third-party liability\n• Claim settlement within 30 days\n• Premium varies by vehicle value and type\n• Renewal must be done before expiry",

        "pollution":
        "♻️ POLLUTION CONTROL CERTIFICATE (PUC)\n\nUnder Motor Vehicles Act:\n• Valid PUC certificate must be carried\n• Fine: ₹1,000 for first offense without PUC\n• Fine: ₹2,000 for subsequent offenses\n• Renewal required every 6-12 months\n• Tested at authorized centers only\n• Tests measure emission levels\n• Why? Reduces air pollution and protects environment\n• Roadside checks enforce compliance\n• Electronic PUC available in many states\n• CNG vehicles need different emission standards",

        "speed limit":
        "🚗 SPEED LIMIT GUIDELINES\n\nSpeed limits vary by location and vehicle:\n• Urban areas: 40-60 km/h\n• Highways: 80-100 km/h\n• National highways: 100-120 km/h\n• School zones: 40 km/h (strictly enforced)\n• Residential areas: 40 km/h\n• Heavy vehicles: Different limits apply\n• Speed boards indicate current limit\n• Exceed by 10-20 km/h: ₹2,000 fine\n• Why? Reduces accident severity by 50%\n• Enforcement via speed cameras and radar guns",

        "traffic signal":
        "🚦 TRAFFIC SIGNAL VIOLATIONS\n\nUnder MV Act Section 176:\n• Red light crossing: ₹1,000 fine + 6 points\n• Yellow light: Proceed with caution, stopping is better\n• Green light: Safe to proceed after checking\n• Pedestrians have priority at zebra crossing\n• Camera enforcement at busy intersections\n• Fine doubled if accident occurs\n• Repeated violation: License suspension\n• Why? Prevents intersection crashes and pedestrian injuries",

        "parking":
        "🅿️ PARKING VIOLATION PENALTIES\n\nUnder City Traffic Regulations:\n• Illegal parking: ₹500-₹1,500 fine\n• Disabled parking misuse: ₹5,000 fine\n• Vehicle clamping/towing common\n• Towing charges: ₹2,000-₹5,000\n• Parking in no-parking zone: ₹1,000\n• Double parking: ₹1,500 fine\n• Blocking fire hydrants/exits: ₹2,000\n• Why? Keeps roads clear for traffic flow\n• Use designated parking only",

        "lane":
        "🛣️ LANE DISCIPLINE\n\nUnder Traffic Rules:\n• Unauthorized lane change: ₹500-₹1,000\n• Wrong-way driving: ₹5,000 fine\n• Staying in fast lane: ₹1,000\n• Keep right, overtake left (highways)\n• Motorcycles not allowed in bus lane\n• HOV/emergency lanes strictly monitored\n• Why? Prevents collisions and ensures smooth traffic\n• Enforcement through police and CCTV",

        "document":
        "📋 VEHICLE DOCUMENT REQUIREMENTS\n\nMandatory documents while driving:\n• Registration Certificate (RC): ₹5,000 fine if missing\n• Insurance Certificate: ₹2,000 fine if missing\n• Driving License: ₹5,000 fine if missing\n• PUC Certificate: ₹1,000 fine if missing\n• Permit (for commercial vehicles): ₹1,000 fine\n• All originals must be carried\n• Photocopies not accepted\n• Why? Proves vehicle ownership and compliance\n• Check validity dates regularly"
    }

    for keyword, answer in responses.items():

        if keyword in question:
            return answer

    return """
🚦 DriveLegal AI - Traffic Law Assistant

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

📋 ASK ABOUT - QUICK TOPICS:

✓ Helmet Rules & Penalties
✓ Seatbelt Safety Regulations  
✓ Overspeeding Violations & Fines
✓ Mobile Phone While Driving
✓ Drunk Driving Consequences
✓ Driving License Requirements
✓ Vehicle Insurance Mandates
✓ PUC Certificate Requirements
✓ Traffic Signal Violations
✓ Parking Penalties
✓ Lane Discipline Rules
✓ Vehicle Document Requirements
✓ Traffic Fines Information

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

💬 Example Questions You Can Ask:

• What is the fine for not wearing a helmet?
• What are seatbelt safety requirements?
• How much is the fine for overspeeding?
• Can I use mobile while driving?
• What are drunk driving penalties?
• Do I need a driving license?
• Is vehicle insurance mandatory?
• What is a PUC certificate?
• What happens if I cross a red light?
• Where can I park my vehicle?
• What documents should I carry?
• What are lane discipline rules?

━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━━

Type any traffic law question above or choose a topic!
"""