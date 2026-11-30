# Toon batch 04 for inv (1 Dec, 04:17 run), episodes 8-9 of "അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്" (season 2: the paperwork after the money).
# Facts only from topics.FACTS_INV. No fees, no promised funding.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("vx08", "angel", "B", {"A": "അരുൺ", "B": "അപ്പൂപ്പൻ", "C": "ശരണ്യ"}, "പൈസ വന്നിട്ട്\n75 ദിവസം.\nഷെയർ ഇതുവരെ ഇല്ല", [
 ("C", "അരുണേ, ഏഞ്ചൽ പൈസ ഇട്ടിട്ട് രണ്ടര മാസമായി. ഷെയർ ഇതുവരെ കൊടുത്തില്ലല്ലോ. തിരക്കല്ലേ, പിന്നെ ചെയ്യാം."),
 ("A", "അപ്പൂപ്പാ, ഷെയർ കൊടുക്കാൻ ഒരു സമയപരിധി ഉണ്ടോ?"),
 ("B", "ഉണ്ട്. പൈസ കിട്ടി 60 ദിവസത്തിനുള്ളിൽ ഷെയർ അലോട്ട് ചെയ്യണം. ഇല്ലെങ്കിൽ അടുത്ത 15 ദിവസത്തിനുള്ളിൽ തിരിച്ചു കൊടുക്കണം."),
 ("A", "അത് കഴിഞ്ഞാലോ?"),
 ("B", "പിന്നെ 12% പലിശയോടെ. അലോട്ട് ചെയ്താൽ 15 ദിവസത്തിനുള്ളിൽ പാസ്-3, അതായത് അലോട്ട്മെന്റ് റിട്ടേൺ ഫയൽ ചെയ്യണം.")],
 dict(title="പൈസ കിട്ടിയ ശേഷം", rows=[("ഷെയർ അലോട്ട്മെന്റ്", "60 ദിവസത്തിനുള്ളിൽ"), ("ഇല്ലെങ്കിൽ റീഫണ്ട്", "അടുത്ത 15 ദിവസം"), ("പാസ്-3 ഫയലിംഗ്", "അലോട്ട്മെന്റ് + 15 ദിവസം")], total=("വൈകിയാൽ", "12% പലിശ")),
 ["പൈസ വന്ന ദിവസം കലണ്ടറിൽ എഴുതുക.", "പാസ്-3 ഫയൽ ചെയ്യും വരെ ആ പൈസ തൊടരുത്."],
 "പൈസ വന്നാൽ\nക്ലോക്ക് തുടങ്ങി", topics.CTA_INVEST, mentor="B", series="അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്", ep=8, next="വേറെ അക്കൗണ്ട്", scene="office", theme="faq",
 cap_ml="ഇൻവെസ്റ്ററുടെ പൈസ വന്നാൽ 60 ദിവസത്തിനുള്ളിൽ ഷെയർ അലോട്ട് ചെയ്യണം; ഇല്ലെങ്കിൽ അടുത്ത 15 ദിവസത്തിനുള്ളിൽ തിരിച്ചു കൊടുക്കണം, അല്ലെങ്കിൽ 12% പലിശ. പാസ്-3 (അലോട്ട്മെന്റ് റിട്ടേൺ) 15 ദിവസത്തിനുള്ളിൽ. നിങ്ങളുടെ കലണ്ടറിൽ ഇതുണ്ടോ?",
 cap_en="Once investor money arrives, shares must be allotted within 60 days, or the money refunded within the next 15 days, else 12% interest. PAS-3 (the return of allotment) within 15 days of allotment. Is it on your calendar?",
 cap_mg="Investor-ude paisa vannaal 60 divasathinullil share allot cheyyanam; illenkil adutha 15 divasathinullil thirichu kodukkanam, allenkil 12% palisha. PAS-3 (allotment return) 15 divasathinullil. Ningalude calendar-il ithundo?")

toon("vx09", "founder_raising", "B", {"A": "അരുൺ", "B": "അപ്പൂപ്പൻ", "C": "ശരണ്യ"}, "ഇൻവെസ്റ്ററുടെ പൈസ\nകറന്റ് അക്കൗണ്ടിൽ.\nശമ്പളവും അതിൽ നിന്ന്", [
 ("C", "അരുണേ, പുതിയ ഇൻവെസ്റ്ററുടെ പൈസ നമ്മുടെ സാധാരണ കറന്റ് അക്കൗണ്ടിലേക്ക് വരട്ടെ. ശമ്പളം കൊടുക്കാൻ എളുപ്പം."),
 ("A", "അപ്പൂപ്പാ, അത് പോരേ?"),
 ("B", "പോരാ. ഷെയർ ഇറക്കുന്ന പൈസ വേറൊരു പ്രത്യേക ബാങ്ക് അക്കൗണ്ടിൽ വരണം. ഇൻവെസ്റ്ററുടെ സ്വന്തം അക്കൗണ്ടിൽ നിന്ന് മാത്രം."),
 ("C", "പാസ്-4 എന്നും കേട്ടല്ലോ, അതെന്താ?"),
 ("B", "ഷെയർ ഓഫർ ചെയ്യുന്ന കത്ത്. അതിന് മുമ്പ് സ്പെഷ്യൽ റെസല്യൂഷൻ, അതായത് ഷെയർഹോൾഡർമാരുടെ പ്രത്യേക അനുമതി.")],
 dict(title="പ്രൈവറ്റ് പ്ലേസ്മെന്റ് ക്രമം", rows=[("സ്പെഷ്യൽ റെസല്യൂഷൻ", "ആദ്യം"), ("പാസ്-4 ഓഫർ കത്ത്", "പിന്നെ"), ("പ്രത്യേക ബാങ്ക് അക്കൗണ്ട്", "പൈസ വരാൻ")], total=("പാസ്-3 വരെ", "പൈസ ഉപയോഗിക്കരുത്")),
 ["ഇൻവെസ്റ്ററുടെ പൈസ മറ്റൊന്നുമായി കൂട്ടിക്കലർത്തരുത്.", "ക്രമം തെറ്റിയാൽ ഫണ്ടിംഗ് തന്നെ കുഴപ്പത്തിലാകാം."],
 "ഇൻവെസ്റ്ററുടെ പൈസയ്ക്ക്\nസ്വന്തം അക്കൗണ്ട്", topics.CTA_FUNDING, mentor="B", series="അരുണിന്റെ ആദ്യ ഫണ്ടിംഗ്", ep=9, next="ആർട്ടിക്കിൾസ്", scene="office", theme="faq",
 cap_ml="പ്രൈവറ്റ് പ്ലേസ്മെന്റിൽ ക്രമം പ്രധാനം: സ്പെഷ്യൽ റെസല്യൂഷൻ, പാസ്-4 ഓഫർ കത്ത്, ഇൻവെസ്റ്ററുടെ സ്വന്തം അക്കൗണ്ടിൽ നിന്ന് പ്രത്യേക ബാങ്ക് അക്കൗണ്ടിലേക്ക് പൈസ. പാസ്-3 ഫയൽ ചെയ്യും വരെ ആ പൈസ ഉപയോഗിക്കരുത്. ഫണ്ടിംഗ് എടുക്കുന്ന കൂട്ടുകാരന് അയക്കൂ.",
 cap_en="Private placement has an order: special resolution, PAS-4 offer letter, money from the investor's own account into a separate bank account. The money can't be used until PAS-3 is filed. Send this to a friend raising funds.",
 cap_mg="Private placement-il kramam pradhaanam: special resolution, PAS-4 offer kathu, investor-ude swantham account-il ninnu prathyeka bank account-ilekku paisa. PAS-3 file cheyyum vare aa paisa upayogikkaruthu. Funding edukkunna koottukaaranu ayakkoo.")
