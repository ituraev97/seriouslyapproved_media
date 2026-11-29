# LAST CONTACT — production runbook (episode = 15-min long video + Shorts + TikToks)

> - **CHATTERBOX TURBO EVERYWHERE (owner 2026-11-29) — overrides every Kokoro line below and in the tools:** every voice of this channel (long, Shorts, TikTok, quiz, sleep) is Chatterbox Turbo through the TTS relay with this channel's own voice **`lc`**. Kokoro is retired. Order the voice as soon as the script is final: `python3 tools/cinema/tts_client.py request-spec <RUN> spec.json --creds /tmp/drive_creds.json --voice lc --hint "<names>"` (spec = {"<out_key>": {"lines": [...], "names": ["l_00.wav", ...], "tones": ["calm|normal|hype", ...], "tempo": 1.0}}; Shorts/TikTok tempo ≤ 1.10, sleep/long ≤ 1.0), keep building, then `python3 tools/cinema/tts_client.py wait <RUN> <workdir> --creds /tmp/drive_creds.json --timeout 5400` → 48 kHz wav per line in the order of `names`; feed those files into the existing mixing/timing steps instead of the Kokoro synth call. Turbo returns a TikTok/Short in ~5–15 min, a long in ~1–2 h. Drive creds: Projects doc `claude/google-drive-oauth.md` → /tmp/drive_creds.json (never into git). If the relay fails or times out: move the post to the next slot and say so — never fall back to Kokoro.


> **LATEST OWNER DECISIONS — read first, they override older sections below (2026-11-24)**
> - **NO REMAKES (owner 2026-11-28: "why remake? make new videos").** The remake queue in `lastcontact/remakes.json` is cancelled — every long run makes a NEW case. Never re-upload a published case.
> - **TOPICS (owner 2026-11-28):** fresh NTSB cases first. When nothing fresh has official material, take a MYSTERIOUS / unexplained aviation story that is NOT worn out: disappearances, never-solved crashes, strange final transmissions, ghost flights, bizarre near-misses — U.S. or worldwide, with an official report (NTSB, BEA, AAIB, ATSB, TSB, ICAO) or solid archival sources. Before choosing, search YouTube for the case: if big channels already have several videos > 500k views on it (MH370, Payne Stewart, Tenerife, Air France 447, Germanwings…), skip it unless we have a genuinely new official angle. Facts rules unchanged: no speculation presented as fact, open questions phrased as questions.
> - **SUPER-REALISTIC AIRCRAFT (owner 2026-11-28: "white 3D models are not OK — if it is about the UPS plane, show the UPS plane"):** the aircraft on screen must be THE aircraft: correct type AND the operator's real livery (colours, cheatline, tail logo, titles, registration from the report) — see "3D aircraft models → Liveries". If the exact type or livery cannot be made convincingly, use REAL photos/footage of that aircraft/type instead of 3D. Plain white or "clean" generic models are banned. 3D cold open ≤ 15 s; second 0 = a real clip or photo of THIS flight/aircraft.
> - Thumbnails v6 (section "Thumbnails v6" near the end): thumb_A and thumb_B are made with `tools/thumbkit/thumbkit.py` + AI pictures from `tools/img_client.py` (request them at the START of the run); only thumb_C uses this channel's old generator. Every run must at least request the AI pictures; if they do not arrive in time, say so in the report.
> - EMOTION FIRST: every thumbnail shows a strong emotion (rage, shock, fear, disbelief) — never a calm face; the AI may only re-light a real face, never change it.
> - Promise rule + subtitles + minimal bleeps (section "Promise, clips & subtitles" at the end).
> - VOICE PACE (owner 2026-11-24: "the voice speeds up and talks too fast"): long-form narration is NEVER sped up — `speed`/`tempo`/`tempos` ≤ 1.0 for the long video (the relay now clamps long-form to 1.0 and Shorts to 1.10). Target 150–165 words per minute: budget ≈ 155 words per minute of narration when you size the script, short sentences, commas where a speaker breathes; do not cram to hit a duration — cut words instead.


Owner speaks Russian: all reports to him in Russian. Channel bible: Projects doc `claude/last-contact-bible.md` (read first).
Reference episode: `lastcontact/episodes/002-21air7598-miami/` (published 2026-11-14, https://www.youtube.com/watch?v=_M1-RE_wTyw).

## IDEAS FROM DASHBOARD — owner decision 2026-11-28 (applies to every topic choice)
Before choosing a topic, read `ideas/next.md`. It is rewritten every morning by the owner's analytics dashboard from this channel's
YouTube/Metricool numbers, competitor videos that are breaking out right now, and fresh news. Take the highest-priority idea that fits
this channel's rules, sourcing/fact standards and available footage (P1 first). If none fits, choose as usual and say in the run report
which idea was skipped and why. The idea is the TOPIC only — research, script and visuals stay our own; never copy a competitor's video.
ALWAYS follow `ideas/growth.md` (growth rules: packaging, thumbnails, length, voice — owner 2026-11-28; it overrides older thumbnail/length lines of this file where they conflict).
Also follow `ideas/playbook.md` (weekly HOW-TO: length, hooks, title formulas, thumbnails) where it does not conflict with this runbook.
SOUND & FINISHING: use the Doc Cinema kit in `tools/cinema/` (read tools/cinema/RULES.md) — real-recording sound library, five-layer sound design from an events.json log (sound_design.py), eased moves on stills, film finish and intentional transitions (look.py). Never synthesize drones/hits in code. Put tools/cinema/library CC BY credits (credits.txt) in the description.
After publishing, append one line to `ideas/used.md`: `<idea id> | <date> | <published title>`.

## Shorts: cadence + hook rules — owner decision 2026-11-23 (OVERRIDES every other YouTube Shorts count/slot: the old "3 per day" of this file, the root SERIOUSLY APPROVED RUNBOOK's 3/6 per day and the bible)
Evidence (Metricool, 2026-10-23 → 11-22): 81 YouTube Shorts here got a median of 15 views with a median average view duration of 4 s. The three "The U.S. Approved a …" patent Shorts passed 1000 views (1210, 1041, 1014) but were watched only 1–2 s on average — feed impressions swiped away, which teaches YouTube to stop showing the channel. The NTSB aviation Shorts since Nov 14 have a higher floor (Nov 16–22 median 54 vs 12–13 before; Learjet 60 286 views, 13 s watched), and on TikTok aviation (1019, 811) beats patents (~92–330).
- **Cadence: 1–2 YouTube Shorts per day, never more.** The run still cuts its usual candidates (3 per day in vert.py), scores each with the scorecard below, and schedules only the best 1–2 per day on YouTube at 09:00 and 17:30 ET (≥ 6 h apart, different visual templates). On a long-video day (Mon/Wed/Fri/Sat) the 17:30 Short is a trailer for that day's long video (last line "Full story on the channel."). A candidate not used on YouTube may be extended to 61–90 s and used as one of the TikToks; **TikTok stays exactly 3 per day at 10:00, 15:30, 20:00 ET.**
- **Topic priority:** aviation/NTSB Shorts first. Patent Shorts ("The U.S. Approved a …") stay allowed — nothing is paused — but only with a real payoff that holds viewers (what it does / why it was approved / what happened to it, paid in the last 2–3 s); a patent Short that is only a name + drawing does not pass the scorecard.
- **Scorecard — a Short goes on YouTube only if it scores ≥ 7/10:** Hook 0–4 (the first second has a hard number, a famous name/brand or a paradox question, on screen AND spoken); Payoff 0–3 (the hook's promise is paid in the last 2–3 s: a reveal, a number, a twist); Freshness 0–2 (new story/angle, not the same template as yesterday's Short); Clarity 0–1 (understandable with sound off). Below 7 → rewrite the hook/cut and re-render; write each Short's score in the owner report.
- **Hook rules:** second 0 = the most surprising sentence — no logo, no title card, no "In 2008…" slow start; on-screen hook ≤ 7 words, large, centred in the upper third. Titles ≤ 60 chars + #shorts, formulas that won: [number] + [stakes] ("638 Gang Arrests in 179 Cities…"), [famous name] + [unexpected fact] ("The Wolf of Wall Street Still Owes…"), "Why/How did…?" + paradox ("How Did a Japanese Destroyer Lead U.S. Bombers to Its Own Carriers?").
- **Banned openers/titles:** quizzes ("Name this X in 3 seconds"), plain recaps of old cases with no number or famous name, "Here's what happened…", "Did you know…".
- **Length 20–40 s, hard cap 50 s.** End on the payoff and cut; no outro card longer than 1 s; a loopable last line is a plus.
- **Template rotation:** at least 3 visual templates (footage-led, document/number-led, map/timeline/3D-led); never the same one two days running.
- **Watch-time check:** a Short with average view duration < 5 s after 48 h = that hook style is dead; do not repeat it.
- **Weekly review every Monday:** read the last 7 days of YouTube Shorts analytics in Metricool (views + avg view duration), list top 3 / bottom 3, and add one line "what won" to this section — repeat the winners' hook pattern, drop the losers'.

## Real footage via relay — owner decision 2026-11-23 (OVERRIDES the rules below where they differ)
The cloud sandbox cannot reach youtube.com; a relay on the owner's server downloads clips from YouTube (or any yt-dlp URL: archive.org, C-SPAN, …) and hands them over through Google Drive folder "FOOTAGE RELAY". Client: `tools/footage_client.py` (stdlib only; read its docstring).
- Creds: Projects doc `claude/google-drive-oauth.md` → `/tmp/drive_creds.json` (keys client_id, client_secret, refresh_token). Never into git.
- Find candidates with the YouTube Data API (`claude/yt_research.py`, key in `claude/youtube-api-key.md`): search the exact accident + "NTSB", NTSB/FAA channels, news reports. Pick timestamps from titles/descriptions/chapters/transcripts where available.
- `clips.json` = `[{"name","src":"<youtube id or URL>","start":"M:SS","end":"M:SS"}]`, ≤ 40 clips, ≤ 90 s each.
- Request EARLY (right after research): `python3 tools/footage_client.py request <RUN> clips.json --creds /tmp/drive_creds.json` (RUN = e.g. lc-007-<date>), keep working (script, TTS, 3D), then `python3 tools/footage_client.py wait <RUN> /home/claude/av/mia/relay --creds /tmp/drive_creds.json --timeout 1800`. No answer in 30 min → continue without (DVIDS/NTSB photos/3D as before) and note it in the owner report.
- Source priority: (1) official/public-domain — NTSB media briefings and accident animations (NTSB YouTube = US government, public domain), FAA, US military/DVIDS, official ATC audio releases; (2) news reports of the exact accident (short clips, with our commentary — fair use) and manufacturer/airline official statements.
- NEVER: movies/TV dramas (Air Crash Investigation / Mayday reconstructions are copyrighted TV — never), other YouTubers' videos, victims' faces or bodies, gore, crash-moment footage showing people dying.
- **Real footage 60–70% of runtime (owner decision 2026-11-26: as close to "almost all real" as the material allows; hard minimum 55%).** Graphics, cards and 3D only for: the cold open/3D reconstruction of the key moment (data the footage cannot show), documents (NTSB report pages, CVR/FDR summaries, METAR), maps/timelines, and short bridges between clips (≤ ~20 s each). Before building, compute the share from segs.json (clip + photo seconds / total) and print it; below 55% → request more clips or swap card segments for footage/photos before rendering. Report the share to the owner.
- **Where the footage comes from (use ALL of these, in this order, every episode):**
  1. Relay (YouTube/yt-dlp): NTSB YouTube channel (media briefings, on-scene B-roll, investigator updates, accident animations, board meetings — US government, public domain, any length); FAA channel; airport/agency press conferences where an official speaks (fire-rescue, airport director, police PIO — use as speaker quotes); C-SPAN / congressional hearings on the accident or safety issue; archive.org (older accidents: NTSB board meetings, news archives).
  2. News reports of the exact accident (local TV affiliates, AP, Reuters video) — short cuts with our commentary.
  3. DVIDS (API key in the bible): same aircraft type, the airport, ATC towers, firefighting/rescue drills, runways, weather.
  4. NTSB photos (PDF figures, docket), FAA diagrams, NASA/Wikimedia Commons PD/CC video and photos of the type and airport.
  Request 30–40 clips per episode (relay limit 40 × 90 s), enough to cover 9–10 minutes of picture.
- Clip lengths: public-domain government footage (NTSB, FAA, DVIDS, NASA, official hearings) may run as long as it is relevant (still cut every ~6–15 s for pace); non-government news footage ≤ ~12 s per cut and ≤ ~45 s from one outlet's report in total; mostly muted under narration, original audio only for short key quotes (≤ 15 s, speaker named on screen); on-screen source label on every clip ("NTSB MEDIA BRIEFING", "NEWS REPORT · <outlet>", …); list all footage sources (title, channel, URL) in the description and sources.md.
- LOOK at every received clip (contact sheet with exact `-ss` timestamps) before using it; drop anything that breaks the NEVER list.

## Voice = Chatterbox via TTS relay — owner decision 2026-11-23 (overrides "Voice (current)" in Environment and pipeline step 4)
Why: long videos are the weak spot (median 32 views) and the Kokoro narrator is the clearest "AI" tell. Chatterbox with the channel's own calm male voice (`lc`) runs on the owner's server, ~3–5 h per episode, so a run publishes the episode whose voice was ordered in the PREVIOUS run, and writes + orders the next one.
Tools: `tools/lc_voice.py` (wraps `tools/tts_client.py`; read both docstrings). Creds = the same `/tmp/drive_creds.json` as the footage relay. RUN id = `lc-<NNN>` (episode number).

**Run order:**
1. **Publish the voiced episode.** If the newest `lastcontact/episodes/NNN-slug/` has `VOICING` in its folder (a file with the RUN id), check `python3 tools/lc_voice.py status lc-NNN --creds /tmp/drive_creds.json`.
   - `ready` → setup, copy that episode's script.py (and research.md/sources.md) into /home/claude/av/mia, `python3 tools/lc_voice.py fetch lc-NNN /home/claude/av/mia --creds /tmp/drive_creds.json`, get the relay footage (`footage_client.py wait lc-NNN …`, clips stay 7 days), then pipeline steps 4–17 as usual (`tts.py` must not voice any line — if it does, the text changed after ordering: mixed voices, say so in the report). Delete `VOICING` in the commit.
   - `pending` (server still working) → build this run's episode with Kokoro (old flow, steps 1–17) so the schedule never slips, and keep `VOICING` for the next run.
   - `failed` or older than 72 h → build it now with Kokoro, delete `VOICING`.
   - No `VOICING` episode (first run after this change) → old flow with Kokoro for today.
2. **Write the next episode** (topic choice, research, script.py, independent fact-check with all fixes applied). Its LINES are final after the fact-check.
3. **Order its voice:** `python3 tools/lc_voice.py request lc-NNN lastcontact/episodes/NNN-slug/script.py --creds /tmp/drive_creds.json --hint "<airline, airport, aircraft type, place names>"`; order its footage (`footage_client.py request lc-NNN clips.json`). Commit script.py + research.md + sources.md + a `VOICING` file (content: lc-NNN) to main. Do NOT build it now.
**Writing for Chatterbox:** spoken text uses real spellings (no respellings; put names in `--hint`), numbers as words, short sentences; "!" only on real reveals; per-line speed still works (it becomes tempo); keep the pause column as before. ~2,300 words → ~15 min.

## Schedule (owner decision 2026-11-14)
- 4 long videos per week, ~15 min each (14:30–15:30 min of narration): Mon, Wed, Fri, Sat at 14:00 America/New_York.
- YouTube Shorts: 1–2 per day (20–40 s), the best-scoring of the day's candidates (owner 2026-11-23, see "Shorts: cadence + hook rules" at the top) + 3 TikToks per day (61–90 s), every day. Each run schedules Shorts/TikToks for its own day AND the following days until the next run day (Mon run → Mon+Tue, Wed → Wed+Thu, Fri → Fri, Sat → Sat+Sun).
- Default ET times: Shorts 09:00, 17:30 (trailer on long days); TikTok 10:00, 15:30, 20:00. Check getScheduledPosts first and avoid occupied slots. Ignore old SERIOUSLY APPROVED draft posts (draft=true, private) but do not publish next to them in the same minute.

## Accounts
- YouTube LAST CONTACT, channel UCt8DhOqdA0YRC0WzLIyuekA (not phone-verified → never pass videoThumbnailUrl; send thumbnails A/B/C to owner via SendUserFile).
- TikTok @lastcontactfiles. Metricool brand blogId 7805767.
- YouTube: type video/short, privacy public, category EDUCATION, madeForKids false, isAiGeneratedContent false (never set AI labels). TikTok: PUBLIC_TO_EVERYONE, isAigc false, autoAddMusic false.

## Topic choice (every run)
1. Freshest U.S. accident/incident WITH official material: NTSB investigation pages (ntsb.gov/investigations), NTSB press releases/investigative updates, preliminary reports (ntsb.gov/investigations/Documents/<ID> Prelim.pdf), CAROL/docket (data.ntsb.gov), FAA statements (faa.gov/newsroom/statements/accident_incidents).
2. Demand check: `claude/yt_research.py` (YouTube Data API key in `claude/youtube-api-key.md`), last 7–30 days.
3. No repeats: `lastcontact/used_cases.json`. A big case may get a follow-up ("NTSB update") when new official info appears.
4. Fallback on quiet days (owner 2026-11-28): a mysterious / unexplained, NOT worn-out aviation story (see LATEST OWNER DECISIONS → TOPICS) with an official final report or solid archival sources. Never a remake of our own published case.

## Rules (mandatory)
- Facts only from official sources; media only as "according to". Every number in sources.md. "Preliminary" until final report. Never state or imply cause/blame before the NTSB final report; open questions phrased as questions.
- No victims' names/photos, no bodies, no vehicles/places of death up close, no LiveATC audio, no other channels'/TV video, no media/social/local-police photos.
- Footage not of the event → label "FILE FOOTAGE · <what> · DVIDS" (never pass it off as the event). 3D → label "RECONSTRUCTION FROM NTSB … DATA · MOTION BETWEEN DATA POINTS INTERPOLATED".
- Independent fact-check by a separate agent BEFORE final TTS/render: every spoken line, on-screen text, title, thumbnail words. Apply all FIX items.
- Thumbnails: arrow/circle only on a meaningful detail; never crop in victims' vehicles/labels; never mirror images with text.

## Environment (verified 2026-11-14)
- Reachable: ntsb.gov, data.ntsb.gov, faa.gov, whitehouse.gov, aviationweather.gov, api.weather.gov, api.dvidshub.net (key-6ae3182ef3840), USGS basemap/elevation (basemap.nationalmap.gov export endpoint, max cached zoom 16 — use `export?bbox=…&bboxSR=3857&imageSR=3857&size=4096,4096`), raw.githubusercontent.com (OurAirports runways.csv), api.adsb.lol (live only, no history), flickr.com pages (but live.staticflickr.com returns 429 to the cloud — take NTSB photos from report PDFs via `pdfimages` and from ntsb.gov PublishingImages).
- Blocked: youtube.com (→ real footage only via the relay, see top), FlightAware/FR24/ADS-B Exchange/OpenSky (also licence issues — do not use), NOAA NCEI.
- Kokoro: `pip install --break-system-packages kokoro-onnx soundfile scipy brotli`; models from github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/{kokoro-v1.0.onnx,voices-v1.0.bin} into /home/claude/models.
- Voice: Chatterbox `lc` via TTS relay (see "Voice = Chatterbox via TTS relay"). Kokoro fallback: `am_puck:0.7+am_echo:0.3`, speed = per-line speed ×1.0 (keep it: it is part of tts.py cache file names).
- Chrome + Playwright preinstalled; three.js via npm. SwiftShader WebGL: ~0.3 s/frame for 3D at pixelRatio 0.7, ~0.1 s for cards.

## Setup (fresh container)
```bash
mkdir -p /home/claude/av && cp -r lastcontact/av/* /home/claude/av/
cd /home/claude/av && mkdir -p web && cp package.json web/ && cd web && npm i && cd .. && ln -sfn ../web/node_modules mweb/node_modules
mkdir -p ~/.fonts && cd web/node_modules/@fontsource && python3 -c "
from fontTools.ttLib import TTFont; import os
for s,d in [('jetbrains-mono/files/jetbrains-mono-latin-700-normal.woff2','JBMono-Bold.ttf'),('barlow-condensed/files/barlow-condensed-latin-800-normal.woff2','BarlowC-ExtraBold.ttf')]:
  f=TTFont(s); f.flavor=None; f.save(os.path.expanduser('~/.fonts/'+d))"
```
Scripts assume episode work dir /home/claude/av/mia and web dir /home/claude/av/mweb (rename per episode only if you also edit EP/WEB paths in build.py, mkseg.py, tts.py, vert.py, music_ep.py).

## Pipeline (reference: episode 002)
1. Research → `research.md`, `sources.md` (download prelim PDF; `pdftotext -layout`; `pdfimages -j -png` for official figures; contact-sheet every figure and look at it).
2. Script `mia/script.py`: LINES = (id, spoken text, pause, speed, visual). Visual = ("3d", shot) | ("card", name) | ("photo", file, credit) | ("clip", file, start_s, label). ~2,400 words → ~15:00 at speed 1.0. Structure that worked: cold open (3D) → toll card → title → investigation parties → airplane/flight/crew (cards + FILE FOOTAGE) → airport (3D/diagram) → weather (METAR card + wind calc) → ATC → CVR timeline card → context explainer (stabilized approach etc.) → landing on runway (3D + HUD from FDR numbers) → how the system works (explainer card) → replay → beyond the runway (NTSB photos) → wreckage findings → safety equipment → open questions → status/end card.
3. Fact-check agent → apply fixes.
4. `python3 tts.py` → vo_full.wav + timing.json (cached per line hash).
5. `python3 mkseg.py` → mweb/timing.json + segs.json. Real footage target 60–70% of runtime, minimum 55% (relay clips + DVIDS/NTSB photos) — see "Real footage via relay"; no card segment longer than ~60 s without a change.
6. 3D scene `mweb/scene.js`: per-episode geometry (runway ends from OurAirports, displaced threshold from AirNav, rest point from report lat/lon), sim keyframes SK (time→distance) and GK (time→groundspeed) from report numbers only, EVENTS list, shots. Cards in `mweb/index.html` (.card divs, data-from="<line id>" reveals). Test stills with render_test.py (stills mode) and LOOK at contact sheets before full render.
7. Real footage: relay clips (see "Real footage via relay" at the top; `wait` into mia/relay/, visual ("clip", file, start_s, label) with source label, ≤ ~12 s per cut, muted under VO except named quotes ≤ 15 s) + DVIDS clips: search API, download 1080p, make contact sheets with exact timestamps (`-ss t` single frames — fps-tile sheets are offset by half an interval), avoid burnt-in titles/slates, 24p and 50fps sources.
8. `python3 build.py ffmpeg` (clips/photos), `nohup python3 build.py browser &` (3D 30 fps, cards 15→30 fps; ~45 min), `python3 build.py concat`.
9. Music: `python3 music_ep.py` (original synth bed) → mix with VO (sidechain, loudnorm −14 LUFS) → mux.
10. QA: contact sheet every 25 s, loudness, spot-check facts on screen.
11. Long for upload (owner decision 2026-11-23): 2-pass x264 so file ≤ 450 MB (Metricool YouTube limit 500 MB; 15 min → ~3,600 kbps video + 160 kbps audio). Fallbacks only if Metricool rejects it: ≤ 300 MB (~2,400 kbps video), then the old ≤ 95 MB (~720 kbps video + 96 kbps audio) via GitHub (step 14).
12. Verticals: `python3 vert.py` (edit cut list: Short candidates 20–40 s ending on a line end — score them, ≤ 2/day go on YouTube; TikToks 61–90 s). Layout: blurred bg, 16:9 video at y=720, title top (y 250–620), logo/footer y 1370–1530 (TikTok safe zones).
13. Thumbnails A/B/C (1280×720, Barlow Condensed 800, brand colors) → SendUserFile to owner.
14. Hosting — long video (owner decision 2026-11-23): Google Drive folder "LAST CONTACT": `python3 tools/drive_upload.py <long.mp4> --folder "LAST CONTACT" --creds /tmp/drive_creds.json` → its `direct` URL is the Metricool media (check it returns 200). Shorts/TikToks/thumbnails keep the GitHub hosting below (and the long video only in the ≤ 95 MB fallback). GitHub hosting: scratch dir `git init; git checkout -b up; cp files; git add -f; commit; git remote add origin https://github.com/ituraev97/seriouslyapproved_media; git -c push.negotiate=false push -f origin up:lc-<ddd>` (ddd = ET weekday, e.g. lc-sat). Verify every raw URL 200 + full size.
15. Metricool createScheduledPost (blogId 7805767): long (description with chapters, sources, independence line, hashtags; firstCommentText = one question), Shorts (text + "Full breakdown on the channel." + #planecrash #aviation #NTSB #shorts), TikToks (no links; #planecrash #aviation #NTSB #aviationtiktok #fyp). Then getScheduledPosts to confirm. After scheduling: `python3 tools/drive_upload.py --folder "LAST CONTACT" --creds /tmp/drive_creds.json --cleanup-days 7` (deletes this app's files older than 7 days; never the ones just scheduled).
16. Commit episode folder (script.py, sources.md, meta.json, research.md) to main under lastcontact/episodes/NNN-slug/ and add case to used_cases.json. Never commit media to main.
17. Report to owner in Russian (SendUserMessage): case and why, titles, durations, times ET + Tashkent, Metricool links, fact-check result, QA, problems.

## 3D aircraft models (added 2026-11-17, owner request: more realistic 3D)
- Real CC BY 4.0 models from Sketchfab are on the orphan branch `lc-models` of this repo:
  `git clone --depth 1 --branch lc-models https://github.com/ituraev97/seriouslyapproved_media /home/claude/lc-models`
  Types: b767, b767_detail, learjet45, learjet55, b737, b737_800, a320, b777, crj900, citationx, c172, sr22, md11 (FedEx), md11_ups (UPS MD-11F), a300 (American A300-600R), a300_blank, b747 (Air France 747-400), b747_8 (Air China 747-8I), b757 (DHL 757-200PF), b757_pax (Delta), dc10 (FedEx DC-10-30F), atr72, atr42, a330, a350, b787, b787_b, a220, a220_b, dash8 (Q400), dash8_b, pc12, robinson_r66 (`<type>/model.glb`, credits + livery, paintable material names, nose axis and scale-to-metres in CREDITS.json). No license-clean model found (2026-11-29): E170/E175/E190, King Air, MU-2, R44/Bell 407.
- Render speed (2026-11-20): SwiftShader on 2 cores ≈ 0.7 s/frame for 3D with HDRI env; never run other heavy jobs (music synth, x264) in parallel with build.py browser. Background jobs die when a turn ends — run long encodes in the foreground (timeout ≤ 600 s).
- Load with three.js GLTFLoader instead of the procedural airplane; normalise scale from the bounding box to the real length of the type.
- Lighting: HDRI from Poly Haven (CC0), e.g. `kloofendal_48d_partly_cloudy_puresky` 2k
  (`curl -A "Mozilla/5.0" https://api.polyhaven.com/files/<id>` → hdri.2k.hdr.url), RGBELoader, ACES tone mapping, shadows on.
- Liveries (owner 2026-11-28 — REPLACES the old "never show logos / clean white" rule): paint the operator's REAL livery on the model. Build the texture per episode: base colour + cheatline/belly colours on the right materials, the tail logo and the fuselage titles drawn as decal textures (canvas/PIL from a traced vector or a cut-out of a real photo of that airframe — Wikimedia Commons / NTSB docket / airline press photos, credit the source), the registration (N-number from the report) on the rear fuselage and wings. Check a frame against a real photo of the aircraft before rendering the rest; if it does not read as that airline at phone size, do not use 3D for that shot — use the real photo/footage. Correct TYPE matters as much as livery: MD-11 ≠ 767, A300 ≠ A320. Missing type → see next line, and list it in `lastcontact/models_wanted.md` (type + why) so the owner's PC can fetch it.
- If a new type is needed: search Sketchfab API (downloadable=true, license CC Attribution or CC0, no NonCommercial/NoDerivs);
  download needs the owner's Sketchfab API token — it is NOT stored anywhere; if no model fits, use the closest type and say "illustrative model" on screen.
- Description must credit every model used: "3D model: <title> by <author> (Sketchfab), CC BY 4.0, <url>".
- b777 model (2026-11-21, ep 006): long axis is z, nose faces −z → rotate yaw 180°; registration text "HL7742" is dark-material geometry on the wing → paint every material white except glass (see episodes/006 scene.js). Airborne-approach scene template (glidepath ribbon, PAPI sprites, HUD with A/T mode + PAPI) in episodes/006 scene.js.
- a320 model (2026-11-23, ep 007): long axis x, nose faces −x with the default auto-rotation → YAW 180; landing gear meshes Cylinder006/008/009/012/013/015/017/019/021/022 (hide for airborne shots); material names are generic (white/metal_1/gen_grey) so the clean-white mapping works as is. Docket 'Aircraft Performance' factual reports often contain ASR radar tables with lat/lon + Mode C — use them for the 3D track (episodes/007 scene.js). Smooth heading/bank and freeze heading ~7 s before the end of the track, otherwise bank spikes at the last point.

## Thumbnails v5 — illustrated cut-out from REAL images (owner decision 2026-11-23)
Owner: "bright and illustrated-looking, like the top drama channels — but faces must not be distorted". This section overrides the **thumb_A** part of the earlier thumbnail rules; thumb_B and thumb_C keep the current generator, so YouTube Studio → Test & Compare measures the new style against the old one. All earlier content rules stay in force: lawful image sources, every word true and sourced, fact-check of the thumbnail text, no gore, no victims' faces under crime words, bottom-right corner empty.

- Tool: `tools/thumbkit/thumbkit.py` (header = full spec). Setup once per run: `pip install -q pillow numpy opencv-python-headless "rembg[cpu]"` (downloads a 176 MB cut-out model on first use; if that fails the tool still works with a soft oval mask — say so in the report).
- It cuts the subject out of a real photo or video frame, adds a white sticker outline, a coloured glow and a rim light, washes the background in colour and sets 2–3 huge Anton words + an optional yellow sticker. Only pixel filters — no AI redraw, faces stay exactly as photographed. NEVER feed it an AI-generated image of a real person.
- Spec (`<ep>/thumbkit.json`, a list → thumb.jpg, thumb_B.jpg… — for this channel set "out":"thumb_A.jpg"):
  `[{"out":"thumb_A.jpg","layout":"solo","people":[{"src":"photo_or_clip","t":12.4,"crop":[x,y,w,h],"tint":"warm","kind":"person"}],"line1":"$250M","line2":"VANISHED","sticker":"SMALL FACT","brand":{"accent":"<channel colour>","sticker":"#FFD400","border":false}}]`
  - `layout`: "solo" (subject right, words left) or "versus" (two REAL sides of the same dispute, words centre — never pair people who are not part of the same story).
  - `kind`: "person" or "object" (boat, drug bundle, document, product, building, aircraft…).
  - `crop`: generous box around head + shoulders (face ≈ 35–50 % of its height) in source pixels; the subject must be ≥ 360 px tall in the source (the tool warns otherwise — find a bigger image).
  - `tint`: warm | cold | toxic | gold. `brand.accent` = the channel's main colour from the current generator.
- After rendering, LOOK at thumb_A at 320 px wide: words readable, face not covered, outline clean (no chunks of background). If the cut-out is bad (busy background, hands lost), use the current generator for A and say so in the report.

## Thumbnails v6 — YouTube-AI style: AI picture + real text/documents (owner decision 2026-11-23)
Owner: "make them like the thumbnails YouTube Studio's AI draws — bright, illustrated, with brands". This section overrides the **thumb_A and thumb_B** parts of the earlier thumbnail rules; thumb_C keeps the current generator, so YouTube Studio → Test & Compare measures the new style. Earlier content rules stay: lawful image sources, every word true and sourced, fact-check of thumbnail text, no gore, no victims' faces under crime words, bottom-right corner empty.

0. **EMOTION FIRST (owner 2026-11-24):** every thumbnail must show a strong emotion at first glance (rage, shock, fear, disbelief) — never a calm or smiling face. Pick the PEAK real frame/photo, let the AI dramatize light/smoke/contrast while keeping the exact face and expression; if no emotional real frame exists, put the emotion into the scene (fire, sirens, red stamp). Details: STYLE.md "EMOTION FIRST".
1. Read `tools/thumbkit/STYLE.md` — templates learned from YouTube's own AI thumbnails: doc (documentary split), evidence/fraud (object + real document + stamp), ntsb (full-bleed reconstruction + telemetry HUD + red circle), mugshot (real face + seized items, soft seam), versus, solo. Pick the template that fits this channel's examples.
2. AI pictures (free, FLUX.2 klein on the owner's office PC) via Drive "IMG RELAY" — request EARLY in the run (≈ 12 min per picture, longer while the PC voices — at most 3 pictures per run):
   `python3 tools/img_client.py request <ID> plates.json --creds /tmp/drive_creds.json` then later `python3 tools/img_client.py wait <ID> <ep>/plates --creds /tmp/drive_creds.json --timeout 2400`.
   plates.json = `[{"name":"plate_A.png","prompt":"cinematic photo of ..., dramatic side light, dark background, high detail","w":1280,"h":720,"seed":1}, ...]` (max 6). The AI paints ONLY pictures — NEVER ask it for text, documents, logos-as-evidence. Real people: send their REAL lawful photo as `"ref"` (edit mode: "same person, same expression, re-lit with red and blue police lights, sharp, cinematic") — never generate a real person from text.
   No answer in time → build A/B with real frames (thumbkit solo/versus) and say so in the report.
3. Compose with `tools/thumbkit/thumbkit.py <ep>/thumbkit.json` (setup: `pip install -q pillow numpy opencv-python-headless "rembg[cpu]"`; header lists every layout and overlay: tag, ribbon, hud, circle, path, stamp, bignum, pill, label, band). Text, numbers, stamps and the REAL document crop are drawn by thumbkit — documents come only from the real source (PDF page → `doc`, `highlights` boxes in its pixels).
4. LOOK at every thumb at full size and at 320 px: AI picture has no garbage text/extra fingers/melted objects, faces unchanged, words readable. Bad picture → new seed/prompt (one retry), otherwise fall back to the real-frame layout.

## Promise, clips & subtitles (owner decision 2026-11-24 — lesson from HOTFIX comments: "baited by title, talks about it for 2 seconds", "censors so much you can't tell what he's saying", "ai slop")
- **Promise rule:** the moment the title + thumbnail promise (the arrest, the verdict, the crash, the confession, the number) must appear IN FULL within the first 60 s — the real clip/document/audio, not a 2-second tease — and that story takes ≥ 25 % of the runtime. The title describes what the video is mostly about; never sell one moment that only pays off near the end. Shorts: the hook's promise is paid by the last 3 s.
- **Original audio is always subtitled:** every bodycam/court/interview/stream clip gets burned-in subtitles (word-timed from faster-whisper or the official transcript), big and high-contrast, so viewers understand it on a phone with bad speakers.
- **Bleep only the f-word, c-word and slurs**, exactly the word length (±0.03 s); milder swearing stays audible; the subtitle shows the bleeped word as f***. No swearing at all in the first 15 s (advertiser rules). Gore/violence rules of this runbook stay as they are.
- **Against the "AI slop" impression:** open on real footage/real voices, not narration over stock; real footage/photos 60–70 % of the runtime (min 55 %); the narrator states clear judgements ("this is where it went wrong"), no filler or repeated recaps; length follows the story — a tight 12-minute video beats a padded 25.
- Check before publishing: watch the first 60 s — is the promise delivered? Read 3 random subtitled clips with the sound off — are they understandable?
