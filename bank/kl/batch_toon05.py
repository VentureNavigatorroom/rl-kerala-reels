# Toon batch 05 for kl (30 Nov, 12:17 slot): episode 9 of "ബിനുവിന്റെ പുതിയ കട". Facts only from topics.FACTS_KL.
# Never a home-business rule, a penalty, a fee amount or a validity period.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

# new: Jomon opens his own shop and asks Binu to list everything; Binu passes on the order he learned (season 2 opener)
toon("lcx09", "new_shop", "B", {"A": "ബിനു", "B": "അപ്പൂപ്പൻ", "C": "ജോമോൻ"}, "ഇത്തവണ ജോമോന്റെ\nപുതിയ കട.\nബിനു ഗുരുവായി!", [
 ("C", "ബിനൂ, അടുത്ത മാസം എന്റെ മൊബൈൽ റിപ്പയർ കട തുറക്കും. നീ ഇതൊക്കെ കടന്നതല്ലേ, എന്താ ആദ്യം?"),
 ("A", "ആദ്യം കട നിൽക്കുന്ന സ്ഥലത്തെ തദ്ദേശ സ്ഥാപനത്തിന്റെ ലൈസൻസ്. പട്ടണത്തിലാണെങ്കിൽ K-SMART-ൽ."),
 ("C", "പിന്നെ ഷോപ്സ് ആക്ട്? ഞാൻ ഒറ്റയ്ക്കാ, സ്റ്റാഫ് ഇല്ല."),
 ("A", "സ്റ്റാഫ് ഇല്ലെങ്കിലും വേണം. തുടങ്ങി 60 ദിവസത്തിനകം, ലൈസൻസ് കോപ്പി വെച്ച് LCAS-ൽ."),
 ("B", "ഇപ്പോ ബിനു എന്നെക്കാൾ നന്നായി പറയുന്നു. സ്റ്റാഫ് വരുമ്പോ പ്രൊഫഷണൽ ടാക്സ് പിടിക്കാനും ഓർക്കണം.")],
 dict(title="ജോമോന്റെ ലിസ്റ്റ്", rows=[("1. ലൈസൻസ്", "കടയുടെ തദ്ദേശ സ്ഥാപനം"), ("2. ഷോപ്സ് ആക്ട്", "60 ദിവസത്തിനകം, LCAS"), ("3. സ്റ്റാഫ് വന്നാൽ", "പ്രൊഫഷണൽ ടാക്സ് പിടിക്കണം")], total=("ക്രമം", "ലൈസൻസ് → ഷോപ്സ് ആക്ട് → ടാക്സ്")),
 ["കട തുറക്കുന്ന തീയതി കുറിച്ചുവെക്കുക. 60 ദിവസം അവിടെ നിന്നാ എണ്ണുന്നത്.", "പഠിച്ചത് അടുത്ത ആൾക്ക് പറഞ്ഞുകൊടുക്കുക. അപ്പോഴാ നമ്മൾ ശരിക്കും പഠിക്കുന്നത്."],
 "പഠിച്ചത് കൂട്ടുകാരന്\nഫോർവേഡ് ചെയ്യൂ", topics.CTA_KSMART, mentor="B", series="ബിനുവിന്റെ പുതിയ കട", ep=9, next="ജോമോന്റെ ആദ്യ സ്റ്റാഫ്", scene="shop", theme="new",
 cap_ml="കൂട്ടുകാരൻ പുതിയ കട തുറക്കുന്നോ? ക്രമം ഇതാണ്: കട നിൽക്കുന്ന സ്ഥലത്തെ തദ്ദേശ സ്ഥാപന ലൈസൻസ് (പട്ടണങ്ങളിൽ K-SMART, തദ്ദേശ സേവനങ്ങളുടെ ഓൺലൈൻ പോർട്ടൽ), സ്റ്റാഫ് ഇല്ലെങ്കിലും 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ LCAS-ൽ, സ്റ്റാഫ് വന്നാൽ പ്രൊഫഷണൽ ടാക്സ്. ഈ ലിസ്റ്റ് ആർക്കാണ് അയക്കുന്നത്?",
 cap_en="A friend opening a new shop? The order: the local-body licence where the shop stands (K-SMART, the local-body online portal, in towns), Shops Act registration on LCAS within 60 days even with no staff, then professional tax once staff join. Who are you sending this list to?",
 cap_mg="Koottukaaran puthiya kada thurakkunno? Kramam ithaanu: kada nilkkunna sthalathe thadesha sthaapana licence (pattanangalil K-SMART, thadesha sevanangalude online portal), staff illenkilum 60 divasathinakam Shops Act registration LCAS-il, staff vannaal professional tax. Ee list aarkkaanu ayakkunnathu?")
