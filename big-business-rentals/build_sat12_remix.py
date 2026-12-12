"""Sat Dec 12 TREND REMIX #37 "The Lavish Company Party" (reelH REELS[64], 25.8s).
Trend (Google News, Dec 12 2026): company holiday parties are back and lavish. No outlet or person named on screen.
Cast: Mrs. Never Wrong (the boss), Dad, Tyler. Gags: lavish fish, chandelier, four gold chairs, Tyler wears the fish."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE
OUT = BASE/'halloween/BB_Trend_LavishCompanyParty.mp4'
def cues(add):
    add(bed(25.0, 104, 'groove'), 0.2, 0.38)
    add(kit('whoosh'), 0.3, 0.3)
    add(kit('pop2'), 1.1, 0.5)
    add(kit('pop2'), 3.4, 0.45)
    add(kit('pop'), 6.4, 0.5); add(kit('whoosh'), 6.3, 0.3)
    add(kit('whoosh'), 9.7, 0.4); add(kit('pop2'), 10.3, 0.45)
    for i, f in enumerate((1047, 1319, 1568, 2093)): add(tone(f, 0.12, 0.18), 10.4+i*0.08)
    for t0 in (13.0, 13.2, 13.4, 13.6): add(kit('pop'), t0, 0.4)
    for i, f in enumerate((523, 659, 784, 1047)): add(tone(f, 0.16, 0.24), 13.1+i*0.1)
    add(kit('sneak'), 16.1, 0.35); add(kit('pop2'), 16.3, 0.5)
    add(kit('boing'), 17.0, 0.35)
    add(kit('rimshot'), 19.4, 0.4)
if __name__ == '__main__':
    render_reel('halloween/reelH.html', 64, 25.8, 25.3, OUT, cues)
