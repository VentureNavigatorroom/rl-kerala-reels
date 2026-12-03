# pay batch 06 (3 Dec, 08:17 run, session A): CURRICULUM pay angle 3 (ESIC deposit timing) as a 3D reel (only the toon ep8 had it).
# FACTS_PAY angles are otherwise fully used. Facts only from topics.FACTS_PAY. Never promise an incentive; inspections and disputes go to a labour-law professional.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ESIC, CTA_PAYROLL = topics.CTA_ESIC, topics.CTA_PAYROLL

# faq: a supermarket with 14 staff deducts ESI every month but deposits it "when there's time", sometimes two months together
duo("pyd016", "ten_staff", "B", "shop", "ESI പിടിക്കുന്നു.\nഅടയ്ക്കുന്നത്\nസമയം കിട്ടുമ്പോൾ", [
 ("V","wide","ബിനൂ, പതിനാല് സ്റ്റാഫിന്റെ ESI എല്ലാ മാസവും ശമ്പളത്തിൽ പിടിക്കും. അടയ്ക്കുന്നത് സമയം കിട്ടുമ്പോൾ, ചിലപ്പോൾ രണ്ട് മാസം ഒന്നിച്ച്."),
 ("A","A","സുരേഷേ, അതിന് ഒരു തീയതിയുണ്ട്. ഓരോ മാസത്തെയും ESI ആ മാസം കഴിഞ്ഞ് 15 ദിവസത്തിനുള്ളിൽ അടയ്ക്കണം."),
 ("V","V","പിടിച്ചത് കൈയിൽ ഉണ്ടല്ലോ."),
 ("A","wide","അതാ പ്രശ്നം. സ്റ്റാഫിന്റെ പങ്ക് പിടിച്ചിട്ട് അടയ്ക്കാതെ വെക്കരുത്. ശമ്പളദിവസം തന്നെ ESI തുക മാറ്റിവെച്ച് 15-ന് മുമ്പ് അടയ്ക്ക്."),
 ("V","V","ഒരു ഓഫീസ് കത്ത് വന്നാലോ?"),
 ("A","wide","അത് ലേബർ നിയമം അറിയുന്ന ആൾക്ക്. പക്ഷേ 15-ന്റെ ശീലമുണ്ടെങ്കിൽ കത്ത് വരാൻ കാരണം കുറയും.")],
 "പിടിച്ച ESI\n15-ന് മുമ്പ് അടയ്ക്കണം", CTA_ESIC, theme="faq",
 cap_ml="സ്റ്റാഫിന്റെ ESI ശമ്പളത്തിൽ പിടിച്ചിട്ട് സമയം കിട്ടുമ്പോൾ അടയ്ക്കുന്നോ? ESIC (ജോലിക്കാരുടെ ഇൻഷുറൻസ്) സംഭാവന ഓരോ കലണ്ടർ മാസവും കഴിഞ്ഞ് 15 ദിവസത്തിനുള്ളിൽ അടയ്ക്കണം. ശമ്പളദിവസം തന്നെ തുക മാറ്റിവെക്കുക. നിങ്ങൾ ഏത് തീയതിക്കാ അടയ്ക്കുന്നത്?",
 cap_en="Deducting staff ESI from salaries but depositing it whenever there's time? ESIC (employees' insurance) contributions are due within 15 days of the end of each calendar month. Set the amount aside on payday. Which date do you deposit on?",
 cap_mg="Staff-inte ESI shambalathil pidichittu samayam kittumbol adaykkunno? ESIC (jolikkaarude insurance) sambhaavana oro calendar maasavum kazhinju 15 divasathinullil adaykkanam. Shambaladivasam thanne thuka maattivekkuka. Ningal ethu theeyathikkaa adaykkunnathu?")
