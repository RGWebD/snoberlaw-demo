# The Law Offices of Anwar "Andy" O. Snober, P.A. — verified facts only.
# See /workspace/web9-research/notes.md  (gathered 2026-11-30). Never contacted the firm.

# Trade / listing name (site, Google, Sunbiz). Bar legal name is in ATTORNEY_BAR.
NAME = 'The Law Offices of Anwar “Andy” O. Snober, P.A.'
NAME_SHORT = "Snober Law"
NAME_GOOGLE = "Anwar O Snober Law Offices"
NAME_SIGN = "The Law Offices of Anwar O. Snober, P.A."  # as on their office sign
PHONE = "(904) 281-2639"
PHONE_VANITY = "(904) 281-ANDY"
PHONE_TEL = "+19042812639"
# Site fax 2637 conflicts with Bar fax 2638 — omitted from primary contact; see report.
EMAIL = "snoberlaw@gmail.com"  # on their original site and the Bar profile

STREET = "6817 Southpoint Parkway, Suite 204"
LOCALITY = "Jacksonville"
REGION = "FL"
POSTAL = "32216"
PLAZA = "South Point Office Center"
LAT = 30.2612727
LNG = -81.5879488
GMAPS = "https://www.google.com/maps?cid=4189092859432236330"
MAP_EMBED = f"https://maps.google.com/maps?q={LAT},{LNG}&z=16&output=embed"

SITE_CANON = "https://rgwebd.github.io/snoberlaw-demo/"
THEIR_SITE = "https://snoberlaw.com/"  # placeholder as of 2026-11-30; do not use as a primary CTA
ARCHIVE = "https://web.archive.org/web/20250714025446/http://snoberlaw.com/"
ARCHIVE_DATE = "July 14, 2025"

TZ = "America/New_York"
# Google lists no hours. Their original site said Andy is available 24/7.
HOURS_GOOGLE = None
AVAIL_LINE = "Andy is available 24 hours a day, 7 days a week."
HOURS_NOTE = "Hours are not listed on Google. The line above is from their original website."

RATING = 4.9
REVIEW_COUNT = 31  # Google, viewed 2026-11-30
# 904biz the same day showed 4.8 from 32.

ATTORNEY_STYLE = 'Anwar “Andy” O. Snober'
ATTORNEY_BAR = "Anwar Odeh Snobar"  # Florida Bar roster spelling
BAR_NO = "997617"
BAR_URL = "https://www.floridabar.org/directories/find-mbr/profile/?num=997617"
BAR_STATUS = "Member in Good Standing, Eligible to Practice Law in Florida"
ADMITTED = "March 24, 1994"
ADMITTED_ISO = "1994-03-24"
DISCIPLINE = "The Florida Bar profile retrieved for this demo recorded a 10-year discipline history of None."

HERO_KICKER = "Jacksonville, Florida"
HERO_TITLE = "Your personal attorney on your side."
# Their words, used as the H1 / quoted line with a source chip.
THEIR_OPEN = (
    "Good people can be in the wrong place at the wrong time. "
    "Good people can be fooled into doing the wrong things. "
    "Good people sometimes make poor choices."
)
WHY_LINE = "He listens. He advises. He works for you."
WHY_BODY = (
    "When you hire an attorney, you expect a partner who knows the law and is on your side. "
    "You want to know that you still have control when decisions in your case are made. "
    "You need someone who will actually listen to what you want and will help you achieve that goal "
    "with the least possible stress to you. Andy does that with every client."
)
PERSONAL = (
    "Your personal attorney will be familiar with every aspect of your case. "
    "You know who you are going to speak with every time you call. "
    "You don’t need to tell your case to more than one person."
)
# We do not repeat their “you are guaranteed” sentence.
HERO_SUB = (
    "The Law Offices of Anwar “Andy” O. Snober, P.A. is a Jacksonville law office "
    "at South Point Office Center. Criminal defense and family law are the areas listed on their original website."
)
DIRECTIONS = (
    "The firm is conveniently located in the Southpoint Office Complex on Southpoint Parkway "
    "between Belfort Road and Salisbury Road, about 25 minutes from the Westside and about 20 minutes from Mandarin."
)

SVCS = [
    dict(
        id="criminal",
        name="Criminal Defense",
        prompt="If you have been accused, or arrested, Andy can help.",
        groups=[
            ("State and county cases", ["Felonies", "Misdemeanors", "DUI", "Domestic Battery", "Traffic Citations", "Juvenile Cases"]),
            ("Federal cases", ["Criminal Fraud", "RICO", "Trafficking"]),
        ],
        more=(
            "Their original criminal-defense page listed county, state, and federal criminal work, "
            "and named the matters in the lists on this page. The archived page also said Andy knows "
            "how criminal cases are developed from the inside out."
        ),
    ),
    dict(
        id="family",
        name="Family Law",
        prompt="Andy understands how stressful family issues can be, whether happy or sad.",
        groups=[
            ("Family law issues listed", [
                "Adoption", "Wills", "Name Change", "Dissolution",
                "Child Custody and Support", "Visitation", "Paternity", "Modifications",
            ]),
        ],
        more=(
            "Their original family-law page listed adoption, wills, name change, dissolution, "
            "child custody and support, visitation, paternity, and modifications."
        ),
    ),
]

# Fees from the archived site — conflicting figures, call to confirm, no Offer schema.
FEES_INTRO = (
    "Andy will discuss the fees with you upfront before you sign any retainer. "
    "Flat fees with no surprises in some instances. Additional out of pocket costs are discussed upfront."
)
FEES_300 = (
    "For Adoptions, Dissolutions, Child Support, Child Custody, and all other family law issues "
    "there is a $300.00 consult fee that will be deducted from your retainer if you choose to hire Andy."
)
FEES_200 = (
    "There is a reduced consultation fee if $200.00 for former clinets and referrals from family or friends"
)
FEES_150 = (
    "For Adoptions, Dissolutions, Child Support, Child Custody, and Visitation issues, "
    "there is a $150.00 consultation fee that will be deducted from your retainer if you choose to hire Andy."
)
FEES_NOTE = (
    "These figures are quoted from their original website, as archived on July 14, 2025. "
    "The family-law page on that same site listed a $150 consultation fee; the fees page listed $300, "
    "with a $200 reduced fee for former clients and referrals. Call to confirm current fees."
)

REVIEWS = [
    dict(
        name="mark charbin", when="7 months ago", src="Google",
        src_note="Google review, full text as also published on 904biz, captured Nov 30, 2026",
        src_chip="Google · Nov 30, 2026",
        stars=5, results=False, home=True,
        text=(
            "Andy is an outstanding attorney. He is very knowledgeable, communicates clearly, and stayed on top "
            "of my case from beginning to end. He responded quickly every time I had a question and kept me updated "
            "every day. Andy was constantly working to contact the detectives and attorneys involved in the case, "
            "and his dedication made a huge difference."
        ),
    ),
    dict(
        name="890 1000000", when="2 years ago", src="Google",
        src_note="Google review, full text as also published on 904biz, captured Nov 30, 2026",
        src_chip="Google · Nov 30, 2026",
        stars=5, results=False, home=True,
        text=(
            "I truly had the best experience with the Anwar Snober. Mr. Snober Is an outstanding attorney and sharp "
            "with his ability to read and understand his cases. It was truly a pleasure to work with him. I feel like "
            "I have friend for life. I appreciate your knowledge, help and kind words! Thank you Anwar Snober, I will "
            "be definitely referring all my friends and family to you."
        ),
    ),
    dict(
        name="Ed cej", when="a year ago", src="Google",
        src_note="Google review, full text as also published on 904biz, captured Nov 30, 2026",
        src_chip="Google · Nov 30, 2026",
        stars=5, results=True, home=False,
        text=(
            "I cannot recommend Anwar Snober and his law office enough. From the very beginning, he was attentive, "
            "professional, and thorough in handling my case. He took the time to explain every detail, kept me updated, "
            "and fought hard for the best possible outcome. His confidence in the courtroom and dedication to his clients "
            "made all the difference. I truly felt like I had someone in my corner who cared about my future. If you need "
            "a defense attorney who goes above and beyond, Mr. Snober is the one to call."
        ),
    ),
    dict(
        name="Carrie Owens", when="2 years ago", src="Google",
        src_note="Google review, full text as also published on 904biz, captured Nov 30, 2026",
        src_chip="Google · Nov 30, 2026",
        stars=5, results=True, home=False,
        text=(
            "If you’re seeking legal help look no further because you have absolutely found the lawyer to represent you. "
            "Andy has successfully helped my family (unfortunately) a couple of times and because of his work ethic his "
            "knowledge of the law, and the way he communicated with me he made it very easy to work with. I was most "
            "impressed with how fast he responded to the first call and every call after; if he was unable to call, he "
            "text me which saved this mother many of concerned and worried moments. Please know this, if you choose Anwar "
            "to represent you, he is going to give it to you straight and let you know what you’re up against, so if you’re "
            "looking for a lawyer to sugarcoat the case for you, he is definitely not your guy! In the long run, Andy’s "
            "excellent representation did keep the charge from being upheld. I have now known Andy for over 20 years and "
            "he is absolutely considered a part of the family and that’s the lawyer you want to have on your side. Thank you Andy"
        ),
    ),
]

FAQS = [
    (
        "Where is the office?",
        "The Law Offices of Anwar “Andy” O. Snober, P.A. is at 6817 Southpoint Parkway, Suite 204, "
        "Jacksonville, Florida 32216, in the South Point Office Center, on Southpoint Parkway between "
        "Belfort Road and Salisbury Road.",
    ),
    (
        "What are the hours?",
        "Google does not list hours for the office. Their original website said Andy is available 24 hours a day, "
        "7 days a week. Call (904) 281-2639 to confirm.",
    ),
    (
        "Who is the responsible attorney?",
        "The Florida Bar lists Anwar Odeh Snobar, Bar No. 997617, a member in good standing and eligible to practice "
        "in Florida, admitted March 24, 1994. He practices as Anwar “Andy” O. Snober. The office address is "
        "6817 Southpoint Parkway, Suite 204, Jacksonville, Florida 32216.",
    ),
    (
        "How do I request a consultation?",
        "Call (904) 281-ANDY (2639), or write to snoberlaw@gmail.com, the address listed on their original website "
        "and on The Florida Bar profile.",
    ),
    (
        "What work does the firm list?",
        "Their original website listed criminal defense (county, state, and federal, including the specific matters "
        "named on the practice-areas page) and family law (adoption, wills, name change, dissolution, child custody "
        "and support, visitation, paternity, and modifications).",
    ),
]

LEGAL_HIRE = (
    "The hiring of a lawyer is an important decision that should not be based solely upon advertisements. "
    "Before you decide, ask us to send you free written information about our qualifications and experience."
)
LEGAL_ADVICE = (
    "The information on this site is general information, not legal advice. "
    "Viewing it does not create an attorney-client relationship."
)
LEGAL_RESPONSIBLE = (
    "Responsible attorney: Anwar Odeh Snobar, Florida Bar No. 997617, "
    "6817 Southpoint Parkway, Suite 204, Jacksonville, Florida 32216."
)
LEGAL_RESULTS = "Past results do not guarantee a similar outcome."
NAME_NOTE = (
    "The Florida Bar roster lists the attorney’s name as Anwar Odeh Snobar. "
    "The firm name, his original website, and the Google listing use Snober."
)
