"""Thu Dec 10 TREND REMIX #35 "The Wrapping Paper Photoshoot" (reelH REELS[62], 25.8s, captions ~3 s, speech clouds).
SOCIAL pool, checked Dec 10 2026 (Google News, dated Dec 3 to Dec 9): pets photographed on Christmas wrapping paper, a viral cat and dachshund.
No outlet, pet owner or account named. Cast: Dad (STYLER2), Princess, Vaeh, the cat. Takes: cat leaves, Princess volunteers, cat returns and nails it."""
import sys, pathlib
sys.path.insert(0, str(pathlib.Path(__file__).parent/'audio'))
from render30 import render_reel, kit, bed, tone, noise, BASE
OUT = BASE/'halloween/BB_Trend_WrappingPaperShoot.mp4'
def click(add, t0):
    add(noise(0.05, 0.5, 0.5), t0); add(tone(1800, 0.04, 0.2, 'square'), t0+0.02); add(kit('whoosh'), t0, 0.25)
def cues(add):
    add(bed(25.0, 100, 'groove'), 0.2, 0.38)
    add(kit('whoosh'), 1.0, 0.4)                                   # backdrop unrolls
    add(kit('pop2'), 2.1, 0.5)                                     # table drops in
    add(kit('pop2'), 3.3, 0.45)                                    # Dad: the cat will nail it
    add(kit('sneak'), 6.2, 0.4)                                    # cat trots in
    add(kit('pop'), 7.5, 0.35)                                     # hop on
    click(add, 8.0)                                                # take 1 flash
    add(kit('pop'), 8.6, 0.35)                                     # cat hops off and leaves
    add(kit('boing'), 9.7, 0.35)                                   # Princess walks in
    add(kit('pop2'), 10.5, 0.45)                                   # I am the pet now
    click(add, 12.0)                                               # take 2 flash
    add(kit('sneak'), 13.1, 0.4)                                   # cat returns
    add(kit('pop'), 14.4, 0.35)                                    # hop on
    click(add, 15.5)                                               # take 3 flash
    for i, f in enumerate((523, 659, 784, 1047)): add(tone(f, 0.16, 0.24), 15.6+i*0.1)
    add(kit('pop2'), 15.7, 0.5)                                    # confetti
    add(kit('pop'), 16.5, 0.4)                                     # polaroid slides in
    add(kit('rimshot'), 17.2, 0.4)
if __name__ == '__main__':
    render_reel('halloween/reelH.html', 62, 25.8, 25.3, OUT, cues)
