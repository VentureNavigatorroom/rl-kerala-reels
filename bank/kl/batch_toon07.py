# kl toon ep 12 (3 Dec): the licence comes from the local body where the shop stands, not where you live or know someone (CURRICULUM kl angle 9).
# Facts: topics.FACTS_KL; no fee amounts, no home-business rules, no penalties. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, S, C, T, topics = _h.duo, _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("lcx12", "new_shop", "B", {"A": "ബിനു", "B": "അപ്പൂപ്പൻ", "C": "സൽമ"}, "\"പരിചയമുള്ള ക്ലർക്ക്\nടൗണിലാ. ലൈസൻസ്\nഅവിടുന്ന് എടുക്കാം\"", [
 ("C", "ബിനൂ, പുതിയ തയ്യൽ കട പഞ്ചായത്തിലാ. ലൈസൻസ് ടൗണിൽ നിന്ന്, അവിടെ എനിക്ക് പരിചയമുണ്ട്."),
 ("A", "അപ്പൂപ്പാ, വീടിനടുത്തെ നഗരസഭയിൽ നിന്ന് എടുത്താൽ നടക്കുമോ?"),
 ("B", "ഇല്ല മോനേ. ലൈസൻസ് തരുന്നത് കട നിൽക്കുന്ന സ്ഥലത്തെ പഞ്ചായത്താണ്, വീടിന്റേതല്ല."),
 ("C", "അപ്പോ പരിചയം ടൗണിൽ ഇരിക്കട്ടെ. ലൈസൻസ് കടയുടെ പഞ്ചായത്തിൽ നിന്ന്!")],
 dict(title="ലൈസൻസ് എവിടെ നിന്ന്?", rows=[("ലൈസൻസ്", "കട നിൽക്കുന്ന തദ്ദേശ സ്ഥാപനം"), ("വീട് എവിടെ", "ബാധകമല്ല"), ("ഷോപ്സ് ആക്ട്", "ആ ലൈസൻസ് കോപ്പിയോടെ")], total=("സമയം", "തുടങ്ങി 60 ദിവസത്തിനകം")),
 ["ലൈസൻസ് കടയുടെ സ്ഥലം നോക്കിയാണ്, പരിചയം നോക്കിയല്ല.", "ലൈസൻസ് കിട്ടിയാൽ അതിന്റെ കോപ്പി വെച്ച് ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ."],
 "ലൈസൻസ് കടയുടെ\nനാട്ടിൽ നിന്ന്", topics.CTA_SHOPS, mentor="B", series="ബിനുവിന്റെ പുതിയ കട", ep=12, next="അടുത്ത സീസൺ", scene="shop", theme="faq",
 cap_ml="കടയുടെ ലൈസൻസ് എടുക്കേണ്ടത് കട നിൽക്കുന്ന സ്ഥലത്തെ തദ്ദേശ സ്ഥാപനത്തിൽ (പഞ്ചായത്ത്, നഗരസഭ അല്ലെങ്കിൽ കോർപ്പറേഷൻ; ടൗണുകളിൽ കെ-സ്മാർട്ട് പോർട്ടൽ വഴി) നിന്നാണ്, താമസിക്കുന്നിടത്തോ പരിചയമുള്ളിടത്തോ അല്ല. പിന്നെ ആ ലൈസൻസ് കോപ്പിയോടെ 60 ദിവസത്തിനകം ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ. പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Salma wanted her new tailoring shop's licence from the town where she lives and knows a clerk, but the shop is in a panchayat. The licence comes from the local body (panchayat, municipality or corporation; K-SMART in towns) where the shop stands. Then register under the Shops Act with that licence copy within 60 days of starting. Where is your shop?",
 cap_mg="Kadayude licence edukkendathu kada nilkkunna sthalatthe local body-yil ninnaanu, thaamasikkunnidattho parichayamullidattho alla. Pinne aa licence copiyode 60 divasatthinakam Shops Act registration. Puthiya kada thudangunna koottukaaranu ayakkoo.")
