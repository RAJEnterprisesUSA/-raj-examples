"""Monday Nov 23 TREND REMIX #34 "Pick Your Job" (reelH REELS[61], 26.0s, ~3 s caption holds, speech clouds, cast by story).
GTA6 VIBE WEEK day 3 of 8 (THEME_GTA6_REMIX_WEEK.md): sunset + neon world (skyT59), character-select style JOB BOARD (CHAIRS, TABLE, SUPERVISOR, TEARDOWN)
with tiles that go from OPEN to PICKING to LOCKED. No game name, logo or wordmark anywhere, original lettering, no weapons, crime or cars.
SOCIAL/lifestyle pool, checked Nov 23 2026 (Google News, dated Nov 2 to Nov 21): hosts are handing out jobs to Thanksgiving guests.
No outlet, brand, gadget or person on screen or in captions.
Cast: Dad (STYLER2, clipboard), Lil, Baby, Vaeh, Unc, the cat (Nov 22 was Dad/Lil/Baby/Unc/Vaeh/cat; Mrs. Never Wrong, Princess, Tyler rotate out).
UPGRADES: character-select job board with live tile states, held chairs scaled per kid, whistle notes and Zzz particles, seated Unc reused from T60 helpers."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE
OUT = BASE/'halloween/BB_Trend_PickYourJob.mp4'
def ping(add, t0, v=0.22):
    add(tone(784, 0.08, v), t0); add(tone(1047, 0.12, v), t0+0.09)
def cues(add):
    add(bed(25.0, 104, 'groove'), 0.2, 0.40)
    add(kit('pop2'), 3.2, 0.5)                                                 # Dad: everybody pick a job
    add(kit('whoosh'), 6.2, 0.5)                                               # job board drops in
    add(tone(660, 0.10, 0.22), 6.7); add(tone(880, 0.14, 0.24), 6.85)          # board ping
    add(kit('pop'), 7.6, 0.4); ping(add, 7.6)                                  # Lil locks CHAIRS, chair pops
    add(kit('pop'), 8.4, 0.4); ping(add, 8.4)                                  # Baby copies
    add(kit('pop2'), 10.4, 0.4); ping(add, 10.4)                               # Vaeh locks TABLE
    add(kit('pop'), 10.55, 0.35); add(kit('pop'), 10.7, 0.35); add(kit('pop2'), 10.8, 0.4)   # table set pops in
    add(kit('pop'), 10.6, 0.35)                                                # Vaeh cloud
    add(kit('pop'), 11.7, 0.35)                                                # Unc's chair
    add(tone(180, 0.07, 0.25), 13.9); ping(add, 13.95)                         # Unc sits, locks SUPERVISOR
    add(kit('boing'), 14.7, 0.4)                                               # Unc leans back
    add(tone(200, 0.35, 0.18, 'saw'), 16.0)                                    # NO TAKERS alarm
    add(kit('pop2'), 16.4, 0.45)                                               # Dad: who tears it down
    for i, t0 in enumerate((16.7, 17.3, 17.9, 18.5)):                          # whistling
        add(tone(740+i*60, 0.28, 0.12, 'sine', 0.25), t0)
    add(kit('sneak'), 17.4, 0.4)                                               # the cat arrives
    add(kit('rimshot'), 18.45, 0.45); ping(add, 18.45, 0.18)                   # cat locks TEARDOWN
    add(tone(120, 0.8, 0.10), 18.8); add(tone(110, 0.8, 0.10), 19.5)           # snore
    add(kit('whoosh'), 19.75, 0.4)                                             # tile reassigned
    for i, f in enumerate((523, 659, 784, 1047)): add(tone(f, 0.16, 0.24), 19.8+i*0.1)
    add(kit('pop2'), 19.9, 0.5)                                                # confetti
if __name__ == '__main__':
    render_reel('halloween/reelH.html', 61, 26.0, 25.5, OUT, cues)
