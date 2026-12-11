"""Fri Dec 11 TREND REMIX #36 "The Screen-Free Gift" (reelH REELS[63], 25.8s, captions ~3 s, speech clouds).
SOCIAL pool, checked Dec 11 2026 (Google News, dated Dec 7 to Dec 10): Gen Z choosing screen-free gifts, holiday meal over presents (CNBC, Mercury News).
No outlet or person named on screen. Cast: Dad (STYLER2), Vaeh, Princess, the cat. Gifts: puzzle, board game, a chair; cat takes the seat."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE
OUT = BASE/'halloween/BB_Trend_ScreenFreeGift.mp4'
def cues(add):
    add(bed(25.0, 100, 'groove'), 0.2, 0.38)
    add(kit('whoosh'), 0.3, 0.3)
    add(kit('pop2'), 1.1, 0.5)                                     # table drops in
    for t0 in (1.7, 2.1, 2.5): add(kit('pop'), t0, 0.35)           # boxes land
    add(kit('pop2'), 3.3, 0.45)                                    # Dad: no screens
    add(kit('pop'), 6.4, 0.45); add(kit('whoosh'), 6.5, 0.3)       # gift 1
    add(kit('pop'), 9.8, 0.45); add(kit('whoosh'), 9.9, 0.3)       # gift 2
    add(kit('pop2'), 13.0, 0.55)                                   # gift 3
    for i, f in enumerate((523, 659, 784, 1047)): add(tone(f, 0.16, 0.24), 13.1+i*0.1)
    add(kit('sneak'), 15.3, 0.4)                                   # cat trots in
    add(kit('pop'), 16.6, 0.4)                                     # cat takes the seat
    add(kit('boing'), 17.3, 0.35)
    add(kit('rimshot'), 18.0, 0.4)
if __name__ == '__main__':
    render_reel('halloween/reelH.html', 63, 25.8, 25.3, OUT, cues)
