# GROWTH RULES — all channels (owner 2026-11-28)
Source: YouTube Help Center / Creator Insider (Todd Beaupré, Sep 2026) / YPP policy + our own YouTube Analytics (28 days).

## What our numbers say
- 85–97% of our views come from the **Shorts feed**; long videos get almost nothing from Home/Suggested. The fastest growth lever is turning Shorts viewers into long-video viewers and packaging long videos better.
- New channels get tested on non-subscribers in the first hour; if nobody clicks AND watches, impressions stop. One weak video does not hurt the channel — repeated ignored videos do.

## Every long video
1. The promise of the title/thumbnail is paid off in the first 30 s (show it, don't tease it). No slow intros, no logo stings longer than 2 s.
2. Length follows the story: for channels under 10k subs aim for **10–15 min**; 30–50 min episodes are not watched (retention 14% at the halfway point on NMTK).
3. Original script with a clear thesis + analysis + sources. Vary structure and visuals between episodes — YouTube's "inauthentic content" policy (Jul 2025) demonetizes whole channels for "templated, mass-produced" videos with minimal variation. No still image on screen > 6 s; use maps, diagrams, timelines, real footage.
4. Title ≤ 70 chars, the plain topic keywords (who/what) in the first 5 words; title and thumbnail complement each other, never repeat the same words.
5. Make 2–3 thumbnail variants for Test & Compare (YouTube picks the winner by WATCH-TIME share, not CTR).
6. Description: 2-line summary, chapters, sources. Tags barely matter.
7. Realistic AI reconstructions of real people/events → tick "altered or synthetic content". Plain AI narration needs no label. Never generate a real person's face with AI.

## Every Short
- Standalone: number / famous name / paradox in second 0, payoff at the end, 20–40 s. A steady daily flow matters more than volume (Shorts older than ~30 days fade).
- Cut Shorts FROM the long video and name the long topic, so the Shorts → long path exists ("related video" link is set in Studio).

## Thumbnails (all channels)
- ONE focal point a phone viewer gets in 0.5 s: a human face with a strong emotion, or one iconic object. Max 3 big words. High contrast, warm/saturated colours beat dark empty scenes.
- Not the same template every time (inauthentic-content risk) — rotate 3–4 layouts.
- Never AI-generated faces of real people; real photos only (government releases, archive), AI may only relight/extend.

## Variety & promise (all channels) — owner 2026-11-28: "the same clips and graphics keep coming out, and it is not clear what the title has to do with it"
Audit of the last 4 long videos per channel found the same problem everywhere: one stock clip cut into dozens of slices (COLD WARRANT 027: one aircraft clip = 49% of the video; RELEASED IN FULL 021: the same 5-second Capitol shot 61 times, the same Capitol clip in 17 episodes), the same document page shown 12 times (SWORN 023), the same code-generated music bed in every episode, one thumbnail template for months, the same opening line ("<Date>, twenty twenty-six.") and the same chapter names, and titles promising something that is not on screen (CW 026 "gunfire" with no gunfire shot; SWORN 024 Meng Wanzhou on the thumbnail although she was not on trial; HOTFIX "GTA 6 mode" with GTA in 4% of the footage).
**Hard gate — run on every finished long video AND Short before scheduling:**
`python3 tools/cinema/variety_check.py <final.mp4> --ledger variety_ledger.json --episode <id>` (commit `variety_ledger.json`). It hashes the picture once per second: `repeat_share` ≤ 0.15 (the same clip moment/still/page shown again), `top_visual` ≤ 0.12 (one picture dominating), `cross_share` ≤ 0.10 (pictures from the previous episodes). FAIL → fix the edit (more sources, different moments) and re-run; never schedule a FAIL. Put its JSON line in the run report.
**Picture:**
- ≥ 25 distinct footage/image sources for a 10+ min video (≥ 30 for 15+ min). Order more footage early instead of stretching what you have.
- No source > 10–15% of the runtime; never wrap a clip back to its start; no round-robin over a small fixed pool; pick moments at random among unused ones.
- A clip/still used in any of the previous 5 episodes: ≤ 10 s in the new one. Generic stock (Capitol, courthouse, aircraft, city skyline, military jets): ≤ 20 s per video in total.
- The same document page/photo at most twice per video — show the next page, a different crop of a different line, or another document.
- Graphics: no card type more than ~12 times or 8% of runtime; nothing holds still > 6 s.
- IN-SCENE HANDLE (owner 2026-11-29: "just write our YouTube user"): in 3D/composited scenes with a natural surface for signage — airport billboard, hangar wall, terminal screen, ground vehicle, building sign, a TV in the background — put THIS channel's YouTube @handle (listed under "This channel") as if it were a real ad: correct perspective, lighting and wear, readable at phone size for 1–3 s, about once per 3–5 minutes. NEVER on the aircraft/vehicle/person/document the story is about, never on evidence, never in a way that looks like part of the real event.
- SUPER-REALISTIC (owner 2026-11-28): every 3D model / AI picture must show THE specific thing — correct model/type and its real markings (airline livery and logo, ship name and hull number, police/army insignia, company branding, the real building). A UPS crash shows a UPS MD-11, not a white airliner. Generic white/placeholder models are banned; if it cannot be made convincingly, use real photos or footage instead.
**Sound:** never generate the music bed in code (fixed chords/seed = the same track every episode). Use `tools/cinema/library/music_*` (6 moods × several tracks), choose by mood, and keep `used_music.json`: a track used in the last 4 episodes of this channel is not used again.
**Packaging and structure:**
- Thumbnail: rotate at least 3 layouts; never the same layout + accent colour twice in a row, never the same wording pattern within 5 episodes. Never AI-drawn documents (garbled text looks fake) — real crops only. Only show a person's face if the video is about THEM.
- Opening line and title formula: not the same pattern as the previous long video (no "<Date>, twenty twenty-six." twice in a row). Chapter titles used in the last 5 episodes are not reused.
- PROMISE: the person/object/event named in the title or shown on the thumbnail is ON SCREEN and named within the first 30 s; backstory ≤ 60 s before the promised thing. If the footage for a promised moment does not exist (e.g. "gunfire"), change the title — do not promise it.
- A remake of an old episode gets a new title, thumbnail and opening, and the old video must be hidden before the remake is scheduled.

## Voice (all channels) — owner 2026-11-28: work HARD on intonation, pace and pronunciation; every channel has its OWN voice
Engine: Chatterbox **Turbo** on the office PC / relay since 2026-11-28 (≈4.5× faster than the old Chatterbox, same quality). Never ElevenLabs for the English channels.

**Own voice per channel (never borrow another channel's voice):** use exactly the voice listed under "This channel's voice" below. Chatterbox voices are named reference clips (relay spec `"voice": "<name>"`); Kokoro fallbacks are channel-specific blends — the first (largest) voice of a blend is reserved for that channel. A new channel gets a new voice that is checked against all existing ones.

**Intonation (read the script aloud in your head before voicing):**
- Tag every paragraph with a tone: ~25% "hype" (reveals, numbers, verdicts, twists), ~15% "calm" (context, aftermath, sad facts), rest "normal". Never a whole video in one tone.
- Write for the ear: short sentences, vary sentence length, questions where the viewer would ask one, the key word at the END of the sentence. Commas where a speaker breathes; no semicolons/parentheses/colons in narration.
- Turbo understands a few sound tags — `[sigh]` `[chuckle]` `[gasp]` `[clear throat]` — at most one per minute, only where a human narrator would really do it.
- After voicing, LISTEN-CHECK by measurement: pitch variation ≥ 4 semitones, loudness range ≥ 6 LU; a flat take is re-voiced with more hype/calm contrast, not shipped.

**Pace:** long narration 150–165 wpm, Shorts 160–180 wpm. Never speed long narration up with atempo to fit a duration — cut words. No silence > 0.6 s inside narration except one deliberate beat before a reveal. Sentence gaps 0.3–0.45 s.

**Pronunciation:**
- Numbers, dates, money and units are written OUT in words in the TTS text ("twenty twenty-four", "fifty billion dollars", "forty percent").
- Every name, place, brand or foreign/rare word gets a phonetic respelling in the TTS text the first time it is unclear, e.g. `Jaquan` → `Jay-kwahn`, `Huwaitat` → `Hoo-why-tat`, `Riyadh` → `Ree-yahd`; keep the real spelling in subtitles/titles. Keep a per-channel list in `voice_lexicon.md` (word → respelling) and reuse it every episode.
- Acronyms: letters with hyphens when spelled (`F-B-I`), as a word only if people say it as a word (NASA).
- Check the Whisper QA report: any line with similarity < 0.86 or a misread name is re-voiced before rendering.

## This channel
- VARIETY FIX (audit 2026-11-28): every episode 007–011 opens with ~40 s of the same white 3D plane + "<Date>. <time>, <place>." and the same title/how/status cards (RUNBOOK §structure) → second 0 = a real NTSB clip or photo of THIS flight, 3D cold open ≤ 15 s, the first line must not start with a date. Thumbnails: all 6 = the same "ntsb" template (tools/thumbkit/STYLE.md) — rotate 3 (ntsb / evidence document / real photo solo), never a white 3D plane two episodes running. Music 004–007 = the same synth bed → tools/cinema library, seed by episode number, used_music.json. NO REMAKES (owner 2026-11-28): only new cases; when nothing fresh, a mysterious/unexplained NOT worn-out aviation story. 3D aircraft = correct type + the operator’s real livery (UPS story = UPS plane), never a plain white model; otherwise real photos/footage.
- Fresh incidents first: crashes ≤ 7 days old with an NTSB preliminary are what the niche watches now (competitors 0.3–2 M views); evergreen classics second.
- Thumbnails: the aircraft at the critical moment + a RED CIRCLE on the failure point + 2–4 words or a plain question ('WHAT HAPPENED?'). Less HUD/telemetry text — it is unreadable on a phone.
- MONETIZATION PUSH: channel is 4 weeks old; first goal 1,000 subs via Shorts (1–2/day, best-first by the HOOK scorecard), each Short linked to its long.
- IN-SCENE HANDLE: this channel's YouTube handle is @lastcontactfiles — use exactly this text for in-scene signage (see Variety & promise).

## Voice
- This channel's voice: Chatterbox Turbo, relay voice "lc" (=lc_a), calm male; Kokoro fallback ONLY this blend: am_echo:0.6+am_liam:0.4. Do not use any other channel's voice.
- Voice audit 2026-11-28: long narration too calm (pitch variation 3.2). Use tone "hype" for the emergency moments (engine failure, impact, the mayday call) on ~25% of paragraphs; keep context calm. Target 150–165 wpm, no pause > 0.6 s.
