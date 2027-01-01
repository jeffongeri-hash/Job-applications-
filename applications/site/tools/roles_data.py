"""Role definitions: 18 LinkedIn postings (full text from the job-ops database), 16 from the earlier
Indeed/ZipRecruiter search, and 16 from the earlier application packages.

Fields
  id        slug used in URLs and file names
  group     list section
  kind      pa | research | inquiry (recruiter/agency/military: letter becomes a short email)
  track     picks the evidence paragraph and the resume emphasis (see generate.py)
  desc      "LI:<n>" pulls the full posting text from linkedin_roles.json, otherwise a summary
  hook      one sentence about why this employer or role, taken from the posting or search result
  gap       optional candid sentence for a requirement the applicant does not yet meet
  relocate  False for remote or Southern California roles where the "moving to the Sacramento area" line does not apply
  fit       [(status, text)], status in ok / warn / gap / info
  annual    top of the pay range as a yearly figure, used for the "below your $110k minimum" check
"""

G_ED = "Emergency & urgent care"
G_SPEC = "Specialty clinics"
G_PRIM = "Primary care & outpatient"
G_EXAM = "Exams & virtual"
G_LOCUM = "Locum & agencies"
G_RES = "Clinical research"
G_OTHER = "Federal & military"

LIC = ("warn", "California PA license is not issued yet (expected January 2027). Ask whether a start date after "
               "issue is acceptable.")
IND = "Indeed (via connector search)"
ZR = "ZipRecruiter (via connector search)"
LI = "LinkedIn (job-ops run, full posting text)"
PKG = "Earlier application package"

def zr(token):
    """ZipRecruiter redirect link from the connector's match token."""
    return "https://www.ziprecruiter.com/job-redirect?match_token=" + token + "&tsid=100000502"

KAISER_TEXT = 'Job Summary (shortened from the posting)\nUnder the direction of a supervising physician, the Physician Assistant provides high quality, efficient, team based patient focused care. Responsibilities may include managing patients in the office, hospital, ED and/or perioperative setting. May be required to first assist in the OR or perform other department specific procedures, and may facilitate on-call responsibilities for the supervising physician. Daily responsibilities vary with department and supervising physician needs and may require evening or weekend hours.\n\nEssential Responsibilities\n* Examines patients, performs comprehensive physical examinations, and compiles patient medical data.\n* Administers or orders diagnostic tests, such as imaging studies, electrocardiogram, and laboratory tests, and interprets results.\n* Performs therapeutic procedures such as injections, immunizations, suturing and wound care, and managing infection.\n* Develops and implements patient management plans, records progress notes, and assists in continuity of care.\n* Instructs and counsels patients on therapeutic regimens, growth and development, family planning, and health maintenance.\n* Depending on specialty: facilitates admissions, transfers and discharges, first assists in surgeries, rounds on inpatients.\n\nBasic Qualifications\n* Experience: N/A\n* Education: graduate from an ARC-PA accredited physician assistant program by start date.\n* Physician Assistant License (California) required at hire.\n* Basic Life Support.\n* National Provider Identifier required at hire.\n* Physician Assistant National Certificate required at hire.\n* Fluoroscopy permit required only for Orthopedics, Interventional Radiology and Radiation Oncology.\n\nSchedule\nPart-time, 32 hours a week, day shift, Monday, Wednesday, Thursday and Friday (off Tuesday), 8:30 AM to 5:00 PM. Travel: yes, 20% of the time. Primary location: Sacramento Point West Medical Offices. Union: UNAC-UHCP Physician Assistants.'
CBH_TEXT = 'Primary Care Physician Assistant (Community Behavioral Health, Woodland, CA)\nFull-time, in person. Pay: $150,000 to $200,000 per year. Benefits: dental, health and vision insurance.\n\nJob Summary\nWe are seeking a dynamic and compassionate Primary Care Physician Assistant to provide comprehensive primary care services, focusing on health promotion, disease prevention, and management of acute and chronic conditions, collaborating with physicians, nurses and other professionals in a fast-paced environment.\n\nDuties (as listed)\n* Conduct physical examinations and patient assessments, including vital signs and medical history intake.\n* Develop and implement treatment plans, including prescribing medications in accordance with DEA regulations and clinical guidelines.\n* Perform clinical procedures such as suturing, injection administration (including botulinum toxin treatments), phlebotomy, and aseptic techniques.\n* Manage acute pain cases, triage urgent needs, and coordinate care for patients with complex conditions across outpatient clinics, hospitals, or telehealth.\n* Interpret diagnostic tests including radiology reports and laboratory results.\n* Collaborate on discharge planning, hospice and palliative medicine, and post-acute care.\n* Maintain medical records in EMR/EHR systems such as Epic or eClinicalWorks while ensuring HIPAA compliance.\n* Participate in clinical research or clinical trials.\n* Assist in hospital settings with ICU or Level I/II trauma center experience, including ventilator management, airway management, and critical care procedures.\n* Engage in health coaching and client communication.\n\nExperience (as listed)\n* Proven experience in primary care with a foundation in internal medicine or family practice.\n* Prior hospital experience including inpatient care, emergency room exposure, or critical care (ICU or Level I/II trauma center preferred).\n* Proficiency with EMR systems such as Epic or Cerner; telehealth experience is a plus.\n* Hands-on skills in suturing, injections, phlebotomy, and diagnostic test interpretation.\n* Knowledge of CPT and ICD coding.\n* Ability to work within collaborative practice agreements.\nPrimary care: 1 year (preferred).'
HALO_TEXT = 'Physician Assistant, Medical & Surgical Dermatology (Halo Skin Institute, Folsom, CA)\nFull-time, 4-day workweek. Compensation: $150,000 to $500,000 per year, based on productivity. In person.\n\nHalo Skin Institute is seeking a motivated Physician Assistant with dermatology experience to join a growing practice. The position is designed for a PA who wants more than a traditional employed dermatology role, with a strong teaching environment, substantial earning potential, and opportunities to take on increasing clinical and leadership responsibility.\n\nWhat We Offer\n* 4-day workweek\n* $150,000 to $500,000 annual earning potential, based on productivity\n* Health insurance, 401(k) with employer match, paid malpractice coverage, paid time off and holidays, professional licensing fees covered\n* Strong clinical teaching and mentorship; increasing autonomy as experience and competency develop\n\nThe Position\n* Evaluate, diagnose and treat common and complex dermatologic conditions\n* Perform complete and focused skin examinations\n* Diagnose and manage acne, eczema, psoriasis, rosacea, rashes, skin cancers and other conditions\n* Perform shave and punch biopsies, cryotherapy, electrodessication and curettage\n* Perform surgical excisions as training and experience allow\n* Review pathology and laboratory results and coordinate follow-up\n\nQualifications\n* Graduate of an accredited Physician Assistant program\n* Current or eligible California Physician Assistant license\n* NCCPA certification\n* Minimum 6 months of dermatology experience\n* Strong interest in medical and surgical dermatology; excellent clinical judgment and communication skills'
NOTOPEN_TEXT = 'This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency.'
COMMON = ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')

ROLES = [
    # ------------------------------------------------------------------ LinkedIn, full postings
    dict(id="sutter-peds-ent", group=G_SPEC, kind="pa", track="surg", desc="LI:0",
         title="Nurse Practitioner or Physician Assistant, Pediatric ENT", employer="Sutter Health",
         location="Sacramento & Elk Grove, CA", pay="$168–231k/yr", annual=231000, posted="2026-10-06", source=LI,
         hook="Sutter Medical Group's new Pediatric ENT role, split between Sacramento and Elk Grove across inpatient "
              "and outpatient care, is the kind of procedural, family-facing work I want to build a career in.",
         gap="The posting asks for a year of ENT, allergy or audiology experience. I do not have that yet; what I bring "
             "is pediatric and surgical training, hands-on epistaxis management, and a willingness to be trained by "
             "your ENT physicians.",
         fit=[LIC, ("gap", "Posting requires 1+ year of prior experience in ENT, allergy or audiology. Your resume has "
                           "none; the letter says so directly."),
              ("ok", "Surgery, pediatrics and ED procedures (including 4 epistaxis cases) are the closest match you have."),
              ("ok", "Pay is well above your $110k minimum.")]),

    dict(id="army-pa-sacramento", group=G_OTHER, kind="inquiry", track="ed", desc="LI:1",
         title="Physician Assistant (U.S. Army)", employer="Army Healthcare (U.S. Army)",
         location="Sacramento, CA recruiting battalion", pay="Not listed", annual=None, posted="2026-10-06", source=LI,
         hook="I am interested in serving as an Army Physician Assistant and would like to understand the commissioning "
              "process.",
         letter_paras=[
             "I am a board-certified physician assistant (PA-C) working in the Emergency Department at UnityPoint "
             "Health – Allen Hospital since October 2025, with a Master of Science in Physician Assistant Studies from "
             "Des Moines University (August 2025).",
             "I am interested in serving as an Army Physician Assistant, and I would like to understand the "
             "commissioning process, the length of the service obligation, and current openings in the Sacramento area.",
             "In my current role I see 15–25 patients per shift in a high-volume emergency department, perform "
             "procedures independently, and hold ACLS, BLS and ATLS certification.",
             "Could we arrange a call? Please also tell me which documents you would need to confirm my eligibility.",
         ],
         fit=[("warn", "Military service, not a civilian job: it comes with a service commitment and a commissioning "
                       "process run through a recruiter."),
              ("warn", "Posting lists U.S. citizenship for Active Duty and permanent residency for Reserve. Confirm you "
                       "meet it."),
              ("info", "This one is written as a short email to the recruiter, not a cover letter.")]),

    dict(id="imagen-ir-pa", group=G_SPEC, kind="pa", track="surg", desc="LI:2",
         title="Interventional Radiology Physician Assistant / Nurse Practitioner (part-time, 2 days/week)",
         employer="Imagen Technologies", location="Inland Empire, CA (listed under Napa)", pay="Not listed",
         annual=None, posted="2026-10-05", source=LI, relocate=False,
         hook="A procedural practice that combines fluoroscopy-guided interventions with a broader IR case mix, working "
              "next to onsite radiologists, appeals to the part of my training that I enjoy most.",
         gap="I have not worked in interventional radiology; my procedural experience comes from the ED and my "
             "surgery rotation, and I would expect to be trained into the IR workflow.",
         fit=[LIC, ("gap", "Onsite in the Inland Empire (Southern California), a long way from Sacramento. Two days a "
                           "week, so it would need to be a second job or a move."),
              ("warn", "No interventional radiology experience on your resume."),
              ("ok", "Multiple positions are open.")]),

    dict(id="protouch-primary-carmichael", group=G_PRIM, kind="pa", track="primary", desc="LI:3",
         title="Physician Assistant, Primary Care / Internal Medicine", employer="Protouch Staffing",
         location="Carmichael, CA", pay="$75–95/hr", annual=197600, posted="2026-10-05", source=LI,
         hook="An established primary care and internal medicine practice serving a diverse adult and geriatric "
              "population, with a steady daily patient volume, is a good fit for how I am used to working.",
         gap="The posting says it wants an experienced PA with a minimum of 22 patients per day; I have about a year of "
             "full-time ED practice and see 15–25 patients per shift.",
         fit=[LIC, ("warn", "Requires current DEA registration. Ask whether it can follow the California license."),
              ("warn", "Wants an 'experienced' PA; you have about one year of practice."),
              ("ok", "Minimum 22 patients per day is in line with your 15–25 per ED shift."),
              ("info", "Travel between two sites 10–20 minutes apart, 1–2 days a week.")]),

    dict(id="kaiser-pa2-roseville", group=G_ED, kind="pa", track="ed", desc="LI:4",
         title="Physician Assistant II (Senior Physician Assistant)", employer="Kaiser Permanente",
         location="Roseville, CA", pay="$110–117/hr", annual=243360, posted="2026-10-04", source=LI,
         hook="The Senior Physician Assistant role at Kaiser Roseville spans the office, hospital, ED and "
              "perioperative settings, which matches the range of care I trained for.",
         gap="I know the posting asks for three years of PA experience in the last five. I have about a year of "
             "full-time emergency practice, so if a different level fits my experience better, I would welcome the "
             "chance to be considered for it.",
         fit=[LIC, ("gap", "Basic qualification: 3 years as a PA in the last 5. You have about 1 year, so this level is "
                           "unlikely. Ask whether a Physician Assistant I opening exists."),
              ("ok", "Setting (ED, hospital, office, first assist in the OR) matches your range."),
              ("ok", "Pay is far above your $110k minimum."),
              ("info", "May require evening or weekend hours and on-call.")]),

    dict(id="ucdavis-gi-pa", group=G_SPEC, kind="pa", track="gi", desc="LI:5",
         title="Gastroenterology Physician Assistant", employer="UC Davis Health",
         location="Sacramento, CA (Midtown ambulatory)", pay="$88–116/hr", annual=241280, posted="2026-10-05", source=LI,
         deadline="Apply by Oct 20, 2026, 11:59 p.m. PST",
         hook="Eight half-days of ambulatory GI care covering IBD, hepatology, motility and advanced endoscopy at UC Davis "
              "Health is a chance to join an academic specialty team.",
         gap="I have not worked in gastroenterology; I would bring ED experience managing GI emergencies and a strong "
             "interest in learning the specialty.",
         fit=[LIC, ("warn", "Deadline Oct 20, 2026 (11:59 p.m. PST). The same job is also posted under University of "
                            "California, Davis."),
              ("warn", "No GI-specific experience. The posting asks for care 'consistent with education and experience "
                       "in the specialty'."),
              ("ok", "Ambulatory, daytime and half-day blocks.")]),

    dict(id="loyal-source-examiner-rocklin", group=G_EXAM, kind="pa", track="exam", desc="LI:6",
         title="Examiner Physician Assistant (VA Compensation & Pension exams)", employer="Loyal Source Government Services",
         location="Rocklin, CA", pay="Not listed", annual=None, posted="2026-10-04", source=LI,
         hook="Performing focused physical assessments and writing objective, evidence-based opinions for Veterans' "
              "disability claims is careful, documentation-heavy work that I take seriously.",
         fit=[LIC, ("warn", "Not a treatment role: no prescribing, no treatment planning, no ongoing patient care. It "
                            "will not build your ED or procedural skills."),
              ("warn", "The listed education requirement mentions a nursing program. Confirm PAs are eligible before "
                       "applying."),
              ("info", "Pay not listed. Check it against your $110k minimum.")]),

    dict(id="pacific-skin-app-derm", group=G_SPEC, kind="pa", track="derm", desc="LI:8",
         title="Advanced Practice Provider, Dermatology", employer="Pacific Skin Institute",
         location="Sacramento, CA", pay="$95–211k/yr", annual=211000, posted="2026-10-06", source=LI,
         hook="A growing adult and pediatric medical and surgical dermatology practice with a four-month in-house "
              "training program, where prior dermatology experience is not required, is an ideal place for me to "
              "start in the specialty.",
         fit=[LIC, ("warn", "The posting body asks for a 'licensed Nurse Practitioner', though it also mentions PA/NP "
                            "teams. Ask whether PAs are considered."),
              ("ok", "Dermatology experience not required; 4-month training program. You have a dermatology rotation."),
              ("ok", "Wide pay range; the top is well above your minimum, so ask where a new PA lands.")]),

    dict(id="ucdavis-cardiology-acrc", group=G_RES, kind="research", track="research", desc="LI:9",
         title="Clinical Research Coordinator Assistant (Cardiology)", employer="UC Davis",
         location="Sacramento, CA", pay="$32–53/hr", annual=110240, posted="2026-10-06", source=LI,
         hook="Coordinating outpatient cardiovascular clinical trials, from recruitment and screening to enrollment, "
              "combines the research training I have with the cardiac patients I see in the ED.",
         fit=[("warn", "Coordinator-level: pay is well below a PA salary. Only makes sense as a fallback or side option."),
              ("ok", "Cardiology research. Your STEMI/NSTEMI/CHF ED experience is directly relevant."),
              ("info", "Requires dangerous-goods shipping certification every two years and the UC annual compliance "
                       "briefing (trained on the job).")]),

    dict(id="actalent-pulmonary-crc", group=G_RES, kind="research", track="research", desc="LI:10",
         title="Clinical Research Coordinator (Pulmonary)", employer="Actalent",
         location="Sacramento, CA", pay="$30–36/hr", annual=74880, posted="2026-10-06", source=LI,
         hook="A high-volume pulmonary research program running clinical trials and disease registries is a chance to "
              "use both my clinical and my research background.",
         fit=[("warn", "Coordinator-level pay, well below a PA salary."),
              ("ok", "Wants 1+ year of clinical research experience. You have your breast/oncology CRA role at IU Simon "
                     "(2022–2023), four research internships and two publications."),
              ("ok", "Pulmonary matches your COPD and respiratory ED experience.")]),

    dict(id="epic-care-med-onc-app", group=G_SPEC, kind="pa", track="onc", desc="LI:11",
         title="Medical Oncology, Advanced Practice Provider (NP or PA)", employer="Epic Care / The US Oncology Network",
         location="Pleasant Hill, CA", pay="$145–175k/yr", annual=175000, posted="2026-10-04", source=LI,
         hook="Epic Care's physician-led, multi-specialty group in the East Bay, with a medical oncology team that needs an "
              "advanced practice provider, is where I would like to use my MD Anderson rotation and my breast/oncology "
              "research experience.",
         fit=[LIC, ("warn", "Requires prescriptive authorization and an active DEA license. Both follow the California "
                            "license."),
              ("ok", "Oncology experience preferred but not required. You have a hematology/oncology rotation at MD Anderson "
                     "and a breast/oncology CRA role at IU Simon (2022–2023)."),
              ("ok", "Pay is above your minimum.")]),

    dict(id="alignment-care-anywhere-modesto", group=G_PRIM, kind="pa", track="primary", desc="LI:12",
         title="Advanced Practice Clinician, Care Anywhere (home visits, Stanislaus County)", employer="Alignment Health",
         location="Modesto, CA", pay="$130–195k/yr", annual=195498, posted="2026-10-06", source=LI,
         hook="Caring for seniors and the chronically ill and frail in their homes, as part of a team that includes "
              "nurses, health coaches and social workers, is work that matters to me.",
         fit=[LIC, ("ok", "Accepts an active NP or PA license. The RN license and furnishing number lines apply to NP only."),
              ("ok", "Prior experience: none required; 1 year of clinical or home care preferred. You have it."),
              ("warn", "Home visits across Stanislaus County: a lot of driving, about 1.5 hours from Sacramento."),
              ("ok", "Master's from a PA program is the stated education requirement.")]),

    dict(id="tvhc-adult-medicine", group=G_PRIM, kind="pa", track="primary", desc="LI:13",
         title="Nurse Practitioner / Physician Assistant, Adult Medicine", employer="Tiburcio Vasquez Health Center",
         location="Union City, CA", pay="$69–87/hr", annual=180960, posted="2026-10-05", source=LI,
         hook="Providing culturally sensitive, value-based adult care to a diverse, multilingual community at a "
              "Federally Qualified Health Center is the kind of mission I want to work in.",
         fit=[LIC, ("ok", "Outpatient adult medicine. Your family medicine, internal medicine and primary care rotations "
                          "apply."),
              ("ok", "Forgivable loan up to $50,000 after 18 months of employment and a 3-year commitment."),
              ("warn", "Union City is in the East Bay, about 2 hours from Sacramento.")]),

    dict(id="mrg-exams-modesto", group=G_EXAM, kind="pa", track="exam", desc="LI:14",
         title="Nurse Practitioner or Physician Assistant, Veteran Disability Assessments", employer="MRG Exams",
         location="Modesto, CA", pay="$66–75k/yr", annual=75000, posted="2026-10-05", source=LI,
         hook="Conducting focused in-person exams and completing accurate documentation for Veterans' disability "
              "claims is meaningful, detail-driven work.",
         fit=[LIC, ("gap", "Pay tops out at $75k, well below your $110k minimum."),
              ("warn", "Assessment role, not treatment. Will not build clinical skills.")]),

    dict(id="axis-annual-wellness-pleasanton", group=G_PRIM, kind="pa", track="primary", desc="LI:15",
         title="Annual Wellness Visit Provider", employer="Axis Community Health",
         location="Pleasanton, CA", pay="$75–122/hr", annual=253760, posted="2026-10-05", source=LI,
         hook="Axis Community Health's mission to provide quality, affordable care across all ages in the Tri-Valley "
              "area is one I would be glad to support.",
         gap="The posting asks for two years in a primary care setting. My primary care experience so far comes from "
             "my training rotations and about a year in the ED, so I would be a newer provider than you describe.",
         fit=[LIC, ("gap", "Requires 2+ years of experience in a primary care clinical setting. You have rotations only."),
              ("warn", "Requires current California license, DEA and board certification or eligibility with a set exam "
                       "date. The listing accepts MD, DO, PA or NP."),
              ("info", "Also asks for typing 35 wpm.")]),

    dict(id="medix-crc-walnut-creek", group=G_RES, kind="research", track="research", desc="LI:16",
         title="Clinical Research Coordinator (via Medix)", employer="Medix",
         location="Walnut Creek, CA", pay="Not listed", annual=None, posted="2026-10-05", source=LI,
         hook="Managing protocol-driven visits and end-to-end trial operations with principal investigators, sponsors "
              "and CROs is work I understand from the CRA side.",
         fit=[("warn", "Recruiter posting at coordinator level. Pay not listed; research roles pay below PA roles."),
              ("ok", "Bachelor's in a relevant field, or hands-on research experience, is required. You have a BS in "
                     "neuroscience and CRA work.")]),

    dict(id="sqrl-oncology-crc", group=G_RES, kind="research", track="research", desc="LI:17",
         title="Clinical Research Coordinator (Oncology)", employer="SQRL",
         location="Walnut Creek, CA (on site Mon–Fri)", pay="$37–48/hr", annual=99840, posted="2026-10-05", source=LI,
         hook="A fast-growing network of clinical research sites running oncology trials is a natural place to combine "
              "my breast/oncology CRA experience at IU Simon with my MD Anderson rotation.",
         fit=[("warn", "Coordinator-level pay, below a PA salary."),
              ("ok", "Benefits listed: 15 days PTO, 10 holidays, health/dental/vision, 4% 401(k) match."),
              ("ok", "Oncology matches your breast/oncology CRA role at IU Simon and your MD Anderson rotation.")]),

    dict(id="redbock-crc-pleasanton", group=G_RES, kind="research", track="research", desc="LI:18",
         title="Clinical Research Coordinator (part-time, 20–30 hrs/week)", employer="Redbock, an NES Fircroft company",
         location="Pleasanton, CA", pay="$40–45/hr", annual=None, posted="2026-10-06", source=LI,
         hook="A part-time coordinator role handling study visits, source documents and EDC data entry would let me "
              "keep clinical research skills sharp while I complete licensure.",
         fit=[("info", "Part-time (20–30 hrs/week). Could pair with a PA job."),
              ("ok", "Duties (visit scheduling, source documents, EDC entry, query resolution, adverse event follow-up) "
                     "match CRA training.")]),

    # ------------------------------------------------------------------ earlier connector search (Indeed / ZipRecruiter)
    dict(id="signify-in-home-traveler", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. In-home traveler NP/PA for the West Coast, California, "
            "$95.7–206.2k/yr, posted Oct 3. In-home visits with travel; not an ER role."),
         title="In-Home Traveler NP/PA, West Coast", employer="Signify Health", location="California (travel)",
         pay="$95.7–206.2k/yr", annual=206200, posted="2026-10-03", source=IND,
         url="https://to.indeed.com/aayz2sz9w886",
         hook="Signify's in-home visits bring care to patients where they live, and I would like to bring my family "
              "medicine and internal medicine training to that setting.",
         fit=[LIC, ("warn", "Travel across the West Coast. Check the schedule and how much is overnight."),
              ("info", "Pay range is wide ($95.7–206.2k); ask where a new PA starts.")]),

    dict(id="north-valley-mobile-wound-care", group=G_SPEC, kind="pa", track="surg", desc=(
            "Search summary. Full posting not captured. NP/PA, mobile wound care, part-time, Rancho Cordova. "
            "Listed at $240k+. Seen on ZipRecruiter two days before the search."),
         title="NP/PA, Mobile Wound Care (part-time)", employer="North Valley Specialty Group",
         location="Rancho Cordova, CA", pay="$240k+/yr", annual=240000, posted="2026-10-04", source=ZR,
         search_note="Search ZipRecruiter for 'North Valley Specialty Group wound care'.",
         hook="Mobile wound care is procedural, hands-on work, and I already perform incision and drainage, laceration "
              "repair and fracture management in the ED.",
         fit=[LIC, ("info", "Part-time. The $240k+ figure is likely a full-time equivalent; ask.")]),

    dict(id="sacramento-ent-stockton", group=G_SPEC, kind="pa", track="surg", desc=(
            "Search summary. Full posting not captured. PA for an ENT practice in Stockton, $120–145k/yr, posted "
            "Sept 17."),
         title="Physician Assistant (ENT)", employer="Sacramento ENT", location="Stockton, CA",
         pay="$120–145k/yr", annual=145000, posted="2026-09-17", source=IND,
         url="https://to.indeed.com/aa9czwkcbkcc",
         hook="An ENT practice is a procedural specialty where my ED epistaxis, laceration and I&D experience carries "
              "over directly.",
         gap="I have not worked in ENT; I would expect to be trained in the specialty.",
         fit=[LIC, ("warn", "No ENT experience on your resume."), ("ok", "Pay is above your minimum.")]),

    dict(id="community-behavioral-health-roseville", group=G_SPEC, kind="pa", track="bh", desc=(
            "Search summary. Full posting not captured. PA-C, behavioral health, Roseville (also Auburn), "
            "$135–180k/yr, posted Oct 1. Not an ER role."),
         title="PA-C (Behavioral Health)", employer="Community Behavioral Health", location="Roseville / Auburn, CA",
         pay="$135–180k/yr", annual=180000, posted="2026-10-01", source=IND,
         url="https://to.indeed.com/aavmcz9wkrtl",
         hook="A behavioral health practice in Roseville is a setting where the mental health rotation I completed "
              "would be put to use daily.",
         fit=[LIC, ("warn", "Behavioral health is a change from emergency medicine; you have one rotation."),
              ("ok", "Pay is well above your minimum."),
              ("info", "Also posted for Auburn: https://to.indeed.com/aalkm8g4vy4l")]),

    dict(id="panoramic-health-app-concord", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Advanced Practice Provider, Concord, $72–82/hr, posted "
            "Sept 29."),
         title="Advanced Practice Provider", employer="Panoramic Health", location="Concord, CA",
         pay="$72–82/hr", annual=170560, posted="2026-09-29", source=IND,
         url="https://to.indeed.com/aabjf7j7ctxv",
         hook="I am looking for an outpatient advanced practice role where I can build lasting patient relationships "
              "after my ED training.",
         fit=[LIC, ("warn", "Posting details were not captured. Read the full listing for specialty and schedule."),
              ("warn", "Concord is in the East Bay, about 1.5 hours from Sacramento.")]),

    dict(id="perlman-urology-virtual", group=G_EXAM, kind="pa", track="gi", desc=(
            "Search summary. Full posting not captured. Virtual urology PA, part-time, $130–160k/yr, California, "
            "posted Oct 1."),
         title="Urology PA (virtual, part-time)", employer="Perlman Clinic", location="Remote (California)",
         pay="$130–160k/yr", annual=160000, posted="2026-10-01", source=IND, relocate=False,
         url="https://to.indeed.com/aa2j22kkgnv4",
         hook="A virtual urology role would let me use the GU presentations I manage in the ED, such as urinary "
              "retention, in a specialty setting.",
         gap="I have not practiced urology or telemedicine; I would be learning both.",
         fit=[LIC, ("warn", "No telemedicine or urology experience on your resume."),
              ("info", "Part-time. Could pair with a clinic job.")]),

    dict(id="one-medical-virtual", group=G_EXAM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Virtual NP/PA, California license required, "
            "$59–65.50/hr, posted Sept 25."),
         title="Virtual NP/PA", employer="One Medical", location="Remote (California license)",
         pay="$59–65.50/hr", annual=136240, posted="2026-09-25", source=IND, relocate=False,
         url="https://to.indeed.com/aal987s74zph",
         hook="One Medical's virtual care model needs clinicians who can reach a sound assessment from the history "
              "and a focused exam, which is how I work with undifferentiated ED patients.",
         gap="I have not delivered care by telehealth yet.",
         fit=[("gap", "Needs an active California license, so you cannot start before it is issued (expected January 2027)."),
              ("warn", "No telehealth experience on your resume."),
              ("ok", "Hourly rate works out to about $123–136k/yr full-time.")]),

    dict(id="weatherby-locum-family-practice", group=G_LOCUM, kind="pa", track="locum", desc=(
            "Search summary. Full posting not captured. Locum PA, family practice, California, $70–90/hr, "
            "posted Sept 30."),
         title="Locum PA, Family Practice (California)", employer="Weatherby Healthcare", location="California",
         pay="$70–90/hr", annual=187200, posted="2026-09-30", source=IND,
         url="https://to.indeed.com/aadchy88mqqw",
         hook="Weatherby's California locum assignments in family practice would let me build outpatient experience "
              "across different clinics.",
         fit=[LIC, ("info", "Locum agencies need an issued license before placing you; ask when to apply.")]),

    dict(id="abbvie-cra1-derm", group=G_RES, kind="research", track="cra", desc=(
            "Search summary. Full posting not captured. Clinical Research Associate I, Southern California "
            "(Dermatology), Los Angeles, posted Oct 6. Pay not listed."),
         title="Clinical Research Associate I, Southern California (Dermatology)", employer="AbbVie",
         location="Los Angeles, CA", pay="Not listed", annual=None, posted="2026-10-06", source=IND, relocate=False,
         url="https://to.indeed.com/aaczlyzllgx7",
         hook="AbbVie's dermatology CRA I role fits my CRA experience and the clinical training from my dermatology "
              "rotation.",
         fit=[("warn", "CCRA is expired and recertification is in process; the letter says so. Finishing it first would "
                       "strengthen this application."),
              ("ok", "Entry-level CRA role: the most realistic CRA target found."),
              ("warn", "Los Angeles: far from Sacramento, with field travel.")]),

    dict(id="city-of-hope-cra1", group=G_RES, kind="research", track="cra", desc=(
            "Search summary. Full posting not captured. Clinical Research Associate I, Duarte, $34.50–43.22/hr, "
            "posted Oct 5. Institutional research role."),
         title="Clinical Research Associate I", employer="City of Hope", location="Duarte, CA",
         pay="$34.50–43.22/hr", annual=89900, posted="2026-10-05", source=IND, relocate=False,
         url="https://to.indeed.com/aa6vwwzysnsy",
         hook="City of Hope's research mission, with trials run inside the institution that treats the patients, "
              "appeals to my clinical and research training.",
         fit=[("warn", "Pay is below your $110k minimum."),
              ("warn", "Southern California (Duarte). Not near Sacramento."),
              ("warn", "CCRA is expired and recertification is in process; the letter says so.")]),

    dict(id="ucdavis-health-crc-zr", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. Clinical Research Coordinator, Sacramento, "
            "$72.7–116.9k/yr, posted the day of the search."),
         title="Clinical Research Coordinator", employer="UC Davis Health", location="Sacramento, CA",
         pay="$72.7–116.9k/yr", annual=116900, posted="2026-10-06", source=ZR,
         search_note="Search ZipRecruiter for 'UC Davis Health Clinical Research Coordinator'.",
         hook="UC Davis Health's research programs in Sacramento are a place where I would like to use my research "
              "training.",
         fit=[("ok", "Local, and the top of the range is above your $110k minimum."),
              ("info", "Different from the UC Davis cardiology ACRC posting above.")]),

    dict(id="retinal-consultants-crc", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. Clinical Research Coordinator, Sacramento, $62–89k/yr."),
         title="Clinical Research Coordinator", employer="Retinal Consultants Medical Group",
         location="Sacramento, CA", pay="$62–89k/yr", annual=89000, posted="", source=ZR,
         search_note="Search ZipRecruiter for 'Retinal Consultants Medical Group Clinical Research Coordinator'.",
         hook="A retinal research practice running clinical trials in Sacramento is a good fit for my research "
              "background.",
         fit=[("warn", "Pay is below your $110k minimum.")]),

    dict(id="apex-research-crc-fair-oaks", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. Clinical Research Coordinator, Fair Oaks, $56–70k/yr."),
         title="Clinical Research Coordinator", employer="APEX Research Group", location="Fair Oaks, CA",
         pay="$56–70k/yr", annual=70000, posted="", source=ZR,
         search_note="Search ZipRecruiter for 'APEX Research Group Clinical Research Coordinator'.",
         hook="APEX Research Group's trial work in Fair Oaks matches my research training.",
         fit=[("warn", "Pay is below your $110k minimum.")]),

    dict(id="thermo-fisher-fsp-cra", group=G_RES, kind="research", track="cra", desc=(
            "Search summary. Full posting not captured. FSP CRA II / Senior CRA I, Oncology, US West, remote, "
            "$60–109.5k/yr. Needs monitoring experience."),
         title="FSP CRA II / Senior CRA I, Oncology (US West)", employer="Thermo Fisher Scientific",
         location="Remote (US West)", pay="$60–109.5k/yr", annual=109500, posted="", source=ZR, relocate=False,
         search_note="Search ZipRecruiter for 'Thermo Fisher FSP CRA Oncology'.",
         hook="Thermo Fisher's oncology FSP role would let me combine my breast/oncology CRA experience with the "
              "oncology exposure from my MD Anderson rotation.",
         gap="I understand the role expects monitoring experience, and I would welcome the chance to discuss how my "
             "breast/oncology CRA work at IU Simon (2022–2023) and clinical training compare.",
         fit=[("warn", "Needs monitoring experience. Your IU Simon CRA role (2022–2023) now lists managing breast and gynecologic "
                       "oncology trials, sponsor updates and record keeping, but not site monitoring visits."),
              ("ok", "Oncology matches your breast/oncology CRA role and MD Anderson rotation."),
              ("warn", "CCRA is expired and recertification is in process; the letter says so."),
              ("warn", "Top of the range is below your $110k minimum.")]),

    dict(id="c-clinical-sr-cra-cns", group=G_RES, kind="research", track="cra", desc=(
            "Search summary. Full posting not captured. Senior CRA, CNS, San Diego with remote option, "
            "$66–136k/yr. Senior role."),
         title="Senior CRA, CNS", employer="C-Clinical", location="San Diego, CA (remote option)",
         pay="$66–136k/yr", annual=136000, posted="", source=ZR, relocate=False,
         search_note="Search ZipRecruiter for 'C-Clinical Senior CRA CNS'.",
         hook="C-Clinical's CNS trials fit my neuroscience degree and the neurological emergencies I see in the ED.",
         gap="This is a senior role. My CRA experience is from 2022 to 2023 at the IU Simon Comprehensive Cancer Center, "
             "and I would welcome a conversation about how it compares with what you need.",
         fit=[("gap", "Senior-level role. Expect to need years of direct monitoring experience."),
              ("warn", "CCRA is expired and recertification is in process; the letter says so.")]),

    dict(id="stanford-neuromuscular-crc", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. Neuromuscular Clinical Research Coordinator Associate, "
            "Stanford, $59.6–94.7k/yr, posted Oct 5."),
         title="Neuromuscular Clinical Research Coordinator Associate", employer="Stanford",
         location="Stanford, CA", pay="$59.6–94.7k/yr", annual=94700, posted="2026-10-05", source=IND, relocate=False,
         url="https://to.indeed.com/aapxdttbflry",
         hook="Stanford's neuromuscular research program matches my neuroscience degree and my neurological ED "
              "experience.",
         fit=[("warn", "Pay is below your $110k minimum. Stanford is in the Bay Area.")]),

    # ------------------------------------------------------------------ earlier application packages
    dict(id="talent-solution-partners-er-sacramento", group=G_ED, kind="pa", track="ed", desc=(
            "Search summary. Full posting not captured. Physician Assistant, Emergency / Urgent Care, onsite "
            "evening shift, Sacramento, $165–180k/yr, full-time. Posted about 4 days before the search."),
         title="Physician Assistant, Emergency / Urgent Care (onsite evening shift)",
         employer="Talent Solution Partners", location="Sacramento, CA", pay="$165–180k/yr", annual=180000,
         posted="2026-10-02", source=PKG,
         search_note="Search ZipRecruiter for 'Talent Solution Partners physician assistant Sacramento'.",
         hook="An onsite evening-shift emergency and urgent care role in Sacramento is a direct continuation of the "
              "work I do now.",
         fit=[LIC, ("ok", "Direct specialty match."), ("ok", "Pay is well above your minimum."),
              ("info", "Evening shift, onsite, full-time.")]),

    dict(id="vituity-ed-sacramento", group=G_ED, kind="pa", track="ed", desc=(
            "Search summary. Full posting not captured. Advanced Provider (PA/NP), Emergency Department, "
            "Sacramento, $63–67/hr. The posting described a large tertiary ED: 54 beds, an 11-bed pediatric ED, "
            "8 fast-track beds, about 110,000 visits a year, STEMI and stroke center."),
         title="Advanced Provider (PA/NP), Emergency Department", employer="Vituity", location="Sacramento, CA",
         pay="$63–67/hr", annual=139360, posted="", source=PKG,
         search_note="Search Vituity's careers site for 'Advanced Provider Sacramento Emergency'.",
         hook="A 54-bed tertiary ED with a fast track, a separate pediatric ED and STEMI and stroke programs "
              "is the kind of department where I want to grow.",
         fit=[LIC, ("ok", "Strong specialty match. STEMI and stroke center fits your ED work."),
              ("warn", "A bigger, higher-volume ED than your current one. Lead with what you have done."),
              ("ok", "PALS is useful for the pediatric ED, and you hold it.")]),

    dict(id="sutter-sacramento-ed", group=G_ED, kind="pa", track="ed", desc=(
            "Search summary. Full posting not captured. Physician Assistant, Emergency Medicine, Sutter Medical "
            "Center, Sacramento. The listing was dated April 29, 2026 and may be filled."),
         title="Physician Assistant, Emergency Medicine", employer="Sutter Medical Center, Sacramento",
         location="Sacramento, CA", pay="Not listed", annual=None, posted="2026-04-29", source=PKG,
         url="https://apcjobs-sutterhealth.icims.com/jobs/search",
         search_note="Search the Sutter APC careers site for 'Emergency Medicine Physician Assistant Sacramento'.",
         hook="Sutter Medical Center, Sacramento's emergency department is a direct match for the specialty I practice.",
         fit=[LIC, ("warn", "Listing was dated April 2026 and may be filled. Confirm it is open."),
              ("ok", "Strong specialty match.")]),

    dict(id="all-inclusive-urgent-care-carmichael", group=G_ED, kind="pa", track="urgent", desc=(
            "Search summary. Full posting not captured. Physician Assistant, Urgent Care, Carmichael, "
            "$150–180k/yr, full-time, on site. Seen on ZipRecruiter about 21 days before the search."),
         title="Physician Assistant, Urgent Care", employer="All Inclusive Medical Services Inc",
         location="Carmichael, CA", pay="$150–180k/yr", annual=180000, posted="2026-09-15", source=PKG,
         search_note="Search ZipRecruiter for 'All Inclusive Medical Services physician assistant urgent care'.",
         hook="Urgent care suits the pace and breadth of my ED experience.",
         fit=[LIC, ("ok", "Good fit: urgent care suits one year of ED."), ("ok", "Pay is well above your minimum."),
              ("info", "The employer also posts a separate skilled-nursing-facility role.")]),

    dict(id="gcs-group-pa-np-carmichael", group=G_ED, kind="pa", track="urgent", desc=(
            "Search summary. Full posting not captured. Physician Assistant / Nurse Practitioner, Carmichael, "
            "$135–165k/yr, full-time, posted Sept 21 and listed again Nov 9, 2026."),
         title="Physician Assistant (PA) / Nurse Practitioner (NP)", employer="GCS Group Inc.",
         location="Carmichael, CA", pay="$135–165k/yr", annual=165000, posted="2026-11-09", source=PKG,
         url="https://to.indeed.com/aaj2rjpnjsjn",
         hook="GCS Group's Carmichael role appeared in urgent care results, which is the setting I am looking for.",
         fit=[LIC, ("warn", "Specialty not clear from the result. Read the full listing."),
              ("ok", "Pay is above your minimum.")]),

    dict(id="teamhealth-stockton-ed", group=G_ED, kind="pa", track="ed", desc=(
            "Search summary. Full posting not captured. TeamHealth Emergency Medicine Advanced Practice "
            "Clinician, Stockton, $100–105/hr, full-time, posted Sept 22. Related: St. Joseph's Medical Center "
            "Stockton ED roles via PracticeMatch."),
         title="Emergency Medicine Advanced Practice Clinician", employer="TeamHealth", location="Stockton, CA",
         pay="$100–105/hr", annual=218400, posted="2026-09-22", source=PKG,
         url="https://to.indeed.com/aactyldflf6y",
         hook="TeamHealth's emergency medicine group in Stockton is a strong match for the specialty I practice.",
         gap="I understand some TeamHealth roles ask for around two years of emergency experience; I have about a "
             "year of full-time ED practice and would welcome a conversation about how I could fit.",
         fit=[LIC, ("warn", "TeamHealth ED roles often ask for about two years of EM experience. Ask before applying."),
              ("ok", "Pay is far above your minimum.")]),

    dict(id="teamhealth-lodi-ed", group=G_ED, kind="pa", track="ed", desc=(
            "Search summary. Full posting not captured. TeamHealth Emergency Medicine Advanced Practice "
            "Clinician, Lodi, $100–105/hr, full-time, posted Aug 25. Related: Lodi Memorial Hospital PA/NP "
            "$146–191k/yr via PracticeMatch."),
         title="Emergency Medicine Advanced Practice Clinician", employer="TeamHealth", location="Lodi, CA",
         pay="$100–105/hr", annual=218400, posted="2026-08-25", source=PKG,
         url="https://to.indeed.com/aap2kb226nhk",
         hook="Lodi is closer to Sacramento than most Central Valley options, and TeamHealth's emergency medicine "
              "group is a strong match for my specialty.",
         gap="I understand some TeamHealth roles ask for around two years of emergency experience; I have about a "
             "year of full-time ED practice and would welcome a conversation about how I could fit.",
         fit=[LIC, ("warn", "Same experience question as the Stockton posting. Posted in August, so it may be filled."),
              ("ok", "Pay is far above your minimum.")]),

    dict(id="barton-em-locum-california", group=G_LOCUM, kind="inquiry", track="locum", desc=(
            "Search summary. Full posting not captured. Locum Tenens PA, Emergency Medicine, California: 10-hour "
            "ER shifts, low-acuity, assignments of about 20 to 65 days, one starting Oct 12, 2026. Pay not listed."),
         title="Locum Tenens PA, Emergency Medicine (California)", employer="Barton Associates",
         location="California", pay="Not listed", annual=None, posted="", source=PKG,
         url="https://www.bartonassociates.com/locum-tenens-jobs/emergency-medicine-physician-assistant-ca-222975b/",
         hook="I am looking for emergency medicine locum assignments in California once my license is issued.",
         fit=[LIC, ("warn", "The Oct 12 start is before your January 2027 license. Ask about later assignments."),
              ("ok", "Best locum match for your ED experience.")]),

    dict(id="locumjobsonline-family-practice-sacramento", group=G_LOCUM, kind="inquiry", track="locum", desc=(
            "Search summary. Full posting not captured. Locum PA, family practice, Sacramento County, "
            "$126–164k/yr, full-time. Seen on ZipRecruiter about 7 days before the search."),
         title="Physician Assistant, Family Practice (locum)", employer="LocumJobsOnline",
         location="Sacramento County, CA", pay="$126–164k/yr", annual=164000, posted="", source=PKG,
         search_note="Search ZipRecruiter for 'LocumJobsOnline physician assistant family practice Sacramento'.",
         hook="A family practice locum assignment in Sacramento County could be a good bridge while I settle in.",
         fit=[LIC, ("ok", "Local and full-time, though family practice rather than ER.")]),

    dict(id="atc-west-redding-trauma-locum", group=G_LOCUM, kind="inquiry", track="surg", desc=(
            "Search summary. Full posting not captured. Locum PA, trauma surgery, Redding, $140–145/hr, "
            "part-time, posted Aug 24."),
         title="Locum PA, Trauma Surgery", employer="ATC-West Healthcare", location="Redding, CA",
         pay="$140–145/hr", annual=None, posted="2026-08-24", source=PKG,
         url="https://to.indeed.com/aafvbzd2bhxr",
         hook="A trauma surgery assignment builds on my ED trauma care and my ATLS certification.",
         fit=[LIC, ("warn", "Posted Aug 24, over 30 days ago. It may be filled."),
              ("warn", "Redding is far from Sacramento (about 2.5 hours)."), ("ok", "Trauma surgery is a related field.")]),

    dict(id="aya-locums-pa", group=G_LOCUM, kind="inquiry", track="locum", desc=(
            "Search summary. Full posting not captured. Locum Physician Assistant, United States, up to $115/hr, "
            "posted Aug 28."),
         title="Locum Physician Assistant", employer="Aya Locums", location="United States (ask about California)",
         pay="Up to $115/hr", annual=239200, posted="2026-08-28", source=PKG,
         url="https://to.indeed.com/aa7cfzkmr8c6",
         hook="I would like to be matched with locum PA assignments in California once my license is issued.",
         fit=[LIC, ("warn", "Posted Aug 28, over 30 days ago. It may be filled."),
              ("info", "General agency posting. Use it to reach a recruiter who can match California assignments.")]),

    dict(id="medix-np-pa-citrus-heights", group=G_LOCUM, kind="inquiry", track="ed", desc=(
            "Search summary. Full posting not captured. Medix recruiter posting for a Nurse Practitioner or "
            "Physician Assistant in Citrus Heights, $175–183k/yr, full-time, posted Sept 21."),
         title="Nurse Practitioner or Physician Assistant (recruiter posting)", employer="Medix",
         location="Citrus Heights, CA", pay="$175–183k/yr", annual=183000, posted="2026-09-21", source=PKG,
         url="https://to.indeed.com/aadm8syjpwh8",
         hook="I would like to learn which specialty and employer this Citrus Heights role is for.",
         fit=[LIC, ("warn", "Specialty not stated in the result. Ask the recruiter.")]),

    dict(id="jordan-search-np-pa-sacramento", group=G_LOCUM, kind="inquiry", track="ed", desc=(
            "Search summary. Full posting not captured. Jordan Search Consultants recruiter posting for NPs and "
            "PAs across multiple specialties, Greater Sacramento, from $130k/yr, permanent, posted Sept 15."),
         title="NPs and PAs, multiple specialties (recruiter posting)", employer="Jordan Search Consultants",
         location="Greater Sacramento, CA", pay="From $130k/yr", annual=None, posted="2026-10-06", source=PKG,
         url="https://to.indeed.com/aavmlzm8d87y",
         hook="I would like to learn which Greater Sacramento employers you represent for PAs.",
         fit=[LIC, ("info", "Recruiter: worth a short email to see which employers they represent.")]),

    dict(id="terumo-neuro-clinical-safety", group=G_RES, kind="research", track="cra", desc=(
            "Search summary. Full posting not captured. Specialist, Clinical Safety (US remote), Terumo Neuro, "
            "Aliso Viejo, $105,067–131,333/yr, posted July 10."),
         title="Specialist, Clinical Safety (US remote)", employer="Terumo Neuro", location="US remote (Aliso Viejo, CA)",
         pay="$105–131k/yr", annual=131333, posted="2026-07-10", source=PKG, relocate=False,
         url="https://to.indeed.com/aacwx9zlhpkj",
         hook="A clinical safety role fits a PA-C with ED experience in recognizing and describing adverse events, "
              "and my neuroscience degree and neurological ED experience are relevant to Terumo Neuro.",
         fit=[("warn", "Posted July 10: may be filled."),
              ("ok", "Best CRA-adjacent target: a PA-C clinical background fits safety review."),
              ("ok", "Remote, and the pay range is close to your minimum.")]),

    dict(id="actalent-sr-cra-remote", group=G_RES, kind="research", track="cra", desc=(
            "Search summary. Full posting not captured. Senior CRA II, remote, Oakland, $73–150k/yr. Seen on "
            "ZipRecruiter about 7 days before the search."),
         title="Senior CRA II (remote)", employer="Actalent", location="Oakland, CA (remote)",
         pay="$73–150k/yr", annual=150000, posted="", source=PKG, relocate=False,
         search_note="Search ZipRecruiter for 'Actalent Senior CRA II remote'.",
         hook="Actalent's remote CRA role would let me return to clinical research with a clinician's perspective.",
         gap="This is a senior role. My CRA experience is from 2022 to 2023 at the IU Simon Comprehensive Cancer Center, "
             "and I would welcome a conversation about how it compares with what you need.",
         fit=[("gap", "Stretch. Senior CRA roles expect several years of CRA experience; you have about one (2022–2023)."),
              ("warn", "CCRA is expired and recertification is in process; the letter says so.")]),

    dict(id="iqvia-sr-cra-sacramento", group=G_RES, kind="research", track="cra", desc=(
            "Search summary. Full posting not captured. Senior CRA, Early Clinical Development, Sacramento, "
            "$90,200–175,100/yr, posted June 30."),
         title="Senior CRA, Early Clinical Development", employer="IQVIA", location="Sacramento, CA",
         pay="$90.2–175.1k/yr", annual=175100, posted="2026-06-30", source=PKG,
         url="https://to.indeed.com/aarghymrs27c",
         hook="IQVIA's early clinical development work in Sacramento would pair my clinical training with research "
              "operations.",
         gap="This is a senior role. My CRA experience is from 2022 to 2023 at the IU Simon Comprehensive Cancer Center, "
             "and I would welcome a conversation about how it compares, or about a more junior opening.",
         fit=[("gap", "Stretch. IQVIA entry-level CRA roles usually want a trainee program or on-site monitoring."),
              ("warn", "Posted June 30, so it may be filled.")]),

    # ------------------------------------------------------------------ Friday search, Oct 9, 2026
    dict(id="sehatu-pa-roseville", group=G_EXAM, kind="pa", track="primary", desc="", posting="Sehatu is building the future of sleep care, providing end-to-end support for the full spectrum of sleep problems and overall healthspan.\n\nWe use technology and holistic, personalized tests and treatments backed by science to make the best sleep care accessible to everyone. We're tackling the root causes of sleep problems and improving patients' quality of life.\n\nWe are looking for a high-energy, licensed PA-C to be the face of Sehatu, elevating our brand and creating a premier patient experience.\n\n**WHAT YOU'LL DO**\n* Diagnose and treat the full spectrum of sleep disorders, emphasizing non-pharmaceutical management while establishing, tracking, and maintaining overall health.\n* Communicate with patients via phone, video call, in person, etc. (most of our care is provided virtually).\n* Coordinate patient care with our care team, health coaches and sleep instructors.\n\n**WHO YOU ARE**\n* High-energy and motivated.\n* Familiarity with sleep is a plus, but we will provide education and training.\n* Currently licensed in CA (other states are a plus).\n* Experience with Epic EHR is a plus.\n* Exceptional organizational skills and great follow-through on tasks.\n* Easily builds rapport and establishes relationships with a variety of individuals.\n\n**PAY AND HOURS**\nPay: $70.00 - $91.00 per hour. Expected hours: 24 - 40 per week.\nBenefits: 401(k) with matching, dental, health, life and vision insurance, flexible schedule, paid time off.\n\n**REQUIRED**\n* California medical license\n* DEA certification\n* PA-C\n\nWork location: in person (Roseville, CA).",
         title="Physician Assistant (sleep care)", employer="Sehatu Inc", location="Roseville, CA",
         pay="$70–91/hr", annual=189280, posted="2026-10-08", source=IND,
         url="https://to.indeed.com/aadkx6dlnswf",
         hook="Sehatu's approach to sleep care, which emphasizes non-pharmaceutical management along with nutrition, "
              "exercise and stress management, is a model of care I would like to work in.",
         gap="I do not yet have experience in sleep medicine, and I appreciate that your team provides education and "
             "training.",
         fit=[("gap", "Requires a current California PA license and DEA registration. Neither is issued yet (license "
                      "expected January 2027)."),
              ("ok", "Posted Oct 8 and local to Roseville. Flexible schedule, 24 to 40 hours a week."),
              ("warn", "Most care is by phone or video. You have no telehealth experience on your resume."),
              ("ok", "Sleep experience is not required; training is provided."),
              ("info", "At 24 hours a week the pay works out to about $87–114k a year.")]),

    dict(id="northbay-cardiac-clinic-pa-fairfield", group=G_SPEC, kind="pa", track="cardio", desc=(
            "Search summary. Full posting not captured. Physician Assistant, Cardiac Clinic (NBGW), full time, day "
            "shift, NorthBay Health, Fairfield, $102.7–139.1k/yr, on site. Seen on ZipRecruiter one day before the "
            "search. I could not find a second copy of this posting, so confirm it on NorthBay's careers page."),
         title="Physician Assistant, Cardiac Clinic (full time, day)", employer="NorthBay Health",
         location="Fairfield, CA", pay="$102.7–139.1k/yr", annual=139100, posted="2026-10-08", source=ZR,
         url="https://www.ziprecruiter.com/job-redirect?match_token=Cp8BChZIMWY2SjY0QVJ3Mk5FUzRmbkhRRndBEiQwMWExMjBiZi1jN2RjLTcxZWYtOTE0OC1lZTk5NzI0N2M5YzIaW0FBR3Q2MjlTLUhvT0R0cmJRdmlycDJ3WDIzaTVSbnNQYlVhSG5NYXpIRVdxX2hOS2psUVlyU1NFYnJFMFA1d196MVM5UHl0LXRZdVR1UXZ5U0Z1VE1RR1RvWG8gya0FEAEYya0F&tsid=100000502",
         hook="A cardiac clinic position at NorthBay Health connects directly to the cardiovascular emergencies I "
              "manage in the Emergency Department.",
         gap="I have not worked in an outpatient cardiology clinic, and I would expect to be trained in it.",
         fit=[LIC, ("ok", "Cardiology ties to your STEMI, NSTEMI, CHF and aortic aneurysm experience from the ED."),
              ("warn", "The pay range starts at $102.7k, below your $110k minimum. The top is $139.1k."),
              ("warn", "Fairfield is about 45 miles from Sacramento."),
              ("warn", "No outpatient cardiology experience on your resume.")]),

    dict(id="northbay-urgent-care-green-valley-pa", group=G_ED, kind="pa", track="urgent", desc=(
            "Search summary. Full posting not captured. Physician Assistant, Urgent Care, Green Valley, per diem, "
            "day shifts, NorthBay Health, Fairfield, $102.7–139.1k/yr annualized, on site. Seen on ZipRecruiter "
            "about 7 days before the search."),
         title="Physician Assistant, Urgent Care, Green Valley (per diem, day)", employer="NorthBay Health",
         location="Fairfield, CA", pay="$102.7–139.1k/yr", annual=139100, posted="2026-10-02", source=ZR,
         url="https://www.ziprecruiter.com/job-redirect?match_token=Cp8BChZSVGdKcWdXcjhhbDVLdVRsWnh3bjh3EiQwMWExMjBjMC0xYWY2LTczNTktOTk3Zi1kNjQ5YWU5YzBkNDgaW0FBRkt4cktodmt2Z05RZmV5b1lRSWM2cU9XNGJNM1FialkwNWtWbl9LRjVER0dmWGx3WURkQ21XMVllQ3dDTXZ6MEhLUDQ4Zk53OUlQNW5ucHFQdC12cWVuOW8gya0FEAEYya0F&tsid=100000502",
         hook="Urgent care at NorthBay's Green Valley site suits the pace and breadth of my emergency department "
              "experience.",
         fit=[LIC, ("ok", "Urgent care fits your ED experience."),
              ("warn", "Per diem: shifts are not guaranteed, so annual pay depends on how many you work."),
              ("warn", "Fairfield is about 45 miles from Sacramento.")]),

    dict(id="nsi-primary-care-app-stockton", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Nurse Practitioner / Physician Assistant (APP), Primary "
            "Care, Stockton, $130–180k/yr, full time, on site, from NSI Health Care Services. Listed twice on "
            "ZipRecruiter (under NSI Health Care Services and NSI Healthcare), 2 to 3 days before the search."),
         title="Nurse Practitioner / Physician Assistant (APP), Primary Care", employer="NSI Health Care Services",
         location="Stockton, CA", pay="$130–180k/yr", annual=180000, posted="2026-10-06", source=ZR,
         url="https://www.ziprecruiter.com/job-redirect?match_token=Cp8BChZzNzhoWk5uZ09qZEQtc2tCNVdnZWVnEiQwMWExMjBiZi1jN2RjLTcxZjItOTAyMi1lMDQyMTNiNzEyNGEaW0FBRW5QSjd1ZVNabkxrelhXbHFjOERkUldvTjBaenRHcTgyRk1XNmg0Q0VnQTNWVmI4c2J4WVh2ZmdEa3F3Rl84aEhlV0lDWF8xTFJOSlJvMGpydkhCVGR0TU0gya0FEAEYya0F&tsid=100000502",
         hook="A full-time primary care role for NPs and PAs in Stockton fits my family medicine, internal medicine "
              "and primary care training.",
         fit=[LIC, ("ok", "Primary care matches your family medicine, internal medicine and primary care rotations."),
              ("ok", "Pay range is above your minimum."),
              ("warn", "Stockton is about 50 miles from Sacramento.")]),

    dict(id="fcs-street-medicine-psychiatry-pa", group=G_SPEC, kind="pa", track="bh", desc=(
            "Search summary. Posting CA174b from FCS, Inc.: a full-time Physician Assistant on a street medicine "
            "team in Sacramento providing mental health treatment, with psychiatry experience wanted and a "
            "starting salary of $160k. ZipRecruiter shows it posted today; the copy on DocCafe was last updated "
            "May 28, 2026, so confirm it is still open."),
         title="Physician Assistant, Street Medicine (psychiatry), CA174b", employer="FCS, Inc.",
         location="Sacramento, CA", pay="From $160k/yr", annual=None, posted="2026-10-09", source=ZR + " and DocCafe",
         url="https://www.ziprecruiter.com/job-redirect?match_token=CpwBChZqcWZ2Q0M2TE1hRzhOeFNoR3drYTNBEiQwMWExMjBiZi1jN2RjLTcxZWEtOWNkYy01MTFkMDQyMzJkYzgaWEFBRzZDbU9lZzFmWl9jY1FDak0wald0R2F0Y19hM1JOY3pwbnlXQmhKMmJQYi1DWlNRMUZQLVJKY0p1YzFLTnl6NXpMUm9JZ2h4S0RMekpubE9FaWlTeUggya0FEAEYya0F&tsid=100000502",
         hook="FCS's street medicine team brings mental health treatment to people in Sacramento who need it most, "
              "which is care I would be proud to provide.",
         gap="My psychiatry experience is limited to my behavioral and mental health rotation, and I would be "
             "building that experience on the job.",
         fit=[LIC, ("gap", "Psychiatry experience wanted. You have one behavioral and mental health rotation."),
              ("warn", "The DocCafe copy was last updated May 28, 2026. ZipRecruiter shows it refreshed today, so "
                       "confirm it is open."),
              ("info", "Street medicine means care delivered in the community. Ask about safety, schedule and "
                       "supervision."),
              ("ok", "Local to Sacramento, and the pay starts well above your minimum.")]),

    dict(id="innocare-cra-remote", group=G_RES, kind="research", track="cra", desc="", posting="**Overview**\nClinical Research Associate is responsible for assisting with management of the day-to-day clinical trial operations including trial start-up, conduct, and close-out activities in accordance with Good Clinical Practices (GCP).\n\n**Responsibilities**\n* Acts as liaison between Project Managers and research site personnel\n* Monitors the conduct of clinical trials and compliance with established timelines\n* Adheres to protocol regulatory requirements, good clinical practice regulations, and standard operating procedures\n* Ensures compliance with the patient-consent process\n* Verifies the receipt, handling, accounting, storage conditions, and availability of clinical products under investigation\n* Verifies compliance and quality of collected data\n* Ensures compliance with the procedures to apply in the event of serious adverse events\n* Responsibilities primarily involve the management of assigned investigational study sites including pre-study, initiation, monitoring, and study close-out site visits.\n* Generate, revise, circulate and/or track project-specific documentation including the protocol, case report forms, informed consent forms, and regulatory packets.\n* Contribute to the maintenance of the Trial Master File and electronic project organization and documentation system.\n* Maintain contact with study sites, sponsors, and other involved parties.\n* Assist with management and review of site invoices received\n\n**Qualifications and requirements**\n* Bachelor's degree in Life Sciences, Nursing or a related discipline is required\n* Minimum of 2-3 years' experience with clinical site monitoring for CRO/Pharmaceutical/Biotech industries\n* Minimum 2 years' direct experience managing essential documents\n* Knowledge of Good Clinical Practices (GCP), clinical monitoring, study site oversight and management, and regulatory compliance\n* Excellent accuracy and attentiveness to detail; strong written and verbal communication skills\n* Highly organized and capable of working in a team environment under minimal supervision\n* Enjoy the fast pace in a start-up company\n* Willing and able to travel when needed (25% required)\n\nPay: $70,000 - $120,000 per year. Work location: remote.",
         title="Clinical Research Associate (remote)", employer="InnoCare Pharma", location="Remote",
         pay="$70–120k/yr", annual=120000, posted="2026-09-28", source=IND, relocate=False,
         url="https://to.indeed.com/aasxc4dbybtb",
         hook="InnoCare's CRA role covers trial start-up, monitoring and close-out at a growing company, which is the "
              "full cycle of work I want to return to.",
         gap="I understand the posting asks for two to three years of site monitoring experience. My CRA experience is "
             "from 2022 to 2023 at the IU Simon Comprehensive Cancer Center, and I would welcome a conversation about "
             "how it compares.",
         fit=[("gap", "Requires 2 to 3 years of clinical site monitoring and 2 years managing essential documents. "
                      "Your CRA role at IU Simon was about one year (2022 to 2023). It covers record keeping and "
                      "sponsor updates, but your resume does not show site monitoring visits."),
              ("warn", "CCRA is expired and recertification is in process; the letter says so."),
              ("warn", "25% travel is required."),
              ("ok", "Remote, and the range tops out above your $110k minimum.")]),

    dict(id="objectivehealth-crc2-folsom", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. Clinical Research Coordinator II, Folsom, $52–69k/yr, "
            "full time, on site, from ObjectiveHealth. Seen on ZipRecruiter about 7 days before the search."),
         title="Clinical Research Coordinator II", employer="ObjectiveHealth", location="Folsom, CA",
         pay="$52–69k/yr", annual=69000, posted="2026-10-02", source=ZR,
         url="https://www.ziprecruiter.com/job-redirect?match_token=CpQBChZJckpicnQzTGl1WWQwS1RVR2NSZWh3EiQwMWExMjBiZi1jN2Q2LTc2NGYtYTFlZS1iODAzNjJhNDlmNjMaUEFBRmlKUXBXNnRBMWs1N0hEY3YtOFRRWmV0WERCdEZGS3NSdmlhcjhBelRQRlFRZ05PcTViN1p6NlVxOXE0ZmtpanV0NnNpYkVhbGg1UUxZIMmtBRABGMmtBQ%3D%3D&tsid=100000502",
         hook="ObjectiveHealth's coordinator role in Folsom is in the greater Sacramento area and fits my research "
              "training.",
         fit=[("warn", "Pay is below your $110k minimum."),
              ("ok", "In the greater Sacramento area, and your IU Simon CRA role is directly relevant.")]),

    # ------------------------------------------------------------------ Locum EM search, Oct 12, 2026
    # Licensure: Iowa and Indiana held; Illinois and California in process (facts.py).
    dict(id="weatherby-locum-pa-em-iowa", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, desc=(
            "Search summary. Full posting not captured. Weatherby Healthcare, Locum Physician Assistant, Emergency "
            "Medicine, Iowa, $75–121/hr, posted Oct 2, 2026. Weatherby describes its ranges as all-inclusive "
            "estimates: hourly base plus possible overtime, call and holiday pay."),
         title="Locum Physician Assistant, Emergency Medicine (Iowa)", employer="Weatherby Healthcare",
         location="Iowa", pay="$75–121/hr", annual=None, posted="2026-10-02", source=IND,
         url="https://to.indeed.com/aagk7yl676j7",
         hook="I am looking for emergency medicine locum assignments in Iowa, where I currently practice.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me about the facilities, shift patterns and pay for current Iowa emergency medicine "
             "assignments, and what credentialing involves? My resume is attached.",
         fit=[("ok", "Emergency medicine locum in the state where you work now."),
              ("info", "$75–121/hr is an all-inclusive estimate. $100 is near the top of the usual range for a PA."),
              ("ok", "You are licensed in Iowa. Ask which facilities need extra credentialing."),
              ("warn", "Many locum EM assignments ask for 1 to 2 years of emergency experience and full "
                       "credentialing. You have about one year.")]),

    dict(id="weatherby-locum-pa-em-illinois", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, desc=(
            "Search summary. Full posting not captured. Weatherby Healthcare, Locum Physician Assistant, Emergency "
            "Medicine, Illinois, $75–121/hr, posted Sept 30, 2026. Weatherby lists Normal and Moline, IL "
            "assignments with APP shifts of 8am to 8pm and 5pm to 5am, seven days a week."),
         title="Locum Physician Assistant, Emergency Medicine (Illinois)", employer="Weatherby Healthcare",
         location="Illinois (Normal, Moline)", pay="$75–121/hr", annual=None, posted="2026-09-30", source=IND,
         url="https://to.indeed.com/aa6wntzkf22c",
         hook="I am interested in emergency medicine locum assignments in Illinois, where I completed two of my "
              "clinical rotations.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois license application is in process.",
         ask="Could you tell me about current Illinois emergency medicine assignments, the licensure and "
             "credentialing timeline, and the pay range? My resume is attached.",
         fit=[("gap", "Your Illinois PA license is in process. Credentialing cannot finish until it is issued; ask about the timeline."),
              ("info", "$75–121/hr is an all-inclusive estimate. $100 is near the top of the usual range."),
              ("ok", "Emergency medicine, in a state where you trained (primary care rotation, Palos Heights)."),
              ("warn", "Many locum EM assignments ask for 1 to 2 years of emergency experience. You have about one.")]),

    dict(id="weatherby-locum-pa-em-indiana", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, desc=(
            "Search summary from the web, undated. Weatherby Healthcare, Locum PA, Emergency Medicine, Marion, "
            "Indiana, $75–95/hr, a 13-week assignment with day and night shifts. A separate Weatherby Indiana PRN "
            "posting lists $75–121/hr with 5 to 10 shifts a month."),
         title="Locum PA, Emergency Medicine (Marion, Indiana)", employer="Weatherby Healthcare",
         location="Marion, IN", pay="$75–95/hr", annual=None, posted="", source="Weatherby careers page (via web search)",
         url="https://weatherbyhealthcare.com/job/job-3167689",
         hook="I am interested in emergency medicine locum assignments in Indiana, where I studied for my "
              "bachelor's degree.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this Marion assignment is still open, the credentialing timeline, and whether the PRN option is available? My resume is attached.",
         fit=[("warn", "The posting has no date. Confirm it is still open."),
              ("gap", "Pay tops out at $95/hr on the 13-week assignment, under your $100 target. The PRN posting "
                      "reaches $121."),
              ("ok", "You are licensed in Indiana."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    dict(id="vista-locum-pa-em-rockford", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=1, desc=(
            "Search summary from the web, undated. Vista Staffing, Locum Tenens Physician Assistant, Emergency "
            "Medicine, Rockford, Illinois, $95–100/hr, a 13-week assignment with flexible scheduling and 8-hour "
            "shifts, credentialing about 60 days. Requires Illinois licensure plus BLS, ACLS and PALS. The page "
            "could not be opened from the container, so this comes from a search summary."),
         title="Locum Tenens PA, Emergency Medicine (Rockford, IL)", employer="Vista Staffing", location="Rockford, IL",
         pay="$95–100/hr", annual=None, posted="",
         source="My PA Network (via web search)",
         url="https://www.mypanetwork.com/physician-assistant-jobs/120481-locum-tenens-physician-assistant-emergency-medicine-95-100-per-hour",
         hook="A 13-week emergency medicine assignment in Rockford is the kind of locum work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois license application is in process.",
         ask="Could you tell me whether this assignment is still open, the experience requirement, and the "
             "licensure and credentialing steps? My resume is attached.",
         fit=[("ok", "$95–100/hr reaches your $100 target at the top of the range."),
              ("warn", "The listing has no date. Confirm it is still open."),
              ("gap", "Needs an Illinois PA license, which is in process. Credentialing takes about 60 days and cannot finish until it is issued."),
              ("ok", "Requires BLS, ACLS and PALS, which you hold."),
              ("info", "8-hour shifts with flexible scheduling."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    dict(id="prime-staffing-locum-np-em-marion", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=3, desc=(
            "Search summary. Full posting not captured. Locum Tenens Nurse Practitioner, Emergency Medicine, "
            "Marion, Indiana, $112/hr, contractor, on site, from Prime Staffing. Seen on ZipRecruiter 4 days "
            "before the search. The title is for a Nurse Practitioner."),
         title="Locum Tenens NP, Emergency Medicine ($112/hr)", employer="Prime Staffing", location="Marion, IN",
         pay="$112/hr", annual=None, posted="2026-10-08", source=ZR,
         url="https://www.ziprecruiter.com/job-redirect?match_token=Cp8BChZvMUM5UEtmZVhMUVdTSElhVC1oZDhREiQwMWExMmU1OC0wOWEwLTdjMWYtYjc3Ni0xNjQ4NjkxNzAzOGYaW0FBRy1kVXBzZU5oUk80ZGtvUEYwU2FPTmJQT2tMSlNVTHhpYmliRzBJQXM5bEFKQXIycDRCMTRuSkNXb3VQZkJVcFlJVEJHLWkxTGtLbFc0dW5Wa0ZYbTRxOWsgya0FEAEYya0F&tsid=100000502",
         hook="I am interested in your emergency medicine locum assignment in Marion and would like to ask whether "
              "physician assistants are considered.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether PAs are eligible for this role, the credentialing steps, and the shift schedule? My resume is attached.",
         fit=[("gap", "Listed for Nurse Practitioners. Ask whether PAs are considered before spending time on it."),
              ("ok", "$112/hr is above your $100 target."),
              ("ok", "You are licensed in Indiana."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    dict(id="weatherby-locum-pa-em-california-la", group=G_LOCUM, kind="inquiry", track="locum", desc=(
            "Search summary from the web, undated. Locum Tenens Physician Assistant, Emergency Medicine, Los "
            "Angeles area, California, $75–110/hr, from Weatherby Healthcare via a job aggregator."),
         title="Locum Tenens PA, Emergency Medicine (Los Angeles area)", employer="Weatherby Healthcare",
         location="Los Angeles area, CA", pay="$75–110/hr", annual=None, posted="",
         source="Job aggregator (via web search)", url="https://talents.vaia.com/?p=1188415",
         hook="I am looking for emergency medicine locum assignments in California once my license is issued.",
         fit=[LIC, ("warn", "The listing has no date. Confirm it is still open."),
              ("warn", "Los Angeles is about 6 hours from Sacramento. Travel and housing may be covered; ask."),
              ("info", "$110/hr is the top of the range, above your $100 target."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    # ------------------------------------------------------------------ Locum agencies beyond Weatherby, Oct 12, 2026
    # Staffing agency sites are blocked from the container network, so these come from search summaries only.
    dict(id="vista-locum-pa-em-galesburg", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=1, desc=(
            "Search summary from the web, undated. Vista Staffing, Locum Tenens Physician Assistant, Emergency "
            "Medicine, Galesburg, Illinois, $105/hr, a 13-week assignment focused on weekends. Requires an active, "
            "unrestricted Illinois PA license and emergency or acute care experience. This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="Locum Tenens PA, Emergency Medicine (Galesburg, IL, weekends)", employer="Vista Staffing",
         location="Galesburg, IL", pay="$105/hr", annual=None, posted="", source="My PA Network (via web search)",
         url="https://www.mypanetwork.com/physician-assistant-jobs/123031-locum-tenens-physician-assistant-emergency-medicine-105-per-hour",
         hook="A weekend-focused, 13-week emergency medicine assignment in Galesburg is the kind of locum work I am "
              "looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois license application is in process.",
         ask="Could you tell me whether this assignment is still open, how much emergency experience is required, "
             "and the Illinois licensure and credentialing steps? My resume is attached.",
         fit=[("ok", "$105/hr is above your $100 target. One of the few postings that is."),
              ("gap", "Requires an active, unrestricted Illinois PA license. Yours is in process, so you cannot start until it is issued. It also asks for emergency or acute care experience, and you have about one year."),
              ("warn", "Weekend-focused. Confirm the start date and credentialing time (Vista's Rockford listing "
                       "says about 60 days)."),
              ("warn", "The listing has no date. Confirm it is still open.")]),

    dict(id="barton-locum-pa-em-midwest", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary. Barton Associates places PAs in Iowa, Indiana and Illinois. I found no current "
            "emergency medicine PA listing in those states, only physician emergency roles and an Indiana urgent "
            "care PA assignment (78 days from Dec 4, 2026). Barton says it handles licensing at no cost for PAs "
            "who already hold a license in another state. This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="Locum PA, Emergency Medicine (Iowa, Indiana, Illinois)", employer="Barton Associates",
         location="Iowa, Indiana, Illinois", pay="Not listed", annual=None, posted="", source="Barton Associates (via web search)",
         url="https://www.bartonassociates.com/physician-assistant-pa-jobs-in-illinois/",
         hook="Barton's offer to handle licensing for PAs who are licensed in another state would let me take "
              "emergency medicine assignments across the Midwest.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois and California license applications are in process.",
         ask="Could you tell me which emergency medicine PA assignments are open or coming up in Iowa, Indiana and "
             "Illinois, and how your licensing help works? My resume is attached.",
         fit=[("ok", "Barton says it handles licensing at no cost for PAs licensed in another state. You hold Iowa and Indiana, so that help applies to Illinois and California."),
              ("warn", "No current EM PA listing found in these three states. This is an inquiry, not an application."),
              ("info", "Barton's California EM PA assignments are listed separately (Barton, California).")]),

    dict(id="comphealth-locum-pa-em-iowa", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. CompHealth, Physician Assistant, Emergency Medicine, Iowa, per diem, with "
            "shifts of 6am to 6pm, 6pm to 6am or noon to midnight. Requires ATLS, PALS, ACLS and BLS. Pay not "
            "shown on this posting. A separate CompHealth listing for Vinton, Iowa (rural critical access ED, 12-hour shifts, 7am to 7pm or 7pm to 7am) shows $75 to $110/hr. This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="Locum PA, Emergency Medicine (Iowa, per diem)", employer="CompHealth", location="Iowa",
         pay="Not listed", annual=None, posted="", source="CompHealth (via web search)",
         url="https://locumtenens.comphealth.com/job/job-3255998",
         hook="CompHealth's per diem emergency shifts in Iowa would let me work flexibly around my current "
              "schedule.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this per diem role is still open, the pay, and the credentialing steps? My "
             "resume is attached.",
         fit=[("ok", "Per diem with flexible shifts, in the state where you work now."),
              ('ok', 'Requires ATLS, PALS, ACLS and BLS. You hold all four.'),
              ("info", "Pay is not shown on this posting. A Vinton, Iowa CompHealth ED listing shows $75–110/hr, 12-hour shifts."),
              ("warn", "The listing has no date. Confirm it is still open."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    dict(id="comphealth-locum-pa-em-oroville", group=G_LOCUM, kind="inquiry", track="locum", rank=2, desc=(
            "Search summary, undated. CompHealth, locum PA, Emergency Medicine, Oroville, California, per diem, "
            "as needed, 7pm to 7am shifts in a hospital, with 15 to 25 patients per 12-hour shift. Pay not shown. "
            "The link goes to CompHealth's PA emergency medicine list, not the individual posting. This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="Locum PA, Emergency Medicine (Oroville, CA, per diem nights)", employer="CompHealth",
         location="Oroville, CA", pay="Not listed", annual=None, posted="", source="CompHealth (via web search)",
         url="https://comphealth.com/jobs/physician-assistant/physician-assistant-emergency-medicine",
         hook="An emergency department shift with 15 to 25 patients over 12 hours matches the volume I see now.",
         fit=[LIC, ("ok", "15 to 25 patients per 12-hour shift matches your current ED volume."),
              ("warn", "Night shifts (7pm to 7am). Oroville is about 70 miles north of Sacramento."),
              ("warn", "Pay is not shown, and the listing has no date. Confirm both."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    dict(id="jackson-coker-locum-pa-em-iowa", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary. Jackson and Coker, Emergency Medicine PA, Iowa locum: 12-hour shifts, days, nights or "
            "swings, about 37,000 ED visits a year. The posting I found covered April to May 2026, which has "
            "passed, so treat this as an inquiry about similar fall and winter assignments. This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="Locum PA, Emergency Medicine (Iowa)", employer="Jackson and Coker", location="Iowa",
         pay="Not listed", annual=None, posted="", source="Jackson and Coker (via web search)",
         url="https://jobs.jacksoncoker.com/emergency-medicine-pa-jobs/iowa/job-112912",
         hook="Jackson and Coker's Iowa emergency department assignments, with 12-hour day, night or swing shifts, "
              "are the kind of locum work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me about Iowa emergency medicine PA assignments open this fall and winter, the pay, and "
             "what credentialing involves? My resume is attached.",
         fit=[("gap", "The posting I found covered April to May 2026 and has passed. Ask about current assignments."),
              ("info", "12-hour shifts; days, nights or swings. About 37,000 ED visits a year at that site."),
              ("ok", "You are licensed in Iowa. Ask which facilities need extra credentialing."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    dict(id="docs-who-care-pa-np-em", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary. Docs Who Care, PA/NP for emergency medicine, clinic or hospitalist opportunities at "
            "rural hospitals, with full-time, part-time, contract and locum tenens options: ED-only shifts, mixed ED "
            "and inpatient, clinic plus ED, and urgent care days. Pay reported at $80 to $115/hr depending on "
            "location, volumes and scope. One listing is for Kansas; another covers several Iowa regions (undated). "
            "This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="PA/NP, Emergency Medicine, rural hospitals (locum and contract)", employer="Docs Who Care",
         location="Iowa regions and Kansas; ask about Indiana, Illinois, California", pay="$80–115/hr (reported)",
         annual=None, posted="", source="My PA Network (via web search)",
         url="https://www.mypanetwork.com/physician-assistant-jobs/145637-pa-np-for-emergency-medicine-clinic-or-hospitalist-opportunities",
         hook="Docs Who Care's rural hospital emergency and urgent care shifts, with flexibility and independent "
              "practice, fit the locum emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois and California license applications are in process.",
         ask="Could you tell me whether you place PAs for emergency medicine locum or contract work in Iowa, "
             "Indiana, Illinois or California, and the pay and credentialing steps? My resume is attached.",
         fit=[("ok", "A Docs Who Care listing covers several Iowa regions, mostly ED and inpatient work, at $80–115/hr. Another is for Kansas."),
              ("warn", "Both listings are undated. Ask about current Iowa openings, and Indiana, Illinois and California."),
              ("info", "Reported $80–115/hr, with the top end near your $100 target."),
              ("info", "Mixes ED-only, inpatient, clinic and urgent care shifts. Ask for ED-only if that is what you "
                       "want."),
              ("warn", "Independent practice at rural hospitals is a lot for about one year of experience. Ask about "
                       "supervision and backup."),
              ('warn', 'Many locum EM assignments ask for 1 to 2 years of emergency experience and full credentialing. You have about one year.')]),

    # ------------------------------------------------------------------ Iowa and Indiana focus (licensed there), Oct 12, 2026
    dict(id="nkc-prn-er-app-iowa", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=0, desc=(
            "Search summary, undated. PRN Emergency Room Advanced Practice Provider (NP/PA) at a critical access "
            "hospital just outside Des Moines, Iowa, $100/hr. Single-provider ER coverage with some inpatient "
            "rounding, in 24-hour shifts scheduled sporadically through the month. Requires an active Iowa "
            "license; emergency medicine experience preferred. This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="PRN Emergency Room APP (NP/PA), critical access hospital", employer="NKC LLC",
         location="Near Des Moines, IA", pay="$100/hr", annual=None, posted="", source="NKC LLC careers page (via web search)",
         url="https://nkcllc.catsone.com/careers/101249/jobs/16824583-PRN-Emergency-Room-Advanced-Practice-Provider-NPPA",
         hook="A PRN emergency room role at a critical access hospital near Des Moines, with shifts scheduled "
              "through the month, fits the flexible emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the shift length, and how single-provider coverage "
             "is supported with physician backup? My resume is attached.",
         fit=[("ok", "$100/hr meets your target, in a state where you are licensed."),
              ("ok", "Requires an active Iowa license, which you hold. EM experience is preferred and you have it."),
              ("warn", "Single-provider ER coverage in 24-hour shifts is a lot of autonomy with about one year of "
                       "experience. Ask about physician backup and transfer support."),
              ("warn", "The listing has no date. Confirm it is still open."),
              ("info", "Near Des Moines, about two hours from Waterloo.")]),

    dict(id="locumtenens-com-er-app-iowa-100", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. LocumTenens.com, locum ER Advanced Practice Provider in Iowa, $100/hr, solo "
            "ED coverage, shift length to be confirmed, recent ER experience required. The posting appears under "
            "the nurse practitioner category and on several mirror domains. This page could not be opened from the container, so the details come from a search summary. Confirm them with the agency."),
         title="Locum ER APP, Iowa (solo ED coverage)", employer="LocumTenens.com", location="Iowa",
         pay="$100/hr", annual=None, posted="", source="LocumTenens.com (via web search)",
         url="https://content.locumtenens.com/emergency-medicine-jobs/nurse-practitioner/iowa/job-1340141",
         hook="A locum ER assignment in Iowa at $100/hr is the kind of emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether PAs are eligible for this assignment, the shift schedule, and how solo "
             "coverage is supported? My resume is attached.",
         fit=[("ok", "$100/hr meets your target, in a state where you are licensed."),
              ("warn", "The posting sits under nurse practitioner on LocumTenens.com. It says APP, so confirm PAs are "
                       "eligible."),
              ("warn", "Solo ED coverage and recent ER experience are required. You have about one year."),
              ("warn", "Shifts are to be confirmed, and the listing has no date.")]),

    # ------------------------------------------------------------------ Friday search, Oct 16, 2026
    dict(id="kaiser-pa1-ob-gyn-sacramento", group=G_SPEC, kind="pa", track="wh", desc="", posting=KAISER_TEXT,
         title="Physician Assistant I, OB/GYN (32 hours, part-time)", employer="Kaiser Permanente",
         location="Sacramento, CA (Point West)", pay="$99.92–103.93/hr", annual=172936, posted="2026-10-14", source=IND,
         url="https://to.indeed.com/aa6nljn9sdnt",
         hook="Kaiser's Physician Assistant I role in Sacramento OB/GYN, a team-based outpatient women's health practice "
              "that requires no prior experience, is a good place to start in a specialty I want to learn.",
         gap="I have not practiced in OB/GYN beyond my women's health rotation and the first trimester bleeding I manage in the "
             "ED, and I would expect to be trained in the specialty.",
         fit=[("gap", "California PA license is required at hire. Yours is expected January 2027, so ask whether the role "
                      "can wait or whether they will hire after it is issued."),
              ("ok", "No experience required: graduate of an ARC-PA program by the start date. This is the entry level, "
                     "unlike the PA II posting that needs 3 years."),
              ("ok", "Requires NCCPA certificate, BLS and an NPI at hire. You have all three."),
              ("ok", "32 hours, Mon, Wed, Thu, Fri, 8:30 to 5, day shift. At 32 hours the pay is about $166–173k a year."),
              ("warn", "Women's health is a change from emergency medicine. You have a women's health rotation and 2 "
                       "first trimester bleeding cases in the ED."),
              ("info", "Travel 20% of the time. Also posted for Roseville OB/GYN at the same pay.")]),

    dict(id="kaiser-pa1-ob-gyn-roseville", group=G_SPEC, kind="pa", track="wh", desc=(
            "Search summary. Kaiser Permanente, Physician Assistant I, Roseville OB/GYN, 32 hours, part-time, "
            "$99.92–103.93/hr, posted Oct 14, 2026. It is the sister posting to the Sacramento OB/GYN role "
            "(same title, hours and pay), so the Sacramento posting text is the best guide. Confirm the Roseville "
            "posting matches."),
         title="Physician Assistant I, OB/GYN, Roseville (32 hours, part-time)", employer="Kaiser Permanente",
         location="Roseville, CA", pay="$99.92–103.93/hr", annual=172936, posted="2026-10-14", source=IND,
         url="https://to.indeed.com/aaxnslnwqrzl",
         hook="Kaiser's Physician Assistant I role in Roseville OB/GYN, a team-based outpatient women's health practice, "
              "is a good place to start in a specialty I want to learn.",
         gap="I have not practiced in OB/GYN beyond my women's health rotation and the first trimester bleeding I manage in the "
             "ED, and I would expect to be trained in the specialty.",
         fit=[("gap", "California PA license is required at hire on the Sacramento posting, and this one is likely the "
                      "same. Yours is expected January 2027."),
              ("ok", "The Sacramento posting needs no experience. Confirm the Roseville one matches."),
              ("ok", "At 32 hours the pay is about $166–173k a year."),
              ("info", "Roseville is closer to the Folsom and Placer County side of the Sacramento area.")]),

    dict(id="community-behavioral-primary-care-woodland", group=G_PRIM, kind="pa", track="primary", desc="",
         posting=CBH_TEXT, title="Primary Care Physician Assistant", employer="Community Behavioral Health",
         location="Woodland, CA", pay="$150–200k/yr", annual=200000, posted="2026-10-07", source=IND,
         url="https://to.indeed.com/aazdbntkv4xw",
         hook="A fast-paced primary care role that values emergency room exposure fits my family medicine, internal "
              "medicine and ED experience.",
         fit=[LIC, ("ok", "Primary care experience is preferred (1 year), not required. You have family medicine, "
                          "internal medicine and primary care rotations, and ED experience the posting values."),
              ("ok", "Pay is well above your minimum."),
              ("warn", "The duty list is long and generic (botulinum toxin, ventilator and dialysis, research, telehealth). "
                       "Ask what the day to day looks like."),
              ("info", "Woodland is about 20 miles from Sacramento. Same employer as the behavioral health PA-C role.")]),

    dict(id="halo-skin-derm-folsom", group=G_SPEC, kind="pa", track="derm", desc="", posting=HALO_TEXT,
         title="Physician Assistant, Medical & Surgical Dermatology", employer="Halo Skin Institute",
         location="Folsom, CA", pay="$150–500k/yr (productivity)", annual=500000, posted="2026-09-18", source=IND,
         url="https://to.indeed.com/aasylb9hnxwv",
         hook="Halo's teaching environment and 4-day workweek in Folsom, with mentorship for a PA building dermatology "
              "skills, is the setting I would like to learn in.",
         gap="The posting asks for six months of dermatology experience. My dermatology exposure so far is my rotation in "
             "West Des Moines, and I would be building the rest with your mentorship.",
         fit=[("ok", "Accepts a current or eligible California license, so a pending license may be fine."),
              ("gap", "Minimum 6 months of dermatology experience. You have a dermatology rotation, not employment."),
              ("warn", "$150–500k is productivity based. Ask what a new dermatology PA typically earns."),
              ("ok", "4-day workweek, teaching environment and mentorship."),
              ("info", "Posted Sept 18, so it will be over 30 days old next week.")]),

    dict(id="northbay-ortho-trauma-pa", group=G_SPEC, kind="pa", track="surg", desc=(
            "Search summary. Full posting not captured. NorthBay Health, Physician Assistant, Ortho Trauma (HBOX), "
            "full time, day shift, $106.6–144.5k/yr, on site. ZipRecruiter lists the location as Sacramento, but "
            "NorthBay's hospitals are in Solano County, so confirm where the role is. Posted about one day before "
            "this search."),
         title="Physician Assistant, Ortho Trauma (full time, day)", employer="NorthBay Health",
         location="Solano County, CA (listed as Sacramento)", pay="$106.6–144.5k/yr", annual=144500,
         posted="2026-10-15", source=ZR,
         url=zr("Cp8BChZncl8yakpxMEJpcFNxNzRFblZVV2tREiQwMWExNDRjZC0wZmJhLTdiZDItYmIwZi1kYzViM2E0NmY4NDYaW0FBR1dlQW14Ql9YMU9KV1FlZjBveldOTFVwQVZyYWF4cThJcWxpdjloNURhS0FjVDZoNkxqa3o5WWtGcG1iVWxjaDdSX292U3BEcm9xcm1ZZzdTcGJsMnAxMWMgya0FEAEYya0F"),
         hook="An orthopedic trauma PA role at NorthBay builds on the fracture management, reductions and casting I do "
              "in the ED.",
         gap="I have not worked on an orthopedic trauma service, and I would expect to be trained in it.",
         fit=[LIC, ("ok", "Ortho trauma matches your ED fracture work: open fracture management (2), casts (3), joint "
                          "reductions, and ATLS."),
              ("warn", "The pay range starts at $106.6k, below your $110k minimum. The top is $144.5k."),
              ("warn", "ZipRecruiter lists Sacramento, but NorthBay is in Solano County (Fairfield, Vacaville). Confirm the site."),
              ("warn", "No orthopedic surgery or clinic experience on your resume.")]),

    dict(id="northbay-vacaville-primary-care-np-pa", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. NorthBay Health, Nurse Practitioner/Physician Assistant, "
            "Vacaville Primary Care, full time, days, $116.2–150.4k/yr, on site. ZipRecruiter lists the location as "
            "Sacramento. Posted the day of this search."),
         title="NP/PA, Vacaville Primary Care (full time, days)", employer="NorthBay Health",
         location="Vacaville, CA (listed as Sacramento)", pay="$116.2–150.4k/yr", annual=150400,
         posted="2026-10-16", source=ZR,
         url=zr("Cp8BChY5b2sxX29BQlVEYUc4Mk8tWlhQV0FnEiQwMWExNDRjZC0wZjVmLTc1NmEtOGQ3ZS1hNmNmZGZhZjYzOTgaW0FBSDFPbllqajN5NHRRc0lPQUhub1F2ZF9Jcndkam1ZZTVvMTV6bi1xckdHR1AwZ21rNS1nbUNHSVFreWtZQnNKRWdQQ3lYcy1nZlBWWXJUVEl2UVlvd3pQR1Egya0FEAEYya0F"),
         hook="A full-time primary care role at NorthBay's Vacaville clinic fits my family medicine, internal medicine "
              "and primary care training.",
         fit=[LIC, ("ok", "Primary care matches your family medicine, internal medicine and primary care rotations."),
              ("ok", "Pay is above your minimum."),
              ("warn", "Vacaville is about 35 miles from Sacramento.")]),

    dict(id="urgent-care-partners-brentwood-app", group=G_ED, kind="pa", track="urgent", desc=(
            "Search summary. Full posting not captured. Urgent Care Partners Inc, Advanced Practice Provider "
            "(Physician Assistant or NP), Brentwood, California, full time, on site, $150–180k/yr, with medical, "
            "dental, vision, paid time off and retirement benefits. Posted about two days before this search."),
         title="Advanced Practice Provider (PA or NP), Urgent Care", employer="Urgent Care Partners Inc",
         location="Brentwood, CA", pay="$150–180k/yr", annual=180000, posted="2026-10-14", source=ZR,
         url=zr("CpQBChZjLUZxclVkODNvcl9qcFNacDc3UlNnEiQwMWExNDRjZC0wZWUzLTc3YzItOGQ0ZS03ZDU1NGY5Y2FiNWQaUEFBRTJaYWxGU3BNd2xiUjFvUHNyTGxQLXRLNkJVYmhWcWtQYmNvMWc2cktjN0dOS19makdEVnFBLW5pTkZ3M1hIRTY5R1JzYU9IZ2JkVjYzIMmtBRABGMmtBQ%3D%3D"),
         hook="An urgent care role for PAs and NPs suits the pace and breadth of my emergency department experience.",
         fit=[LIC, ("ok", "Urgent care fits your ED experience, and the pay is well above your minimum."),
              ("warn", "Brentwood is in eastern Contra Costa County, about 65 miles from Sacramento.")]),

    dict(id="ucdavis-hospital-medicine-pa", group=G_SPEC, kind="pa", track="ed", desc=(
            "Search summary. Full posting not captured. UC Davis Health, Hospital Medicine Physician Assistant "
            "(Physician Assistant), Sacramento, full time, on site, $177.3–233.9k/yr, with medical, dental, vision, "
            "paid time off, life insurance and retirement. Posted about four days before this search."),
         title="Hospital Medicine Physician Assistant", employer="UC Davis Health", location="Sacramento, CA",
         pay="$177.3–233.9k/yr", annual=233940, posted="2026-10-12", source=ZR,
         url=zr("CpQBChZfN1M1RDdPaURSRFNoTHlaVTJ6UWlBEiQwMWExNDRjZC0wZWUzLTc3YmQtYTNmZS0wNDRiNmNhNjY0NGQaUEFBRXp2TGtkSEFaOXZrT0VTNTkyb2d3UVg0aTZoMlU0cGVIVVN3MGlRVHV2Q2IzbUtKdlBaLTF5VEJXbWJhS1hBRER1RDY5MzBSWVVwb2Y5IMmtBRABGMmtBQ%3D%3D"),
         hook="UC Davis Health's hospital medicine team in Sacramento would use the acute and undifferentiated "
              "presentations I manage in the ED and my two internal medicine rotations.",
         gap="I have not worked as an inpatient hospitalist PA, and I would expect to be trained in inpatient "
             "management.",
         fit=[LIC, ("ok", "Local, and the pay is far above your minimum."),
              ("ok", "Acute care and internal medicine (2 rotations) match, and ED cardiac, respiratory and neurological "
                     "cases carry over."),
              ("warn", "No inpatient or hospital medicine employment on your resume. Posting details were not captured.")]),

    dict(id="planned-parenthood-np-pa-sacramento", group=G_PRIM, kind="pa", track="wh", desc=(
            "Search summary. Full posting not captured. Planned Parenthood Mar Monte, Nurse Practitioner or Physician "
            "Assistant (NP/PA/CNM/WHNP), B Street, Sacramento, full time, on site, $132–140k/yr, with the title noting "
            "that new graduates are welcome. Posted about four days before this search."),
         title="NP/PA/CNM/WHNP (B Street, new grads welcome)", employer="Planned Parenthood Mar Monte",
         location="Sacramento, CA", pay="$132–140k/yr", annual=140000, posted="2026-10-12", source=ZR,
         url=zr("CpQBChZLR2dqNGxJY1dOcDVtQ2pNbGpqdWpBEiQwMWExNDRjZC0wZjVmLTc1NjQtOTZlMi05MTk5MmMxZWU4ZTAaUEFBRU5NYmk4RGpBLW43RGxDUjFDTmhTRl9jTGpjdnVNSVd0WHpvZDhOUEotX0tIRDMxZDl4Vlh0ZVd1Wnh2bF9FSWwtVnBsWDBoOTVmUXJjIMmtBRABGMmtBQ%3D%3D"),
         hook="A reproductive health role in Sacramento that welcomes new graduates is a good fit for my women's health "
              "rotation and my family medicine training.",
         gap="I have not practiced in reproductive health beyond my rotation and the related cases I manage in the ED, "
             "and I would expect to be trained in the clinic's protocols.",
         fit=[LIC, ("ok", "The title says new graduates are welcome, so about one year of experience is not a barrier."),
              ("ok", "Local to Sacramento, and the pay is well above your minimum."),
              ("ok", "Women's health and family medicine rotations apply."),
              ("warn", "Posting details were not captured. Read the full listing for scope, schedule and procedures.")]),

    dict(id="caredesk-crc-sacramento", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. CareDesk, Clinical Research Coordinator, Sacramento, full "
            "time, $20–30/hr, posted Oct 13, 2026."),
         title="Clinical Research Coordinator", employer="CareDesk", location="Sacramento, CA",
         pay="$20–30/hr", annual=62400, posted="2026-10-13", source=IND,
         url="https://to.indeed.com/aalx6jhskgc2",
         hook="A coordinator role in Sacramento would let me use my breast and gynecologic oncology trial experience "
              "while I complete licensure.",
         fit=[("warn", "Pay is far below a PA salary. Only a fallback or side option."),
              ("ok", "Your IU Simon CRA role (managing breast and gynecologic oncology trials, sponsor updates, record "
                     "keeping) matches coordinator duties.")]),

    dict(id="actalent-contract-cra-remote", group=G_RES, kind="research", track="cra", relocate=False, desc=(
            "Search summary. Full posting not captured. Actalent, Contract Clinical Research Associate, remote "
            "(listed under San Diego), contractor, $140–190k/yr with medical, dental, vision and retirement. "
            "Posted about three days before this search."),
         title="Contract Clinical Research Associate (remote)", employer="Actalent", location="Remote (San Diego listed)",
         pay="$140–190k/yr", annual=190000, posted="2026-10-13", source=ZR,
         url=zr("Cp8BChYzWFlvVzFJa0dHZGdBcF9vdWliaDh3EiQwMWExNDRjZC0wZWViLTdjMjItOGQ3Yy1lNjY3YzQxMzFlY2EaW0FBRVhKaGJBSlF0cFFqcUptOTIzR2ZCbFk4ZEF3cm1PZDdtSU53QVVMdVBpdVQzaFhfSDlzbzBTX0c5d0hxUlFRbkhmYVdkY2IzYjkxVWhOWHpWV2NLeFkzNk0gya0FEAEYya0F"),
         hook="A remote contract CRA role would let me return to clinical research with a clinician's perspective.",
         gap="I do not know the experience this role requires. My CRA experience is from 2022 to 2023 at the IU Simon "
             "Comprehensive Cancer Center, and I would welcome a conversation about how it compares.",
         fit=[("warn", "Requirements were not captured. A contract CRA role is likely to want monitoring experience, "
                       "which your IU Simon role does not show."),
              ("warn", "CCRA is expired and recertification is in process; the letter says so."),
              ("ok", "Remote, and the pay is above your minimum.")]),

    dict(id="comphealth-locum-pa-em-waterloo", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary. Full posting not captured. CompHealth, Locum Tenens PA, Emergency Medicine, Waterloo, "
            "Iowa, on site. ZipRecruiter shows an annualized $247–394.5k and no hourly rate. Posted about two days "
            "before this search. " + NOTOPEN_TEXT),
         title="Locum Tenens PA, Emergency Medicine (Waterloo, IA)", employer="CompHealth", location="Waterloo, IA",
         pay="Hourly not shown", annual=None, posted="2026-10-14", source=ZR,
         url=zr("Cp8BChZrOXVkdGVEUUlvaDloME01QXFxd19nEiQwMWExNDRjZC0wZjQ0LTdhNjctODgwYi0wZTAwN2RmYTQzODgaW0FBSHJkelhMakdMMFZtY2FCS0VCYVBCX0xac2FIb0FzWk81ci12RUFid0Q1QktKYkZyQ1NYcURqSFJzWkc2a2hDRjhWbkJWWTloTmlWbzczT2ZlS3dpM2tpaG8gya0FEAEYya0F"),
         hook="A locum emergency medicine assignment in Waterloo, Iowa is a direct continuation of the work I do now.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me the hourly rate, the facility and shift schedule, and the credentialing steps? My "
             "resume is attached.",
         fit=[("ok", "Iowa locum PA role in emergency medicine, where you are licensed."),
              ("warn", "Waterloo is where you work now. Check whether this is your own employer's ED and whether your "
                       "contract allows outside locum work."),
              ("warn", "ZipRecruiter shows an annualized $247–394.5k and no hourly rate. Ask for the hourly PA rate. "
                       "Other CompHealth Iowa PA EM postings show $75–110/hr."),
              COMMON]),

    dict(id="jackson-coker-locum-np-em-waterloo", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=3, desc=(
            "Search summary. Full posting not captured. Jackson and Coker, Nurse Practitioner, Emergency Medicine, "
            "Waterloo, Iowa, on site. ZipRecruiter shows an annualized $119.5–394.5k. Posted the day of this "
            "search. The title is for a Nurse Practitioner. " + NOTOPEN_TEXT),
         title="Locum Nurse Practitioner, Emergency Medicine (Waterloo, IA)", employer="Jackson and Coker",
         location="Waterloo, IA", pay="Hourly not shown", annual=None, posted="2026-10-16", source=ZR,
         url=zr("Cp8BChZENVZ3NmV5NWRHOTg0WUY1UUc5TzFBEiQwMWExNDRjZC0wZjQ0LTdhN2EtYjExNC1iYTgxYWY3MmEzOTkaW0FBSDBnSVE0S2dUeEgyX1NyelZmVTA4dmdaOVZoaVQ1bHJSNVpNaVpZZ1c0UXpFYW9TbVVNS3dnUnZqZWZVQWdtekJRMHVpY3RfSVZOTWlWQ0RNcHFLdEJnRFkgya0FEAEYya0F"),
         hook="I am interested in emergency medicine locum assignments in Waterloo, Iowa and would like to ask whether "
              "physician assistants are considered.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether PAs are eligible for this assignment, the hourly rate, and the credentialing "
             "steps? My resume is attached.",
         fit=[("gap", "Listed for Nurse Practitioners. Ask whether PAs are considered."),
              ("warn", "Waterloo is where you work now. Check whether this is your own employer's ED and whether your "
                       "contract allows outside locum work."),
              ("ok", "Iowa, where you are licensed.")]),

    dict(id="decatur-county-prn-ed-greensburg", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. Decatur County Memorial Hospital, Greensburg, Indiana: PRN emergency medicine "
            "advanced practice clinician (PA or NP) in an 11-bed ED, with 24-hour physician coverage and 12 hours of "
            "advanced practice coverage, no overnights. Pay not listed (bonus negotiable). " + NOTOPEN_TEXT),
         title="PRN Emergency Medicine Advanced Practice Clinician (PA or NP)", employer="Decatur County Memorial Hospital",
         location="Greensburg, IN", pay="Not listed", annual=None, posted="", source="PracticeMatch (via web search)",
         url="https://www.practicematch.com/physicians/job-details.cfm/1031516",
         hook="A PRN emergency department role in Greensburg, with physician coverage around the clock and no overnights, "
              "is the kind of Indiana emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the PRN schedule, and the pay? My resume is attached.",
         fit=[("ok", "Indiana PRN emergency role, where you are licensed."),
              ("ok", "24-hour physician coverage and no overnights make this a supported setting for about one year of "
                     "experience."),
              ("warn", "Pay is not listed. Ask whether it reaches $100/hr."),
              ("warn", "The listing has no date. Confirm it is still open."),
              ("info", "Greensburg is in southeast Indiana, a long drive from Waterloo, Iowa.")]),

    dict(id="terre-haute-regional-prn-ed-app", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. Terre Haute Regional Hospital, Indiana (278 beds): PRN emergency medicine "
            "advanced practice provider with flexible shifts, with 1 or more years of emergency APP experience "
            "preferred. Pay not listed. The link is the PracticeMatch posting whose title matches. " + NOTOPEN_TEXT),
         title="PRN Experienced Emergency Medicine APP", employer="Terre Haute Regional Hospital",
         location="Terre Haute, IN", pay="Not listed", annual=None, posted="", source="PracticeMatch (via web search)",
         url="https://www.practicematch.com/physicians/job-details.cfm/955288",
         hook="A PRN emergency department role with flexible shifts at Terre Haute Regional is the kind of Indiana "
              "emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, how much emergency APP experience is expected, and "
             "the pay? My resume is attached.",
         fit=[("ok", "Indiana PRN emergency role, where you are licensed."),
              ("warn", "1 or more years of emergency APP experience is preferred. You have about one year."),
              ("warn", "Pay is not listed, and the posting has no date. Confirm both."),
              ("info", "Terre Haute is in western Indiana, a long drive from Waterloo, Iowa.")]),

    dict(id="comphealth-locum-pa-uc-fm-em-downers-grove", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=3, desc=(
            "Search summary. Full posting not captured. CompHealth, Locum Tenens Urgent Care, Family Medicine or "
            "Emergency Medicine Physician Assistant, Downers Grove, Illinois, temporary, on site, annualized "
            "$150–190k (about $72–91/hr). Posted about two days before this search. " + NOTOPEN_TEXT),
         title="Locum PA, Urgent Care / Family Medicine / EM (Downers Grove, IL)", employer="CompHealth",
         location="Downers Grove, IL", pay="$150–190k/yr annualized", annual=None, posted="2026-10-14", source=ZR,
         url=zr("Cp8BChZJUnV4ajRCUnZQSVRBVS0zdkVLSnZnEiQwMWExNDRjZC0wZjY2LTc5NzgtYTQ0NS0zNmRkY2RmNjZjY2QaW0FBSElpSUFIUjJUTjNSZVNlWVJuLXRQY2o1LVBuWFRZbjR1czZNaXVJUC1GTUI2cmVIUXA4QjBrODJ6NkxSNmZNRUxMNE5zT2cxTWczMkJNTm5qS1RwblNoU1Egya0FEAEYya0F"),
         hook="A locum assignment that spans urgent care, family medicine and emergency medicine in the Chicago area "
              "matches the breadth of my training.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois license application is in process.",
         ask="Could you tell me the hourly rate, the schedule, and the Illinois licensure and credentialing steps? My "
             "resume is attached.",
         fit=[("gap", "Your Illinois license is in process. Credentialing cannot finish until it is issued."),
              ("warn", "The annualized $150–190k works out to about $72–91/hr, under your $100 target."),
              ("info", "Mixed urgent care, family medicine and EM, not a pure EM assignment.")]),

    # ------------------------------------------------------------------ Monthly search, Nov 1, 2026
    dict(id="new-solutions-pa-primary-care-woodland", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. New Solutions, Inc, Physician Assistant, Primary Care, "
            "Woodland, California, full time, on site, with medical, dental, vision, paid time off, life insurance "
            "and retirement. Indeed shows $170–190k a year (posted Oct 29, 2026); ZipRecruiter shows $100.8–136.6k "
            "for what looks like the same listing."),
         title="Physician Assistant, Primary Care", employer="New Solutions, Inc", location="Woodland, CA",
         pay="$170–190k/yr (Indeed); $100.8–136.6k/yr (ZipRecruiter)", annual=190000, posted="2026-10-29", source=IND,
         url="https://to.indeed.com/aac4cszrjys7",
         hook="A full-time primary care PA role in Woodland, in the Sacramento area, builds on my family medicine, "
              "internal medicine and primary care rotations.",
         gap="I have not worked as a PA in an outpatient primary care clinic, and I would expect to be trained in the "
             "clinic's workflow.",
         fit=[LIC, ("warn", "The two job boards show very different pay. Indeed says $170–190k and ZipRecruiter says "
                            "$100.8–136.6k. Ask which is right before you apply."),
              ("ok", "Woodland is in Yolo County next to Sacramento, and primary care matches your family medicine, "
                     "internal medicine and primary care rotations."),
              ("info", "Several recruiters (MJR Recruiting, Genie Matthews and Associates, USA Staffing Network, Client "
                       "Growth Resources) list Woodland PA roles at $145–190k that may be this same job."),
              ("warn", "Posting details were not captured. Read the full listing for scope and schedule.")]),

    dict(id="welbehealth-primary-care-np-pa-sacramento", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Welbehealth, Primary Care Provider, Nurse Practitioner / "
            "Physician Assistant, Sacramento, California, full time, on site, $150–190k a year, with medical, vision, "
            "dental, paid time off and retirement. Posted about nine days before this search."),
         title="Primary Care Provider, Nurse Practitioner / Physician Assistant", employer="Welbehealth",
         location="Sacramento, CA", pay="$150–190k/yr", annual=190216, posted="2026-10-23", source=ZR,
         url=zr("Cp8BChZZREM0a0pTbWhZcFUtWFFCa0piOUtnEiQwMWExOTc2OS0xOGMwLTczMjAtODRmMi0yZjJiNDI2ZGQ2ZDYaW0FBRU4yTE9zZE9vOU5HblBSRUJLX2NVdnF3bEZJQ1huZ2NVMHdORjgzeWlmR01ZT2tBc1NRLXlBaEgxcXF2ZnJBOVJRVFRmajZuSHNyQ0JQQ2VmRWg2S0dRNzggya0FEAEYya0F"),
         hook="A full-time primary care role in Sacramento that is open to physician assistants would build on my "
              "primary care, family medicine and internal medicine rotations.",
         gap="I have not worked as a PA in an outpatient primary care clinic, and I would expect to be trained in the "
             "clinic's workflow.",
         fit=[LIC, ("ok", "Local to Sacramento, and the pay is well above your minimum."),
              ("ok", "Primary care, family medicine and internal medicine rotations apply."),
              ("warn", "Posting details were not captured. Read the full listing for patient population, visit "
                       "volume and schedule.")]),

    dict(id="community-behavioral-derm-pa-woodland", group=G_SPEC, kind="pa", track="derm", desc=(
            "Search summary. Full posting not captured. Community Behavioral Health, Dermatology Physician Assistant, "
            "Woodland, California, full time, $150–250k a year. Posted Oct 7, 2026."),
         title="Dermatology Physician Assistant", employer="Community Behavioral Health", location="Woodland, CA",
         pay="$150–250k/yr", annual=250000, posted="2026-10-07", source=IND,
         url="https://to.indeed.com/aadyf8xtx7z2",
         hook="A dermatology PA role in Woodland, in the Sacramento area, would let me build on my dermatology "
              "rotation.",
         gap="My dermatology experience is one clinical rotation in West Des Moines, and I would expect to be trained "
             "in the practice's procedures.",
         fit=[LIC, ("gap", "Your dermatology experience is one rotation. Many dermatology PA roles ask for prior "
                           "dermatology work, and this posting's requirements were not captured."),
              ("ok", "Woodland is in Yolo County next to Sacramento, and the pay is well above your minimum."),
              ("info", "Same employer as the Primary Care PA role in Woodland already on this page.")]),

    dict(id="objectivehealth-crc1-folsom", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. ObjectiveHealth, Clinical Research Coordinator I, Folsom, "
            "California, full time, on site. Indeed shows $55.1–78.2k a year and ZipRecruiter shows $52–69k. Posted "
            "Oct 30, 2026."),
         title="Clinical Research Coordinator I", employer="ObjectiveHealth", location="Folsom, CA",
         pay="$55–78k/yr", annual=78153, posted="2026-10-30", source=IND,
         url="https://to.indeed.com/aafykkbqwvhs",
         hook="An entry-level coordinator role in Folsom would let me use my breast and gynecologic oncology trial "
              "experience while I complete licensure.",
         fit=[("warn", "Pay tops out around $78k, far below your $110k minimum and a PA salary. Only a fallback or "
                       "side option."),
              ("ok", "Your IU Simon CRA role (managing breast and gynecologic oncology trials, sponsor updates, record "
                     "keeping) matches coordinator duties."),
              ("info", "Same employer as the Clinical Research Coordinator II in Folsom already on this page.")]),

    dict(id="guttenberg-prn-ed-hospitalist-np-pa", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary. Full posting not captured. Guttenberg Municipal Hospital, PRN ED/Hospitalist NP/PA, "
            "Guttenberg, Iowa, PRN. Indeed shows an annualized $89.7–147.7k and no hourly rate. Posted Oct 12, 2026. "
            + NOTOPEN_TEXT),
         title="PRN ED/Hospitalist NP/PA", employer="Guttenberg Municipal Hospital", location="Guttenberg, IA",
         pay="$89.7–147.7k/yr annualized; hourly not shown", annual=None, posted="2026-10-12", source=IND,
         url="https://to.indeed.com/aa6gcjln49bm",
         hook="A PRN role covering the emergency department and hospitalist service at Guttenberg Municipal Hospital "
              "is the kind of Iowa emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the hourly rate, and how the emergency department and "
             "hospitalist coverage is split? My resume is attached.",
         fit=[("ok", "Iowa PRN role that includes the emergency department, where you are licensed."),
              ("warn", "The role is ED and hospitalist, and you have no inpatient hospitalist employment on your "
                       "resume. Ask how much of the work is inpatient."),
              ("warn", "Pay is shown only as an annualized figure. Ask for the hourly rate and whether it reaches "
                       "$100/hr."),
              ("info", "Guttenberg is a small town in northeast Iowa along the Mississippi River.")]),

    dict(id="locumjobsonline-locum-pa-em-waterloo", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=3, desc=(
            "Search summary. Full posting not captured. LocumJobsOnline, Locum Physician Assistant (PA), Emergency "
            "Medicine, Waterloo, Iowa, full time, on site, $75–121 per hour (annualized $150–242k), with medical, "
            "vision, dental and retirement. Posted about 13 days before this search. " + NOTOPEN_TEXT),
         title="Locum Physician Assistant (PA), Emergency Medicine ($75–121/hr, Waterloo, IA)",
         employer="LocumJobsOnline", location="Waterloo, IA", pay="$75–121/hr", annual=None, posted="2026-10-19",
         source=ZR,
         url=zr("Cp8BChZBX1F4TVFXVnR6NUFHc044R2xVcG5nEiQwMWExOTc2OS0xOGU2LTdkNjEtYjZjMy01ODVkNWZjMTNjMWUaW0FBSE15SUFNWUtGZUxscFpGS0hYSDNqb01xbXVEZEZTa09FVDhqZTg4X1RLMHdPZTlkSk1aSWhzemRvQUhlbk9TSEk3Ml9OZ0xRcFItQlR4Mi1lZGc4bXVLa3cgya0FEAEYya0F"),
         hook="A locum emergency medicine assignment in Waterloo, Iowa is a direct continuation of the work I do now.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me which agency holds this assignment, the all-in hourly rate, the shift schedule and the "
             "credentialing steps? My resume is attached.",
         fit=[("ok", "Iowa locum PA role in emergency medicine, where you are licensed."),
              ("warn", "Waterloo is where you work now. Check whether this is your own employer's ED and whether your "
                       "contract allows outside locum work."),
              ("warn", "The range is $75–121/hr. Only the top reaches your $100 target, so ask for the actual rate."),
              ("info", "The $75–121 range matches the Weatherby Iowa posting and the Waterloo CompHealth listing on this "
                       "page, so it may be the same assignment advertised by several agencies. Ask which one holds it."),
              COMMON]),

    dict(id="amn-locum-er-np-pa-hillsboro-il", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=3, desc=(
            "Search summary, undated. AMN Healthcare, locum tenens emergency room advanced practice posting in "
            "Hillsboro, Illinois, $105 per hour, as shown in a web search summary. The page address names a nurse "
            "practitioner posting while the search summary said NP/PA, so PA eligibility is unconfirmed. Other AMN "
            "PA ER postings in the same search were dated May 2025, so this one may be stale. " + NOTOPEN_TEXT),
         title="Locum Tenens Emergency Room NP/PA (Hillsboro, IL)", employer="AMN Healthcare",
         location="Hillsboro, IL", pay="$105/hr", annual=None, posted="", source="Web search (AMN Healthcare, not opened)",
         url="https://www.amnhealthcare.com/careers/advanced-practice/apply/locum-tenens-emergency-room-nurse-practitioner-advanced-practice-jobs-in-hillsboro-il/",
         hook="An emergency room locum assignment in Hillsboro, Illinois is the kind of emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois license application is in process.",
         ask="Could you tell me whether PAs are eligible for this assignment, whether it is still open, and the "
             "Illinois licensure and credentialing steps? My resume is attached.",
         fit=[("gap", "Your Illinois license is in process. Credentialing cannot finish until it is issued."),
              ("gap", "The page address says nurse practitioner. Ask whether PAs are considered."),
              ("warn", "The listing has no date, and other AMN PA ER postings in the same search were from May 2025. "
                       "Confirm it is still open."),
              ("ok", "$105/hr would meet your $100 target if it is accurate."),
              COMMON]),

    dict(id="hayes-locum-np-pa-indiana", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=3, desc=(
            "Search summary, undated. Hayes Locums, Locum Tenens NP or PA opportunity in Indiana. Specialty, facility, "
            "pay and dates were not captured, and the title does not say emergency medicine. " + NOTOPEN_TEXT),
         title="Locum Tenens NP or PA Opportunity in Indiana", employer="Hayes Locums", location="Indiana",
         pay="Not listed", annual=None, posted="", source="Web search (Hayes Locums, not opened)",
         url="https://www.hayeslocums.com/?p=2928",
         hook="Hayes Locums' Indiana opportunity for NPs and PAs would let me take locum work in a state where I am "
              "licensed.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me which facility and specialty this is, whether it is emergency medicine, the pay, and "
             "the credentialing steps? My resume is attached.",
         fit=[("ok", "Open to PAs, in Indiana, where you are licensed."),
              ("warn", "The specialty, facility, pay and dates were not captured, and it may not be emergency medicine."),
              ("warn", "The listing has no date. Confirm it is still open.")]),

    # ------------------------------------------------------------------ Monthly search, Dec 1, 2026
    dict(id="rocklin-urgent-care-pa-np", group=G_ED, kind="pa", track="urgent", desc=(
            "Search summary. Full posting not captured. Rocklin Urgent Care, Physician Assistant / Nurse "
            "Practitioner, Rocklin, California, part time, $135–165k a year. Posted Nov 2, 2026."),
         title="Physician Assistant / Nurse Practitioner (urgent care)", employer="Rocklin Urgent Care",
         location="Rocklin, CA", pay="$135–165k/yr (part time)", annual=165000, posted="2026-11-02", source=IND,
         url="https://to.indeed.com/aalvwh6jbzzb",
         hook="An urgent care role in Rocklin, in the greater Sacramento area, matches the pace and breadth of my "
              "emergency department experience.",
         fit=[LIC, ("ok", "Urgent care fits your ED experience, and Rocklin is in the greater Sacramento area."),
              ("warn", "Listed as part time. Ask about hours and whether full-time is possible."),
              ("warn", "Posting details were not captured. Read the full listing for scope and schedule.")]),

    dict(id="wellstatmd-np-pa-urgent-care-rancho-cordova", group=G_ED, kind="pa", track="urgent", desc=(
            "Search summary. Full posting not captured. WellstatMD, Nurse Practitioner / Physician Assistant "
            "(NP/PA) Urgent Care, Rancho Cordova, California, part time, $78–120k a year. Posted Nov 10, 2026."),
         title="Nurse Practitioner / Physician Assistant (NP/PA), Urgent Care", employer="WellstatMD",
         location="Rancho Cordova, CA", pay="$78–120k/yr (part time)", annual=120000, posted="2026-11-10", source=IND,
         url="https://to.indeed.com/aazbnmxbs84z",
         hook="An urgent care role in Rancho Cordova, in the Sacramento area, would use the volume and procedures of "
              "my emergency department work.",
         fit=[LIC, ("warn", "Part time, and the pay tops out around $120k. The low end is under your $110k minimum."),
              ("ok", "Urgent care fits your ED experience, and Rancho Cordova is next to Sacramento."),
              ("warn", "Posting details were not captured. Read the full listing for scope and schedule.")]),

    dict(id="california-ivf-np-pa-sacramento", group=G_SPEC, kind="pa", track="wh", desc=(
            "Search summary. Full posting not captured. California IVF, Nurse Practitioner / Physician Assistant, "
            "Sacramento, California, full time, on site, $116.1–150.2k a year, with medical, dental, paid time off, "
            "life insurance and retirement. Posted about four weeks before this search (about Nov 4, 2026)."),
         title="Nurse Practitioner / Physician Assistant", employer="California IVF", location="Sacramento, CA",
         pay="$116.1–150.2k/yr", annual=150200, posted="2026-11-04", source=ZR,
         url=zr("Cp8BChZpbDIyNlpNRDVmSGNPaGFEUlMxLXBnEiQwMWEyMzFlOC0xNWFhLTc1N2MtOTNkZi0zNTg1ZDk2NzdjMzgaW0FBRkN4Z3NpWldrWEdONmJIdTVKcnBRRmYtNm1Ub0pCQWlBRHR6elg2SGR0ckYzM01WMDhQLXBwdGtQbFVUM2luYUFBb3JJeFkzU241bm1taFk4T0tDcDdrU2cgya0FEAEYya0F"),
         hook="A fertility clinic role in Sacramento that is open to PAs would build on my women's health rotation.",
         gap="I have not practiced in reproductive endocrinology or fertility care beyond my women's health rotation, "
             "and I would expect to be trained in the clinic's protocols.",
         fit=[LIC, ("ok", "Local to Sacramento, full time, and the pay is above your minimum."),
              ("warn", "Fertility care is a different focus from your ED work. Your only women's health experience is "
                       "one rotation in Nevada, Iowa and the first trimester bleeding cases you see in the ED."),
              ("warn", "Posting details were not captured. Read the full listing for duties and schedule.")]),

    dict(id="talent-match-pa-mental-health-woodland", group=G_SPEC, kind="pa", track="bh", desc=(
            "Search summary. Full posting not captured. Talent Match Recruiting, Physician Assistant, Mental "
            "Health, Woodland, California, full time, on site, $155–175k a year, with medical, dental, vision, paid "
            "time off and retirement. Posted about 19 days before this search (about Nov 12, 2026). This is a "
            "recruiter posting and may be the same job as the Community Behavioral Health roles in Woodland."),
         title="Physician Assistant (PA), Mental Health", employer="Talent Match Recruiting", location="Woodland, CA",
         pay="$155–175k/yr", annual=175000, posted="2026-11-12", source=ZR,
         url=zr("Cp8BChZJeGJJOXZZNXdaM2MtUnN6c1BjLUVBEiQwMWEyMzFlOC0xNWFhLTc1N2UtYmQ0MC00MDNhYzFjZTg3NzUaW0FBR1NhVE1EWndTZ0I4U3ZtQ3hyazhCNGQ4N1pjQ0pJWGFOa3JVZ3RlSVRNYzdwVVl3TFB3VUttb2lDZHI4UWVGTEItVjB4bXl4NjlIUUZTLXh5eUE3Tld3TmMgya0FEAEYya0F"),
         hook="A mental health PA role in Woodland, in the Sacramento area, would build on my behavioral and mental "
              "health rotation.",
         gap="My behavioral health experience is one clinical rotation in Des Moines, and I would expect to be "
             "trained in the clinic's approach.",
         fit=[LIC, ("gap", "Your behavioral health experience is one rotation. Check whether the role expects "
                           "psychiatric experience or prescribing in a behavioral setting."),
              ("ok", "Woodland is in Yolo County next to Sacramento, and the pay is well above your minimum."),
              ("info", "This is a recruiter posting and may be the same job as the Community Behavioral Health roles "
                       "in Woodland already on this page.")]),

    dict(id="iqvia-crc-sacramento", group=G_RES, kind="research", track="research", desc=(
            "Search summary. Full posting not captured. IQVIA, Clinical Research Coordinator, Sacramento, "
            "California, part time or full time, on site, $90.2–175.1k a year. Posted about 22 days before this "
            "search (about Nov 9, 2026)."),
         title="Clinical Research Coordinator", employer="IQVIA", location="Sacramento, CA",
         pay="$90.2–175.1k/yr", annual=175100, posted="2026-11-09", source=ZR,
         url=zr("Cp8BChZVbHJqTmZzcDRUc1Q0bGNZVnIzMmJREiQwMWEyMzFlOC0xNWNmLTdjYTgtOGZkOS05OTQ2ZDVhNzU1YjUaW0FBRklDSVVfUV81dkM4aGhNdktKc3hCbzFmbTFnMUUydUxnNGZseGZrdW9DejNMU3MzeFk3VlhaMWFab3lseU5aeWhLazdONUxVX19TLVhFeTdUY283bVFsTlkgya0FEAIYya0FIscBaHR0cHM6Ly90bmwyLmpvbWV0ZXIuY29tL3YyL2pvYj9qeD01djd5bTVkZWI3MzU5NGU2MmExNDU2OWQ2NDljMmM0NzZlNTY3REVBQjZBQzdBQUFRQUFBQUFCUFEmano9NTYxd2tjMWNkZWYyNDU2OTRmNjhhNGRmM2E2MmYxZmMyZjFlYkJRQU1BQlFLQUFBUUFBQUJBQUZBJnNvdXJjZT1BUFBMSUNBTlRfU09VUkNFLTMtMjA2MyZjaWQ9W2NsaWNrX2lkXQ%3D%3D"),
         hook="A coordinator role at IQVIA in Sacramento would let me use my breast and gynecologic oncology trial "
              "experience in a sponsor-facing research organization.",
         fit=[("warn", "The pay range is wide ($90.2–175.1k) and the low end is under your $110k minimum. Ask where "
                       "this role sits."),
              ("ok", "Your IU Simon CRA role (managing breast and gynecologic oncology trials, sponsor updates, record "
                     "keeping) matches coordinator duties."),
              ("warn", "Requirements were not captured. Check whether it asks for coordinator experience or a "
                       "therapeutic area you have not worked in.")]),

    dict(id="mercyone-elkader-locum-pa-em-152", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. DocCafe lists several postings for Locum Physician Assistant (PA), Emergency "
            "Medicine, Elkader, Iowa. A web search summary gives a locum rate of $152 an hour, with overtime at $212 "
            "an hour and lodging and travel reimbursement, and describes the PA as the sole on-site provider covering "
            "the emergency department and the Med/Surg unit. One of the Elkader postings covered dates from "
            "December 2025 through May 2026, so these may be old. The posting does not name the staffing agency. "
            + NOTOPEN_TEXT),
         title="Locum PA, Emergency Medicine (Elkader, IA, $152/hr)", employer="DocCafe (MercyOne Elkader Medical Center)",
         location="Elkader, IA", pay="$152/hr (overtime $212/hr)", annual=None, posted="",
         source="DocCafe (via web search, not opened)",
         url="https://www.doccafe.com/job/physician/emergency-medicine/20142265/locum-physician-assistant-pa-emergency-medicine-elkader-ia",
         hook="A locum emergency medicine assignment in Elkader, Iowa at a rural hospital is the kind of Iowa emergency "
              "work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this assignment is still open, the dates and shifts, how the sole-provider "
             "coverage is supported with physician backup, and the credentialing steps? My resume is attached.",
         fit=[("ok", "Iowa locum PA role in emergency medicine, where you are licensed, at $152/hr, well above your "
                     "$100 target."),
              ("warn", "Likely stale. A January 2027 search found the dated Elkader locum windows (Dec 24, 2025 to May 24, "
                       "2026) have ended, and it attributes the $152/hr posting to 365 Healthcare with no date. Confirm "
                       "there is a current assignment before spending time on it."),
              ("warn", "Reported as the sole on-site provider covering the ED and the Med/Surg unit. That is a lot "
                       "with about one year of experience. Ask about physician backup and transfer support."),
              ("info", "Elkader is in northeast Iowa. Lodging and travel reimbursement are listed."),
              COMMON]),

    dict(id="mercyone-elkader-prn-app-ed", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. MercyOne Elkader Medical Center, Elkader, Iowa: APP, PRN inpatient and "
            "emergency department coverage, listed on PracticeMatch. Pay is not listed in the summary. A web search "
            "summary describes the role as the sole on-site provider covering the emergency department and the "
            "Med/Surg unit. " + NOTOPEN_TEXT),
         title="APP, PRN Inpatient ED (Elkader)", employer="MercyOne Elkader Medical Center", location="Elkader, IA",
         pay="Not listed", annual=None, posted="", source="PracticeMatch (via web search)",
         url="https://www.practicematch.com/advanced-practitioners/job-details.cfm/1098243",
         hook="A PRN advanced practice role covering the emergency department and inpatient unit at MercyOne Elkader "
              "is the kind of Iowa emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the PRN schedule, the pay, and how physician "
             "backup works for the emergency department and inpatient coverage? My resume is attached.",
         fit=[("ok", "Iowa PRN role at a rural hospital, where you are licensed."),
              ("warn", "Reported as the sole on-site provider for the ED and Med/Surg. Ask about backup, and note you "
                       "have about one year of experience."),
              ("warn", "Pay is not listed. Ask whether it reaches $100/hr, since the DocCafe locum version of this "
                       "site shows $152/hr."),
              ("warn", "The listing has no date. Confirm it is still open.")]),

    dict(id="mercyone-oelwein-ed-pa", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. MercyOne Oelwein Medical Center, Oelwein, Iowa: Emergency Medicine Physician "
            "Assistant, with full-time, part-time or PRN options. A web search summary describes a critical access "
            "emergency department with single-physician coverage and 12-hour shifts. Pay is not listed. "
            + NOTOPEN_TEXT),
         title="Emergency Medicine Physician Assistant (full time, part time or PRN)",
         employer="MercyOne Oelwein Medical Center", location="Oelwein, IA", pay="Not listed", annual=None, posted="",
         source="CareerBuilder (via web search)",
         url="https://www.careerbuilder.com/job-details/emergency-medicine-physician-assistant-oelwein-ia--81c9044a-8ef2-4022-9478-a95704f544ec",
         hook="A critical access emergency department in Oelwein with physician coverage on site and flexible PRN "
              "options is the kind of Iowa emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, whether PRN is an option, the pay, and how the "
             "physician coverage and backup work? My resume is attached.",
         fit=[("ok", "Iowa emergency role with a PRN option, where you are licensed."),
              ("ok", "A physician is on site, which suits about one year of experience better than sole-provider "
                     "coverage."),
              ("info", "Oelwein is in northeast Iowa, not far from Waterloo, so it could fit around your current "
                       "schedule."),
              ("warn", "Pay is not listed, and the posting has no date. Confirm both.")]),

    dict(id="cass-health-prn-app-ed-atlantic", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. Cass Health (Cass County Memorial Hospital), Atlantic, Iowa: Advanced Practice "
            "Provider (Nurse Practitioner or Physician Assistant), Emergency Department, PRN. Pay is not listed. "
            + NOTOPEN_TEXT),
         title="Advanced Practice Provider, Emergency Department (PRN)", employer="Cass Health",
         location="Atlantic, IA", pay="Not listed", annual=None, posted="", source="JobTarget (via web search)",
         url="https://www.jobtarget.com/jobs/jt-a4zn9y5v5p/advanced-practice-provider-emergency-department-atlantic-iowa",
         hook="A PRN emergency department role for NPs and PAs at Cass Health in Atlantic is the kind of Iowa "
              "emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the PRN schedule, the pay, and the experience "
             "expected? My resume is attached.",
         fit=[("ok", "Iowa PRN emergency role open to PAs, where you are licensed."),
              ("warn", "The listing asks for an experienced provider. Ask how much emergency experience is expected."),
              ("warn", "Pay is not listed, and the posting has no date. Confirm both."),
              ("info", "Atlantic is in southwest Iowa, a long drive from Waterloo.")]),

    dict(id="unitypoint-marshalltown-prn-em-app", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. UnityPoint Health, Emergency Medicine Advanced Practitioner (PRN), "
            "Marshalltown, Iowa, listed on UnityPoint's careers site. Pay is not listed in the summary. "
            + NOTOPEN_TEXT),
         title="Emergency Medicine Advanced Practitioner (PRN), Marshalltown", employer="UnityPoint Health",
         location="Marshalltown, IA", pay="Not listed", annual=None, posted="", source="UnityPoint careers (via web search)",
         url="https://physiciansproviders-unitypoint.icims.com/jobs/166993/emergency-medicine---advanced-practitioner-prn---marshalltown%2c-ia/job",
         hook="A PRN emergency medicine role with UnityPoint Health in Marshalltown would build on the emergency "
              "department work I do now within the same system.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the PRN schedule, the pay, and how it fits with an "
             "existing UnityPoint Health position? My resume is attached.",
         fit=[("ok", "Iowa PRN emergency role, where you are licensed."),
              ("warn", "UnityPoint Health is your current employer. Check your contract and with your manager before "
                       "applying for a second position in the same system."),
              ("warn", "Pay is not listed, and the posting has no date. Confirm both."),
              ("info", "Marshalltown is in central Iowa, about 75 miles from Waterloo.")]),

    dict(id="77-consultants-np-pa-em-lafayette-in", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary. Full posting not captured. 77 consultants, Nurse Practitioner, Physician Assistant, "
            "Emergency Medicine, Lafayette, Indiana, contractor, on site, $104.9–135.7k a year annualized, with "
            "medical and retirement. Posted about 14 days before this search (about Nov 17, 2026). No hourly rate "
            "is shown. " + NOTOPEN_TEXT),
         title="Nurse Practitioner, Physician Assistant, Emergency Medicine", employer="77 consultants",
         location="Lafayette, IN", pay="$104.9–135.7k/yr annualized", annual=None, posted="2026-11-17", source=ZR,
         url=zr("CpQBChZTZHdpM2ZhZllGMGZvbmt0REN1bjhREiQwMWEyMzFlOC0xNWU4LTdmMDktYmMzMi1kNjQ3MGE1ZmZlZDkaUEFBSHFTRF8tV2E2dDhLRU5WOGcyOF9RdUlWNmo3Sk9mVVphb3YwTGxnSnJuWGFkU3BkZUhBZU5lS3pkSG5DX1IzYnplYlpjcEo4YXJrLVo3IMmtBRABGMmtBQ%3D%3D"),
         hook="An emergency medicine role open to PAs in Lafayette, Indiana is the kind of Indiana emergency work I am "
              "looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me the facility, the schedule, whether this is a contract or locum role, and the hourly "
             "rate? My resume is attached.",
         fit=[("ok", "Indiana emergency medicine role open to PAs, where you are licensed."),
              ("warn", "Pay is shown only as an annualized $104.9–135.7k. Ask for the hourly rate and whether it "
                       "reaches $100/hr."),
              ("warn", "Recruiter posting. The facility, schedule and contract terms were not captured."),
              ("info", "Lafayette is in west-central Indiana, a long drive from Waterloo, Iowa.")]),

    # ------------------------------------------------------------------ Monthly search, Jan 1, 2027
    dict(id="kaiser-pa2-roseville-ed-urgent-care-eves", group=G_ED, kind="pa", track="ed", desc=(
            "Search summary. Full posting not captured. Kaiser Permanente, Physician Assistant II, Roseville "
            "ED/Urgent Care, 32 hours, evenings, Roseville, California, part time, $117.36–124.52 an hour. Posted "
            "Dec 30, 2026."),
         title="Physician Assistant II, Roseville ED/Urgent Care (32 hours, evenings)", employer="Kaiser Permanente",
         location="Roseville, CA", pay="$117.36–124.52/hr (part time, 32 hrs)", annual=207200, posted="2026-12-30",
         source=IND, url="https://to.indeed.com/aatvq2gwttrk",
         hook="Kaiser's evening emergency and urgent care PA role in Roseville matches the emergency work I do now.",
         gap="If the Physician Assistant II level asks for more years of PA experience than my year of full-time "
             "emergency practice, I would welcome being considered for a level that fits.",
         fit=[LIC, ("gap", "The earlier Kaiser PA II posting in Roseville asked for 3 years as a PA in the last 5. You "
                           "have about 1 year, so this level may be out of reach. Ask whether a Physician Assistant I "
                           "opening exists."),
              ("ok", "Emergency and urgent care in Roseville, and the pay is far above your minimum."),
              ("warn", "Kaiser PA postings have required an issued California PA license at hire. Yours is expected "
                       "this month, so confirm it is issued before applying."),
              ("warn", "Part time (32 hours) on evenings. Posting details were not captured.")]),

    dict(id="quality-health-partners-pa-sacramento", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Quality Health Partners, Physician Assistant, Sacramento, "
            "California, full time, $130–210k a year. Posted Dec 31, 2026. The same employer posted a Nurse "
            "Practitioner role the same day. The specialty was not shown."),
         title="Physician Assistant", employer="Quality Health Partners", location="Sacramento, CA",
         pay="$130–210k/yr", annual=210000, posted="2026-12-31", source=IND, url="https://to.indeed.com/aadlq9s98nfz",
         hook="A full-time PA role in Sacramento would use the range of cases I manage in the emergency department "
              "and my primary care and family medicine rotations.",
         gap="I do not know the specialty or setting yet, and I would welcome a conversation about what the role "
             "needs.",
         fit=[LIC, ("ok", "Local to Sacramento, full time, and the pay is well above your minimum."),
              ("warn", "The specialty and setting were not shown. The pay range is very wide ($130–210k), so ask where "
                       "a new PA would sit."),
              ("warn", "Posting details were not captured. Read the full listing.")]),

    dict(id="health-and-life-org-pa-sacramento", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Health and Life Organization, Physician Assistant, "
            "Sacramento, California, full time, $150–173.8k a year. Posted Jan 1, 2027. The same employer posted "
            "Family Nurse Practitioner and Mobile Family Nurse Practitioner roles the same day, so this may be a "
            "primary care or mobile clinic role."),
         title="Physician Assistant", employer="Health and Life Organization", location="Sacramento, CA",
         pay="$150–173.8k/yr", annual=173800, posted="2027-01-01", source=IND, url="https://to.indeed.com/aa8mpmshkh2s",
         hook="A full-time PA role in Sacramento would use the range of cases I manage in the emergency department "
              "and my primary care and family medicine rotations.",
         gap="I have not worked as a PA in an outpatient primary care clinic, and I would expect to be trained in the "
             "clinic's workflow.",
         fit=[LIC, ("ok", "Local to Sacramento, full time, and the pay is well above your minimum."),
              ("warn", "The setting was not shown. It was posted alongside family and mobile NP roles, so it may be "
                       "primary care or a mobile clinic. Read the full listing."),
              ("warn", "Posting details were not captured.")]),

    dict(id="protouch-immediate-care-np-pa-sacramento", group=G_ED, kind="pa", track="urgent", desc=(
            "Search summary. Full posting not captured. Protouch Staffing, Immediate Care Nurse Practitioner / "
            "Physician Assistant, Sacramento, California, full time, on site, $130–170k a year, with medical, "
            "vision, dental, paid time off, life insurance and retirement. Posted about 23 days before this search "
            "(about Dec 9, 2026). This is a staffing company posting."),
         title="Immediate Care Nurse Practitioner / Physician Assistant", employer="Protouch Staffing",
         location="Sacramento, CA", pay="$130–170k/yr", annual=170000, posted="2026-12-09", source=ZR,
         url=zr("CpwBChZUU2ZYdWktaDRRRzBGanhVS1dqdjdREiQwMWEyZDE4Yy1mNzFmLTc2MzEtYTYxNi0xMWZjNWNkM2QzNzcaWEFBR0U5dk5naUxkcTRHcXJOelZPRElfTXJYcFpNNnZ5WnF2UG9EYU4zdVpyYXdrbU9zWlp6YzNvWFN2NlhTU3UwOHdRZzJoNng0dF9QaldkYzZKOXB3Uzkgya0FEAEYya0F"),
         hook="An immediate care role in Sacramento open to PAs matches the pace and breadth of my emergency "
              "department experience.",
         fit=[LIC, ("ok", "Immediate care fits your ED experience, local to Sacramento, and the pay is well above "
                          "your minimum."),
              ("info", "Staffing company posting. Ask which clinic the role is at."),
              ("warn", "Posting details were not captured. Read the full listing for scope and schedule.")]),

    dict(id="va-mather-hpact-pa-primary-care", group=G_OTHER, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Department of Veterans Affairs, Physician Assistant, HPACT "
            "Primary Care, Mather, California (Sacramento area), full time, on site, $148,228 a year. Posted about "
            "17 days before this search (about Dec 15, 2026). It is a federal job posted on USAJOBS."),
         title="Physician Assistant, HPACT Primary Care (Mather)", employer="Department of Veterans Affairs",
         location="Mather, CA", pay="$148k/yr", annual=148228, posted="2026-12-15", source=ZR,
         url=zr("CpQBChYxZUJGQ25CYlc3THN6SGdnU2VvOWlnEiQwMWEyZDE4Yy1mNzFmLTc2MzctYTJjMC05YTkyZGZlYjQ5YTkaUEFBSGR3a1JXR3JVU2NoMGNHN0g5d2o3Y0l2b083allqanFVYVpkQmZFcURXcThNM3FYcTloaGRoTWN0dnpxTEtEcTJwSkoxUUxOb2VDRXdsIMmtBRACGMmtBSJBaHR0cHM6Ly93d3cudXNham9icy5nb3Y6NDQzL2pvYi84OTY1MzQ2MDA_dXRtX3NvdXJjZT16aXByZWNydWl0ZXI%3D"),
         hook="A primary care PA role on a VA team in the Sacramento area would build on my primary care, family "
              "medicine and internal medicine rotations.",
         gap="I have not worked as a PA in outpatient primary care or with a homeless patient aligned care team, and "
             "I would expect to be trained.",
         fit=[("ok", "Local, full time, and the pay is above your $110k minimum."),
              ("info", "VA jobs are usually open to PAs with an active license from any state, so your Iowa or Indiana "
                       "license may qualify before your California license is issued. Confirm in the USAJOBS posting."),
              ("warn", "Federal application through USAJOBS, with its own steps and timeline. Read the full posting for "
                       "the grade and experience required."),
              ("warn", "HPACT is a team for veterans experiencing homelessness, which is a different population from "
                       "your ED work.")]),

    dict(id="alignment-field-remote-np-pa-sacramento", group=G_PRIM, kind="pa", track="primary", desc=(
            "Search summary. Full posting not captured. Alignment Healthcare, Field Remote Nurse Practitioner or "
            "Physician Assistant (title says it must be able to conduct home visits in the Sacramento area), "
            "Sacramento, California, full time, $113.3–170k a year. Posted about 11 days before this search (about "
            "Dec 21, 2026). Alignment also has a Modesto home visits role already on this page."),
         title="Field Remote Nurse Practitioner or Physician Assistant (home visits, Sacramento)",
         employer="Alignment Healthcare", location="Sacramento, CA", pay="$113.3–170k/yr", annual=169999,
         posted="2026-12-21", source=ZR,
         url=zr("CpQBChZ6dFJqMlpTVWJCSlM5V3lfbUd6NXR3EiQwMWEyZDE4Yy1mNzFmLTc2MzQtYjZlMS1mNGVkYzYyNjRjYTkaUEFBRzNnemtrMjdTWS1Jc21rNDduZ1NXM2w4T1R3ZVg2VmoxcW1HQ2JRT3ZkVEVPYnBuQmY3QUJjMVhDRGpQQ3RXekhxRGtrQ1d3b254Rjl0IMmtBRACGMmtBSLXAWh0dHBzOi8vYWxpZ25tZW50aGVhbHRoY2FyZS53ZDEyLm15d29ya2RheWpvYnMuY29tL2FoY19leHRlcm5hbC9qb2IvRmllbGQtUmVtb3RlLU51cnNlLVByYWN0aXRpb25lci1vci1QaHlzaWNpYW4tQXNzaXN0YW50LS0tTXVzdC1iZS1hYmxlLXRvLWNvbmR1Y3QtaG9tZS12aXNpdHMtaW4tU2FjcmFtZW50by0tQ0EtX1IyOTc1L2FwcGx5P3V0bV9zb3VyY2U9emlwcmVjcnVpdGVy"),
         hook="A field role doing home visits in the Sacramento area would use the range of acute and chronic "
              "problems I manage in the emergency department.",
         gap="I have not worked in home-based care, and I would expect to be trained in the program's workflow.",
         fit=[LIC, ("ok", "Local, full time, and the top of the range is well above your minimum."),
              ("warn", "The low end ($113.3k) is near your $110k minimum. Ask where a new PA would fall."),
              ("warn", "Home visits mean working mostly alone in patients' homes. Ask about supervision and support."),
              ("warn", "Posting details were not captured. Read the full listing.")]),

    dict(id="amn-locum-em-np-pa-eureka-ca", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=1, desc=(
            "Search summary. Full posting not captured. AMN Healthcare, Emergency Medicine Nurse Practitioner or "
            "Physician Assistant (NP/PA), Eureka, California, locum tenens, $97–105 an hour. Posted Dec 10, 2026. "
            "Greenstaff Medical listed a PA temporary role and an NP locum in Eureka the same day, so it may be the "
            "same site. " + NOTOPEN_TEXT),
         title="Emergency Medicine NP/PA (Eureka, CA)", employer="AMN Healthcare", location="Eureka, CA",
         pay="$97–105/hr", annual=None, posted="2026-12-10", source=IND, url="https://to.indeed.com/aat7pbqnrpry",
         hook="A locum emergency medicine assignment in Eureka open to PAs is the kind of California emergency work "
              "I am looking for.",
         ask="Could you tell me the dates and shifts, the hourly rate, and how soon my California license would need to "
             "be issued? My resume is attached.",
         fit=[LIC, ("ok", "Open to PAs in emergency medicine, and $97–105/hr brackets your $100 target."),
              ("warn", "Eureka is on the north coast, about 270 miles from Sacramento, so it is not a commute from where "
                       "you plan to live."),
              ("warn", "Your California license is expected this month. Credentialing cannot finish until it is "
                       "issued."),
              ("info", "The range may be an all-inclusive estimate, so ask what the base rate is."),
              COMMON]),

    dict(id="rush-medical-np-pa-em-chicago", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=3, desc=(
            "Search summary. Full posting not captured. Rush Medical Group, Nurse Practitioner or Physician "
            "Assistant, Emergency Medicine, Chicago, Illinois (Chicago Tower Building emergency entrance), full "
            "time or per diem, on site, $55.94–88.11 an hour, with medical and vision. Posted about two days before "
            "this search (Dec 30, 2026)."),
         title="Nurse Practitioner or Physician Assistant, Emergency Medicine (Chicago)", employer="Rush Medical Group",
         location="Chicago, IL", pay="$55.94–88.11/hr", annual=None, posted="2026-12-30", source=ZR,
         url=zr("CpQBChY0Qm9KZVAzVC1ITGNDTTdfZ3ZhYTFnEiQwMWEyZDE4Yy1mNzY0LTdiMWUtOWI1NC0xNDc5NWI3ZDA0NzkaUEFBSGtiYThIcVlrT3NkNi1SUWJlRVpGOUZZQndWeVNrWTZ5cGR0c1JmMzNQUmQxUHZ3eEdHT0JFV1I1cVVhUk9mcUU4NGFERURoNHFmWVA1IMmtBRACGMmtBSK3AWh0dHBzOi8vcnVzaC53ZDUwMS5teXdvcmtkYXlqb2JzLmNvbS9Kb2luUnVzaC9qb2IvQ2hpY2Fnby1Ub3dlci1CdWlsZGluZy1FbWVyZ2VuY3ktRW50cmFuY2UvTnVyc2UtUHJhY3RpdGlvbmVyLW9yLVBoeXNpY2lhbi1Bc3Npc3RhbnQtLS1FbWVyZ2VuY3ktTWVkaWNpbmVfUkVRMDAzMjA3OC0xP3J4X3A9W2NsaWNrX2lkXQ%3D%3D"),
         hook="A per diem emergency medicine role open to PAs at Rush in Chicago would use the volume and acuity I "
              "see in the emergency department now.",
         license_line="I am licensed as a PA in Iowa and Indiana, and my Illinois license application is in process.",
         ask="Could you tell me whether the per diem option is available, the schedule, and the Illinois licensure and "
             "credentialing steps? My resume is attached.",
         fit=[("gap", "Your Illinois license is in process. Credentialing cannot finish until it is issued."),
              ("warn", "Pay tops out around $88/hr, under your $100 target."),
              ("info", "Direct hospital employer, with full-time and per diem options, in a large academic ED."),
              ("warn", "Posting details were not captured. Read the full listing.")]),

    dict(id="mitchell-county-prn-ed-osage-ia", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary. Mitchell County Regional Health Center, Osage, Iowa: PRN emergency department position "
            "for an ARNP or PA, listed as posted Nov 7, 2026. A web search summary describes a 25-bed critical access "
            "hospital with a Level 4 trauma emergency room seeing about 3,200 visits a year, where the PA works under "
            "the supervision of approved physicians. Pay is not listed. The link is a job aggregator page. "
            + NOTOPEN_TEXT),
         title="PRN Emergency Department ARNP or PA", employer="Mitchell County Regional Health Center",
         location="Osage, IA", pay="Not listed", annual=None, posted="2026-11-07",
         source="Learn4Good (via web search)",
         url="https://www.learn4good.com/jobs/iowa/nursing/5604124954/e/",
         hook="A PRN emergency department role at a critical access hospital in Osage, with physician supervision, is "
              "the kind of Iowa emergency work I am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the PRN schedule, the pay, and how physician "
             "supervision works in the emergency department? My resume is attached.",
         fit=[("ok", "Iowa PRN emergency role open to PAs, where you are licensed, at a lower-volume ED (about 3,200 "
                     "visits a year)."),
              ("ok", "The PA works under the supervision of approved physicians."),
              ("warn", "Pay is not listed. Ask whether it reaches $100/hr."),
              ("warn", "The link is an aggregator page, and the posting is from early November. Confirm it is still "
                       "open."),
              ("info", "Osage is in north-central Iowa, within a couple of hours of Waterloo.")]),

    dict(id="unitypoint-sioux-city-prn-em-app", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. UnityPoint Health, Emergency Medicine APP (PRN), Sioux City, Iowa, listed on "
            "UnityPoint's careers site. Pay is not listed in the summary. " + NOTOPEN_TEXT),
         title="Emergency Medicine APP (PRN), Sioux City", employer="UnityPoint Health", location="Sioux City, IA",
         pay="Not listed", annual=None, posted="", source="UnityPoint careers (via web search)",
         url="https://physiciansproviders-unitypoint.icims.com/jobs/178520/emergency-medicine---app-prn---sioux-city%2c-ia/job",
         hook="A PRN emergency medicine role with UnityPoint Health in Sioux City would build on the emergency "
              "department work I do now within the same system.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me whether this role is still open, the PRN schedule, the pay, and how it fits with an "
             "existing UnityPoint Health position? My resume is attached.",
         fit=[("ok", "Iowa PRN emergency role, where you are licensed."),
              ("warn", "UnityPoint Health is your current employer. Check your contract and with your manager before "
                       "applying for a second position in the same system."),
              ("warn", "Pay is not listed, and the posting has no date. Confirm both."),
              ("info", "Sioux City is in far northwest Iowa, a long drive from Waterloo.")]),

    dict(id="doccafe-130hr-em-pac-locum-iowa", group=G_LOCUM, kind="inquiry", track="locum", relocate=False, rank=2, desc=(
            "Search summary, undated. DocCafe posting titled '$130/hr EM PA-C locums in Iowa', which appeared beside "
            "the MercyOne Elkader locum postings and may be the same site. The staffing agency, dates and shifts were "
            "not captured. The Elkader locum windows seen in the same search ran from December 2025 to May 2026, so "
            "this may be out of date. " + NOTOPEN_TEXT),
         title="$130/hr EM PA-C locums in Iowa", employer="DocCafe (agency not named)", location="Iowa",
         pay="$130/hr", annual=None, posted="", source="DocCafe (via web search, not opened)",
         url="https://www.doccafe.com/job/physician-assistant/emergency-medicine/20143185/130-hr-em-pa-c-locums-in-iowa",
         hook="A locum emergency medicine assignment for PAs in Iowa at $130/hr is the kind of Iowa emergency work I "
              "am looking for.",
         license_line="I am licensed as a PA in Iowa and Indiana.",
         ask="Could you tell me which facility and agency this is, the dates and shifts, whether it is still open, and "
             "the credentialing steps? My resume is attached.",
         fit=[("ok", "Iowa locum PA role in emergency medicine, where you are licensed, at $130/hr, well above your $100 "
                     "target."),
              ("warn", "The agency, facility and dates were not captured, and the listing is undated. It appeared with "
                       "Elkader postings whose dates have ended, so it may be stale."),
              COMMON]),
]
