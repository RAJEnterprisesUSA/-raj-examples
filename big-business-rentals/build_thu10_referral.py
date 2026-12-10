"""Thursday Dec 10 1pm REFERRAL FLYER (weekly promotion, Flyer 2026): REALTORS (profession run: ... Caterer, Florist, Realtor).
Hook: closing day becomes a housewarming. Emerald + gold. Feed 4:5 + story 9:16."""
import flyer2026 as F
args = dict(kicker='Realtors · Las Vegas',
            headline_html="Keys in hand. <em>Chairs</em> next.",
            steps=['Send your clients our way with their date and headcount', 'We deliver and pick up. Setup crews available', 'Your thank-you is paid after their event'],
            bg='radial-gradient(120% 80% at 0% 0%,#14563f 0%,#0b3226 50%,#04130d 100%)',
            glow='radial-gradient(55% 40% at 100% 25%,rgba(229,184,75,.30),rgba(229,184,75,0))',
            sub='Closing day is a housewarming. We bring tables, chairs, tents and crews.',
            tags=['Tables + chairs', 'Tents', 'Setup + teardown crews'])
print(F.referral('BB26_Referral_Thu10', **args))
print(F.referral('BB26_Referral_Thu10_Story', size=(1080, 1920), **args))
