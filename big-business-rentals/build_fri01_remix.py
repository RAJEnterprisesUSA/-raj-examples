"""Fri Jan 1 2027 TREND REMIX #40 "The Easiest Workout" (reelH REELS[67], 25.8s, captions ~3 s, speech clouds).
SOCIAL pool, checked Jan 1 2027 (Google News RSS, dated Dec 30 to Jan 1): lymphatic walking, a slow-walk routine branded the easiest workout possible.
No outlet, brand, person or health claim on screen. Cast: Unc, Lil, Dad (STYLER2)."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE
OUT = BASE/'halloween/BB_Trend_EasiestWorkout.mp4'
def cues(add):
    add(bed(25.0, 96, 'groove'), 0.2, 0.36)
    add(kit('whoosh'), 0.3, 0.3)
    for t0 in (3.25, 6.25, 9.65, 13.05):                            # each step card
        add(kit('pop'), t0, 0.45)
    for i, f in enumerate((262, 330, 392, 523, 659, 784, 988)):     # effort meter shoots to 10
        add(tone(f, 0.1, 0.2, 'square'), 9.7+i*0.07)
    add(kit('boing'), 10.3, 0.35)
    add(kit('whoosh'), 13.1, 0.3)
    add(kit('pop2'), 14.5, 0.55)                                    # table lands
    add(kit('pop'), 14.6, 0.4)
    for i, f in enumerate((523, 659, 784, 1047)): add(tone(f, 0.16, 0.24), 15.7+i*0.1)
    add(kit('boing'), 16.3, 0.35)
    add(kit('rimshot'), 18.0, 0.4)
if __name__ == '__main__':
    render_reel('halloween/reelH.html', 67, 25.8, 25.3, OUT, cues)
