"""Fri Dec 25 TREND REMIX #39 "The Porch Goose" (reelH REELS[66], 25.8s, captions ~3 s, speech clouds).
SOCIAL pool, checked Dec 25 2026 (Google News RSS, dated Dec 23 to Dec 24): porch geese dressed in seasonal outfits.
No outlet, store, brand or product named on screen. Cast: Princess, Dad (STYLER2). Goose is original concrete-statue art."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE
OUT = BASE/'halloween/BB_Trend_PorchGoose.mp4'
def honk(add, t): add(tone(420, 0.22, 0.26, 'saw', bend=-0.35), t)
def cues(add):
    add(bed(25.0, 100, 'groove'), 0.2, 0.38)
    add(kit('whoosh'), 0.3, 0.3)
    add(kit('pop2'), 0.8, 0.5); honk(add, 1.2)                     # goose lands on the mat
    for t0 in (3.5, 6.5, 9.9):                                     # each outfit
        add(kit('pop'), t0, 0.45); honk(add, t0+0.1)
        for i, f in enumerate((523, 659, 784)): add(tone(f, 0.12, 0.2), t0+0.2+i*0.08)
    add(kit('whoosh'), 12.9, 0.3)
    add(kit('pop2'), 13.1, 0.55)                                   # our chair
    for i, f in enumerate((523, 659, 784, 1047)): add(tone(f, 0.16, 0.24), 13.2+i*0.1)
    add(kit('boing'), 14.0, 0.4)                                   # goose hops
    add(kit('pop'), 14.9, 0.45); honk(add, 15.0)                   # lands seated
    add(kit('rimshot'), 18.0, 0.4)
if __name__ == '__main__':
    render_reel('halloween/reelH.html', 66, 25.8, 25.3, OUT, cues)
