"""Fri Dec 18 TREND REMIX #38 "The Squishy Chair" (reelH REELS[65], 25.8s, captions ~3 s, speech clouds).
SOCIAL pool, checked Dec 18 2026 (Google News, dated Dec 15 to Dec 18): squishy sensory toys topping holiday wish lists.
No outlet, brand or product named on screen. Cast: Lil, Baby, Dad (STYLER2), Lil Wobbles. Squishy blobs are original art."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE
OUT = BASE/'halloween/BB_Trend_SquishyChair.mp4'
def cues(add):
    add(bed(25.0, 104, 'groove'), 0.2, 0.38)
    add(kit('whoosh'), 0.3, 0.3)
    add(kit('pop2'), 1.1, 0.5)                                     # table drops in
    for i in range(5): add(tone(520+i*40, 0.12, 0.2, bend=0.5), 3.4+i*0.5)    # squeak squeezes, toy 1
    for i in range(6): add(tone(300+i*30, 0.14, 0.24, bend=0.6), 6.6+i*0.5)   # big squishy
    add(kit('pop'), 9.7, 0.45)                                     # big one lands
    add(tone(180, 0.35, 0.3, 'saw', bend=0.8), 9.8)                # Wobbles evil squeak
    for i in range(5): add(tone(240+i*20, 0.2, 0.26, bend=-0.5), 10.5+i*0.5)  # chair squishing
    add(kit('whoosh'), 12.9, 0.3)
    add(kit('pop2'), 13.1, 0.55)                                   # our chair
    for i, f in enumerate((523, 659, 784, 1047)): add(tone(f, 0.16, 0.24), 13.2+i*0.1)
    add(kit('freeze'), 14.2, 0.3)                                  # it won't squish
    add(kit('boing'), 14.7, 0.4)
    add(kit('pop'), 17.1, 0.4)                                     # toy lands on seat
    add(kit('rimshot'), 18.0, 0.4)
if __name__ == '__main__':
    render_reel('halloween/reelH.html', 65, 25.8, 25.3, OUT, cues)
