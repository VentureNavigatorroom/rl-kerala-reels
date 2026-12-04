# Toon batch 06 for fssai (3 Dec, 08:17 run), episode 11 of "സുമയുടെ ഹോം ബേക്കറി" (ep 10 teased "അടുത്ത സീസൺ").
# No new FSSAI facts since 1 Dec; this episode uses the one less-used fact (annual fee can be paid ahead). 4 Dec: annual return wording fixed to Form D-1 for licensed makers / importers by 31 May.
# Facts only from topics.FACTS_FSSAI (1 Apr 2026 limits). Never the old limits, never a renewal date, never a fee amount.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics

toon("fsy11", "home_baker", "B", {"A": "സുമ", "B": "അമ്മൂമ്മ", "C": "ഡെയ്സി"}, "പുതിയ ലൈസൻസ്.\n\"ഇനി ഒരിക്കലും\nഒന്നും അടയ്ക്കേണ്ട!\"", [
 ("C", "സുമേ, പുതിയ സ്റ്റേറ്റ് ലൈസൻസ് കിട്ടിയല്ലോ. 2026 ഏപ്രിലിന് ശേഷം കിട്ടിയതാ, ഇനി ഒരിക്കലും ഒന്നും അടയ്ക്കേണ്ട!"),
 ("A", "അമ്മൂമ്മേ, പുതുക്കൽ വേണ്ടെന്ന് കേട്ടു. പിന്നെ ഒന്നും ചെയ്യേണ്ടല്ലോ?"),
 ("B", "പുതുക്കാനുള്ള അപേക്ഷ വേണ്ട മോളേ. പക്ഷേ ഓരോ വർഷവും FSSAI-ക്ക് അടയ്ക്കേണ്ട തുക അടയ്ക്കണം."),
 ("A", "എല്ലാ വർഷവും ഓർക്കണോ?"),
 ("B", "കുറച്ച് വർഷത്തേക്ക് ഒന്നിച്ച് മുൻകൂട്ടി അടയ്ക്കാം. ലൈസൻസുള്ള ബേക്കറി ആയതിനാൽ മെയ് 31-നകം വാർഷിക റിട്ടേണും.")],
 dict(title="പുതിയ ലൈസൻസിന് ശേഷം", rows=[("പുതുക്കൽ അപേക്ഷ", "വേണ്ട"), ("FSSAI-ക്ക് വാർഷിക തുക", "ഓരോ വർഷവും"), ("മുൻകൂട്ടി അടയ്ക്കൽ", "കുറച്ച് വർഷം ഒന്നിച്ച്")], total=("വാർഷിക റിട്ടേൺ", "മെയ് 31-നകം")),
 ["പുതുക്കൽ ഇല്ല എന്നാൽ അടവ് ഇല്ല എന്നല്ല.", "ലൈസൻസ് കിട്ടിയ ദിവസം തന്നെ വാർഷിക അടവും മെയ് 31-ലെ റിട്ടേണും കലണ്ടറിൽ ഇടുക."],
 "പുതുക്കൽ ഇല്ല,\nവാർഷിക അടവ് ഉണ്ട്", topics.CTA_FSSAI, mentor="B", series="സുമയുടെ ഹോം ബേക്കറി", ep=11, next="ഡെലിവറി ആപ്പിലെ നമ്പർ", scene="home", theme="faq",
 cap_ml="2026 ഏപ്രിൽ 1-നോ ശേഷമോ കിട്ടിയ FSSAI രജിസ്ട്രേഷനും ലൈസൻസിനും പുതുക്കൽ അപേക്ഷ വേണ്ട. പക്ഷേ ഓരോ വർഷവും FSSAI-ക്ക് അടയ്ക്കേണ്ട തുക അടയ്ക്കണം (കുറച്ച് വർഷത്തേക്ക് മുൻകൂട്ടി അടയ്ക്കാം). സുമയുടേത് പോലെ ലൈസൻസുള്ള നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും വാർഷിക റിട്ടേൺ (ഫോം D-1) മെയ് 31-നകം FoSCoS-ൽ ഫയൽ ചെയ്യണം; ചെറിയ രജിസ്ട്രേഷനും കടകൾക്കും ഇപ്പോൾ ഇത് ഇല്ല. നിങ്ങളുടെ ലൈസൻസ് കിട്ടിയത് എന്നാ?",
 cap_en="FSSAI registrations and licences issued on or after 1 April 2026 need no renewal application. The yearly payment to FSSAI is still due (you can pay several years ahead). Licensed manufacturers like Suma's bakery, and importers, also file the annual return (Form D-1) on FoSCoS by 31 May; petty registration holders and shops don't at present. When was your licence issued?",
 cap_mg="2026 April 1-no seshamo kittiya FSSAI registration-inum licence-inum puthukkal apeksha venda. Pakshe oro varshavum FSSAI-kku adaykkenda thuka adaykkanam (kurachu varshathekku munkootti adaykkaam). Sumayudethu pole licence-ulla nirmaathaakkalum import cheyyunnavarum annual return (Form D-1) May 31-nakam FoSCoS-il file cheyyanam; cheriya registration-inum kadakalkkum ippol ithu illa. Ningalude licence kittiyathu ennaa?")
