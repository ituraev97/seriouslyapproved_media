# Sources — EP 019: NTSB UPDATE, DCA midair collision (PSA 5342 / Army PAT25), recommendations status, Dec 2026
Primary (NTSB, public): final report AIR-26-02 (Jan 27, 2026) https://www.ntsb.gov/investigations/AccidentReports/Reports/AIR2602.pdf — local text /tmp/w/air2602.txt
- Collision ~2048 EST, 0.5 mi SE of DCA; 2 pilots + 2 FA + 60 pax + 3 Army crew = 67 — report/investigation page DCA25MA108
- 2047:42 "PAT two five pass behind that C-R-J"; 0.8 s PTT blocked words; 2047:44 reply "aircraft in sight, request visual separation"; 0.84 nm; airplane crew detected helicopter ~1 s before impact — §1.1 (p.~7-9), Exec summary
- Probable cause / contributing factors / 74 findings — Exec summary, investigation page What We Found
- 50 recs: 33 FAA, 8 Army, 5 DOW PBFA, 2 DOT, 1 DOT OIG, 1 RTCA; urgent A-25-1/A-25-2 on Mar 11 2025; FAA removed Route 4 segment Mar 14 2025; A-25-1 Closed—Exceeds Recommended Action (May 2 2025); A-25-2 Open—Acceptable Response — Exec summary "What We Recommended" + footnote 2
- ADS-B Out/In definitions; ADS-B Out required since Jan 1 2020; ADS-B In not required, FAA encourages/incentivizes — §1.4.3 / ADS-B section (report text lines ~2566-2645)
- ADS-B In simulation: alerts 59 s and 35 s before collision ("Traffic, 12 o'clock, low, three miles, descending"), 40 s and 16 s before the TCAS TA; ForeFlight sim 48 s; helicopter tablets not monitored, helmets could not receive aural alerts — §1.11.6
- ACAS Xa ~8 s earlier; lowering alert altitude → >90 % lower risk — Exec summary
- Helicopter ADS-B Out not broadcasting (improper settings at installation); 8 of 25 12th Battalion helicopters no recent history — Exec summary, §1.11.7
- Route 4 max published altitude 200 ft; ~75 ft vertical separation at 200 ft over east shoreline — §2 analysis (report lines ~10660, 13523); last radio altitude 278 ft — §1.1; helicopter pilots observed barometric altitude ~100 ft lower — analysis
- ASIAS: 15,214 / 85 occurrences Oct 2021–Dec 2024 — §1.14
- LC controller radio 49 % of 17:59 min, 60 % of last 2 min; combined helicopter+local control — §1.7
- Docket >19,000 pages — Chair's foreword
Post-report (attributed):
- NTSB letter NR20260226 (Feb 26 2026) "not fully responsive to the NTSB's recommendations"; "a few" — https://www.ntsb.gov/news/press-releases/Pages/NR20260226.aspx ; AVweb Feb 27 2026 (House did not advance ROTOR Act Feb 24; two-thirds suspension) https://avweb.com/flight-safety/ntsb-alert-act-fall-safety-recommendations/
- Nov 24 2026: Chairwoman statement, Army must implement recs before resuming helicopter training flights — Washington Examiner https://www.washingtonexaminer.com/policy/defense/4814683/ntsb-safety-army-training-flights-dca/
- Dec 3 2026: "47 of the 50 … not yet implemented" (NTSB count as reported), quote "We shouldn't be at the point…" — KWCH https://www.kwch.com/2026/12/04/tone-deaf-ntsb-chairwoman-army-attempt-resume-dc-training-flights-before-safety-measures-pass/
- Dec 10 2026: Senate unanimously passed revised ROTOR Act — Senate Commerce release https://www.commerce.senate.gov/press/rep/release/senate-unanimously-approves-bipartisan-bicameral-rotor-act/
- Dec 14 NTSB media advisory (briefing Dec 15, 2 p.m. ET: Chairwoman, Member Chapman, Families of Flight 5342) https://www.ntsb.gov/news/press-releases/Pages/nr-20261214.aspx
- Dec 15 briefing quotes, ADS-B In by end of 2031, NDAA FY2027, 7 House Democrats' letter, no standalone vote on schedule — AVweb https://avweb.com/aviation-news/ntsb-families-push-for-rotor-act-passage/
- NTSB YouTube (US govt, public domain): Media Briefing Dec 15 2026 srf0vuMA62M; DCA briefings 1-5, B-roll, hearing, board meeting, animations (ids in clips.json)

## Verified in this run (2026-12-18)
- NTSB news release NR20260226 (Feb 26 2026): letter to leaders of House Armed Services and T&I committees signed by the chairwoman + board members Graham, Chapman, Inman; quote "...as it is not fully responsive to the NTSB's recommendations"; "would address a few of our recommendations"; key provisions fall short incl. ADS-B In requirement. — fetched
- NTSB media advisory nr-20261214: briefing Tue Dec 15 2026, 2 p.m. ET, 6th floor NTSB HQ; chairwoman, Member Chapman, representatives of the Families of Flight 5342. — fetched
- AVweb (via WebFetch, Dec 2026): quotes "We cannot leave this on the cutting room floor" / "We can't leave this to chance. This has to be done."; ADS-B In by end of 2031; portable receivers; NDAA FY2027; 7 House Democrats letter Friday asking for separate vote; standalone vote not on House schedule as of Tuesday afternoon. AVweb gives no cost statement -> cost clause removed from f2.
- NOT re-verified this run (sources blocked from the sandbox): KWCH (Dec 3/4 interview, 47 of 50), Senate Commerce Dec 10 release, AVweb Feb 27 article (Feb 24 House vote). Attributed in the script and on screen.
- Footage (NTSB YouTube, public domain): srf0vuMA62M (Dec 15 briefing; only the chairwoman crops are used, family members and held photos cropped out), 2699dI2czOk, _obibHEafLo (hearing), eQbnkoVcTuI, mZha6unlWZU, FLqp1ZDVT7Q (B-roll), eNEY7rBDlOg, d860IiUhaWo (briefings).
- Independent fact-check: factcheck.md (22 items; all applied except e4 optional wording and a1/g5 optional). Lines c5, c8, c9, f5 dropped (length/unverified).

## Publish result (2026-12-18)
- Long: https://youtu.be/KjRtc5lmkTQ (relay run lc-019-long2, publishAt 2026-12-18 19:00Z = 14:00 ET, thumbnail step ok). Run lc-019-long was REJECTED by the relay packaging gate (not uploaded); re-requested with a title naming the flights and packaging_ack.
- Shorts: goZbkqstLTM (09:00 ET), mAcKttr905g (17:30 ET trailer).
- Not re-verified in this run: KWCH (47 of 50), Senate Commerce Dec 10 release, AVweb Feb 27.
