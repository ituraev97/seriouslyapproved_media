# EPISODE 018 - Alaska Airlines flight 1282, Boeing 737-9 N704AL, in-flight separation of the left mid exit door plug, Portland OR, 2024-01-05. NTSB DCA24MA063, final report AIR-25-04 (2025-06-24).
# Everything stated as a finding / cause is attributed to the NTSB. No names (crew, passengers, staff). No audio of the event (CVR audio was overwritten).
# LINES = (id, spoken text, tone, section)
LINES = [
 ('o1', "January fifth, twenty twenty-four. Seventeen twelve in the evening, Portland, Oregon. Alaska Airlines flight twelve eighty-two, a Boeing seven thirty-seven nine, is climbing through about fourteen thousand eight hundred thirty feet.", 'hype', 'open'),
 ('o2', "Then a panel of the fuselage, twenty-nine inches wide and fifty-nine inches tall, separates from the airplane. The cabin pressure drops. The cockpit door bursts open.", 'hype', 'open'),
 ('o3', "There are one hundred seventy-seven people on board. The airplane lands safely, fourteen minutes later.", 'normal', 'open'),
 ('o4', "The National Transportation Safety Board says four bolts that should have held that panel in place were already missing before this airplane was delivered. And it says no record was ever generated to show they had been taken out.", 'normal', 'open'),
 ('o5', "How does a brand-new airplane leave a factory like that? This is LAST CONTACT. Everything we call a finding comes from the NTSB's final report, A-I-R twenty-five zero four, and we will say so each time.", 'normal', 'open'),

 ('a1', "The airplane was a Boeing seven thirty-seven nine, part of the seven thirty-seven MAX family, registration November seven zero four Alpha Lima. Alaska Airlines took delivery on October thirty-first, twenty twenty-three, and put it into service eleven days later.", 'normal', 'flight'),
 ('a2', "By the day of the accident it had flown five hundred ten hours, in one hundred fifty-four flights. Flight twelve eighty-two was scheduled from Portland to Ontario, California, with a hundred seventy-one passengers and six crew.", 'normal', 'flight'),
 ('a3', "The first officer's walkaround found nothing abnormal, except ice on the wing. The airplane was deiced, and departed at about seventeen oh seven.", 'normal', 'flight'),

 ('b1', "At seventeen twelve and thirty-three seconds, the flight data recorder shows the airplane climbing through about fourteen thousand eight hundred thirty feet. The cabin pressure drops, and the cabin altitude warning sounds. One second later, the master caution.", 'normal', 'event'),
 ('b2', "The captain told the NTSB he heard a loud bang, his ears popped, and his head was pushed forward. The first officer said her ears popped, her headset blew off, and the flight deck door blew open.", 'normal', 'event'),
 ('b3', "Both pilots put on their emergency oxygen masks. The NTSB says donning the masks and establishing communications are the first two steps of the company's rapid depressurization procedure, both memory items, and both pilots completed them from memory, before reaching for a checklist.", 'normal', 'event'),
 ('b4', "In the cabin, the flight deck door had opened forcefully, and struck a flight attendant. Oxygen masks dropped. An automated announcement, in English and Spanish, told everyone to put them on and stay seated.", 'normal', 'event'),
 ('b5', "The captain described it as, quote, an explosive experience. The first officer said, quote, it was chaos.", 'normal', 'event'),
 ('b6', "The first officer declared an emergency. The captain disconnected the autopilot and began a descent toward ten thousand feet. At seventeen thirteen and forty-one seconds the airplane reached its maximum altitude, sixteen thousand three hundred twenty feet, and started down.", 'normal', 'event'),
 ('b7', "The noise on the flight deck made it hard for the pilots to hear each other, or the controller. The first officer read the emergency procedure out loud, handled the radio, and asked to return to Portland.", 'normal', 'event'),
 ('b8', "At seventeen seventeen the airplane descended below ten thousand feet. The cabin altitude warning cleared about a minute later. Flight twelve eighty-two landed in Portland at seventeen twenty-six and forty-six seconds.", 'normal', 'event'),

 ('c1', "In the cabin, the missing plug had left a hole beside row twenty-six. The NTSB reports that the seatback next to it was deformed, its tray table, headrest and cushion were missing, and so were three of the four oxygen masks that had dropped above that row.", 'normal', 'cabin'),
 ('c3', "One flight attendant and seven passengers had minor injuries. The report also notes that three children were held on laps. None was injured, but the NTSB says the potential for severe injury or death existed.", 'normal', 'cabin'),
 ('c4', "The plug itself, and some seat and interior pieces, were found on the ground along the flight path, and recovered. Four bolts, and other parts of the plug's attachment hardware, were not.", 'normal', 'cabin'),

 ('p1', "The NTSB was notified that evening. A go-team left Washington the next day, and the NTSB's chair traveled with it. The parties to the investigation were the FAA, Alaska Airlines, the pilots' union, the flight attendants' union, Boeing, Spirit AeroSystems, and the machinists' union.", 'normal', 'inv'),

 ('d1', "To understand what failed, you need to know what a mid exit door plug is. The seven thirty-seven nine has a rectangular opening on each side of the fuselage, behind the wing, where an emergency exit door can be installed for seating layouts that need one.", 'normal', 'plug'),
 ('d2', "Alaska's layout did not need that exit. So this airplane had a plug instead, a lighter and simpler structure, held in the opening by bolts and other hardware.", 'normal', 'plug'),
 ('d3', "As the NTSB describes it, the plug sits against stop fittings on the fuselage frame. Two upper guide track bolts and two vertical movement arrestor bolts keep it from moving upward. Four bolts, in total.", 'normal', 'plug'),
 ('d4', "As the NTSB describes it, without those four bolts nothing keeps the plug from moving upward. Once it rises far enough, it clears its stop fittings.", 'normal', 'plug'),

 ('e1', "The NTSB examined the recovered plug and its fittings. Around the holes where the four bolts would have gone, it found no bolt contact damage and no deformation.", 'normal', 'proof'),
 ('e2', "From that, the NTSB concluded the four bolts were missing before the plug moved upward off its stop pads. They were not there when the plug began to move.", 'normal', 'proof'),
 ('e3', "The report says the plug displaced upward in small steps, by fractions of an inch, during previous flights. During the accident flight, it moved far enough to disengage from its stop fittings, and left the airplane.", 'normal', 'proof'),
 ('e5', "The NTSB also reviewed Alaska Airlines' maintenance records. It found no record of any work, since delivery, that would involve opening the left plug.", 'normal', 'proof'),

 ('f1', "There was one more detail in the maintenance records. The cabin pressurization AUTO FAIL light had illuminated on this airplane during flights on December seventh, January third, and January fourth, the day before the accident.", 'normal', 'light'),
 ('f1b', "The captain told the NTSB he knew about those write-ups, and discussed them with the first officer during the departure briefing.", 'normal', 'light'),
 ('f2', "Did those warnings mean the plug was already moving? The NTSB looked at it. It says the pressurization system operated as designed, and it found no evidence that those earlier light events were associated with the plug's upward displacement.", 'normal', 'light'),

 ('g1', "So when were the bolts removed? The NTSB went back to the factory. According to the report, the plug's bolts and hardware were installed before the fuselage was delivered to Boeing, and then removed later, during Boeing's manufacturing process, when the plug was opened.", 'normal', 'factory'),
 ('g2', "Why was it opened? In September twenty twenty-three, damaged rivets were documented on the fuselage frame, just forward of the left plug. Replacing them needed access. The plug was in the way.", 'normal', 'factory'),
 ('g3', "By the NTSB's timeline, the left plug was open at least as early as ten fifty-three in the morning on September eighteenth, and remained open until at least five oh nine in the afternoon on September nineteenth.", 'normal', 'factory'),
 ('g4', "Opening a plug was not routine work. A Boeing supervisor told investigators it was a one-off, and that door teams typically open doors, not plugs. The most experienced team member, who would normally handle it, was on leave that day and the next.", 'normal', 'factory'),
 ('g5', "The NTSB found that no one on the door team on duty when the plug was opened had any experience opening one. And none said they had any knowledge of who opened it.", 'normal', 'factory'),

 ('h1', "Here is the rule that mattered. Under Boeing's own process, opening a plug that had already been accepted required a removal record. That record documents what was taken off, and sets the tasks and quality inspections needed to put it back.", 'normal', 'record'),
 ('h2', "The NTSB found that no removal record was generated. The plug was closed without its securing bolts and hardware. And because no record existed, no quality assurance inspection of the closure was performed.", 'normal', 'record'),
 ('h3', "Insulation blankets were later installed over the inside of the plug. According to the NTSB, that hid from view the area where the bolts were missing.", 'normal', 'record'),
 ('h4', "There was a second chance. Boeing's short stamp process was meant to track work deferred for the rivet repair. The NTSB found it was not correctly applied for this airplane, and says that, had it been, it may have given personnel an opportunity to detect the missing bolts.", 'normal', 'record'),

 ('i1', "The NTSB did not stop at the factory floor. It asked why the process failed.", 'normal', 'system'),
 ('i2', "It found that Boeing's written instruction for part removals lacked the clarity, conciseness and ease of use that workers needed. That instruction had a documented history of compliance issues for at least ten years before the accident.", 'normal', 'system'),
 ('i3', "Boeing's corrective actions, which the FAA accepted, were ineffective, the NTSB says. It also found Boeing's on-the-job training for this task was unstructured, undocumented, and focused mainly on routine build work.", 'normal', 'system'),
 ('i4', "It found that Boeing had not assessed the risks of using a workforce with reduced experience, including hiring many people with little or no previous manufacturing experience.", 'normal', 'system'),
 ('i5', "And it found that the FAA's compliance and enforcement surveillance, audit planning and records systems were deficient. They lacked what was needed to identify repeated, systemic problems with that same process.", 'normal', 'system'),
 ('i6', "On Boeing's safety culture, the NTSB says it could not give an answer. It had a small sample of interviews, and a prolonged work stoppage at Boeing prevented a broader survey. So whether adverse pressure existed on the production line was not assessed.", 'normal', 'system'),

 ('j1', "The NTSB also examined what happened after the plug left. It found the pilots' immediate actions consistent with company procedures, their decision to descend and return timely and appropriate, and their handling of a high workload effective.", 'normal', 'crew'),
 ('j3', "The NTSB found the hands-on oxygen mask training the pilots had received lacked realistic scenarios. It recommends hands-on, aircraft-specific training for each type of oxygen system an airline flies.", 'normal', 'crew'),
 ('j4', "And the report says neither crew knew the flight deck door was designed to open during a rapid depressurization. That feature was not documented in the manuals.", 'normal', 'crew'),

 ('k1', "There is one more finding, about a recording that does not exist. The cockpit voice recorder on this airplane is designed to record at least two hours. Its recovered audio began at eighteen thirty-one, more than an hour after the airplane landed.", 'normal', 'cvr'),
 ('k2', "The airline's manual says crews should pull the recorder's circuit breaker after an accident. That did not happen. By the time maintenance personnel reached it, the audio from the accident flight had been overwritten. There is no cockpit voice transcript.", 'normal', 'cvr'),

 ('l1', "Now the probable cause. The NTSB determined it to be, quote: the in-flight separation of the left M-E-D plug due to Boeing's failure to provide adequate training, guidance, and oversight necessary to ensure that manufacturing personnel could consistently and correctly comply with its parts removal process.", 'normal', 'cause'),
 ('l2', "The process, the NTSB adds, was intended to document and ensure that the securing bolts and hardware removed to facilitate rework were reinstalled.", 'normal', 'cause'),
 ('l3', "Contributing to the accident, the NTSB says, was the FAA's ineffective compliance enforcement surveillance and audit planning activities, which failed to adequately identify and ensure that Boeing addressed the repetitive and systemic nonconformance issues associated with its parts removal process.", 'normal', 'cause'),
 ('l4', "We want to be careful here. We are reporting what the NTSB determined, in its words. The NTSB's job is to find the probable cause, and to prevent the next accident.", 'normal', 'cause'),

 ('m1', "As a result, the NTSB made eleven recommendations to the FAA and eight to Boeing, and reiterated four earlier recommendations to the FAA, and one to industry groups.", 'normal', 'recs'),
 ('m2', "To the FAA, among others: fix its surveillance and records systems, keep compliance records older than five years, and convene an independent panel to review Boeing's safety culture.", 'normal', 'recs'),
 ('m3', "To Boeing: keep certifying a design enhancement for mid exit door plugs, issue a service bulletin to retrofit airplanes already flying, rewrite the parts removal instruction, and build a structured on-the-job training program.", 'normal', 'recs'),
 ('m4', "The NTSB says that enhancement, if the FAA certifies it and Boeing implements it, will help ensure a plug is completely closed after it has been opened or removed.", 'normal', 'recs'),
 ('m5', "The day after the accident, January sixth, the FAA issued an emergency airworthiness directive prohibiting further flight of all Boeing seven thirty-seven nines until their plugs were inspected. It affected one hundred seventy-one airplanes.", 'normal', 'recs'),

 ('n1', "What remains open? The NTSB says it could not assess Boeing's safety culture in this investigation. It says the plug design enhancement still depends on FAA certification and Boeing's implementation. And the NTSB's recommendations are addressed to the FAA and Boeing.", 'normal', 'end'),
 ('n2', "Flight twelve eighty-two ended with a safe landing in Portland. The NTSB's final report is public, and every source we used is in the description.", 'normal', 'end'),
 ('n3', "Every crash leaves a record. In this one, the NTSB says, a record was never generated. This is LAST CONTACT.", 'normal', 'end'),
]
