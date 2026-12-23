"""Wednesday Dec 23 REFERRAL FLYER: general hosts/friends (not a profession). Emerald + gold. Feed 4:5 + story 9:16. FTC line added to fine print."""
import flyer2026 as F
from playwright.sync_api import sync_playwright
F.REFERRAL_FINE = F.REFERRAL_FINE + \
    " · If you share this publicly, say that you earn a reward"
orig = F.render
def checked(name, body, size=(1080, 1350), extra_css=''):
    w, h = size
    html = (f"<!doctype html><html><head><meta charset='utf-8'><style>{F.CSS}{extra_css}</style></head>"
            f"<body style='--w:{w}px;--h:{h}px'><div class='card'>{body}<div class='grain'></div></div></body></html>")
    f = F.OUT/f'{name}_chk.html'; f.write_text(html)
    with sync_playwright() as p:
        b = p.chromium.launch(executable_path=F.CHROME); pg = b.new_page(viewport={'width': w, 'height': h})
        pg.goto('file://'+str(f)); pg.wait_for_function("document.fonts.status==='loaded'")
        r = pg.evaluate("""()=>{const q=s=>document.querySelector(s).getBoundingClientRect();
          const c=q('.col'),fi=q('.fine'),ct=q('.contact'),h=q('.h1'),m=q('.money'),t=q('.top');
          return {colH:c.height,h1:[h.top,h.bottom],money:[m.top,m.bottom],fine:[fi.top,fi.bottom],contact:[ct.top,ct.bottom],top:[t.top,t.bottom],
          h1scroll:document.querySelector('.h1').scrollHeight}}""")
        print(name, r); b.close()
    f.unlink()
    return orig(name, body, size, extra_css)
F.render = checked
args = dict(kicker='Hosts, friends, neighbors · Las Vegas',
            headline_html="Be the friend who knows <em>who to call.</em>",
            steps=['Pass our name to a friend who is hosting, with their date and headcount', 'We deliver and pick up. Setup crews available', 'Your thank-you is paid after their event'],
            bg='radial-gradient(120% 80% at 0% 0%,#14423a 0%,#0b2723 50%,#050f0e 100%)',
            glow='radial-gradient(55% 40% at 100% 25%,rgba(229,184,75,.30),rgba(229,184,75,0))',
            sub='Someone in your circle is always asking who has the chairs. Tables, chairs, tents and crews.',
            tags=['Tables + chairs', 'Tents', 'Setup + teardown crews'])
print(F.referral('BB26_Referral_Wed23', **args))
print(F.referral('BB26_Referral_Wed23_Story', size=(1080, 1920), **args))
