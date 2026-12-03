# pay toon 05 (4 Dec): series "ലിജോയുടെ ബേക്കറി", ep 10 (ep 9 teased "അടുത്ത സീസൺ"): ESIC's two contribution periods vs the monthly deposit (CURRICULUM pay angle 8).
# Facts only from topics.FACTS_PAY. Never promise an incentive, no fee. SHORT REELS rule: hook <= 7 words, 4 lines under 90 chars.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_ESIC, CTA_PAYROLL = topics.CTA_ESIC, topics.CTA_PAYROLL
SER = "ലിജോയുടെ ബേക്കറി"

toon("pyx10", "ten_staff", "B", {"A": "ലിജോ", "B": "അമ്മൂമ്മ", "C": "അനു"}, "ESI കാലയളവ്.\nഒരു മാസമോ,\nആറ് മാസമോ?", [
 ("A", "അമ്മൂമ്മേ, ESI ഫോമിൽ 'കോൺട്രിബ്യൂഷൻ കാലയളവ്' എന്ന്. അത് ഓരോ മാസവുമല്ലേ?"),
 ("B", "അല്ല മോനേ. ESIC-ൽ രണ്ട് ആറുമാസ കാലയളവ്: ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച്."),
 ("C", "അപ്പോ ആറുമാസം കഴിഞ്ഞ് ഒന്നിച്ച് അടച്ചാൽ മതിയോ, ലിജോച്ചേട്ടാ?"),
 ("B", "ഇല്ല! അടവ് ഓരോ മാസവും, പിറ്റേ മാസം 15-നകം. കാലയളവ് വേറെ കണക്കാണ്.")],
 dict(title="ESIC: രണ്ട് കണക്ക്", rows=[("ഒന്നാം കാലയളവ്", "ഏപ്രിൽ - സെപ്റ്റംബർ"), ("രണ്ടാം കാലയളവ്", "ഒക്ടോബർ - മാർച്ച്"), ("മാസ വിഹിതം", "പിറ്റേ മാസം 15-നകം")], total=("ശമ്പളം മാറിയാൽ", "കാലയളവ് നോക്കി ചോദിക്കുക")),
 ["മാസ അടവും ആറുമാസ കാലയളവും രണ്ടും വേറെ.", "ശമ്പളം മാറ്റുമ്പോൾ ഏത് കാലയളവിലാണ് എന്ന് കുറിച്ചിടുക."],
 "അടവ് മാസം തോറും,\nകാലയളവ് ആറുമാസം", CTA_ESIC, mentor="B", series=SER, ep=10, next="അടുത്ത സീസൺ", scene="shop", theme="faq",
 cap_ml="ലിജോയുടെ ബേക്കറി, എപ്പിസോഡ് 10: ESIC (ജീവനക്കാരുടെ സംസ്ഥാന ഇൻഷുറൻസ്) കണക്കിൽ രണ്ട് ആറുമാസ കോൺട്രിബ്യൂഷൻ കാലയളവുകൾ ഉണ്ട്: ഏപ്രിൽ-സെപ്റ്റംബർ, ഒക്ടോബർ-മാർച്ച്. പക്ഷേ വിഹിതം അടയ്ക്കേണ്ടത് ഓരോ മാസവും, ആ മാസം തീർന്ന് 15 ദിവസത്തിനുള്ളിൽ. നിങ്ങളുടെ ശമ്പള ഫയലിൽ കാലയളവ് കുറിച്ചിട്ടുണ്ടോ?",
 cap_en="Lijo's Bakery, episode 10: ESIC (Employees' State Insurance) has two six-month contribution periods, April-September and October-March. That is not the deposit schedule: each month's contributions are still deposited within 15 days of the end of that month. Is the period noted in your payroll file?",
 cap_mg="Lijoyude bakery, episode 10: ESIC (jeevanakkaarude samsthaana insurance) kanakkil randu aarumaasa contribution kaalayalavukal undu: April-September, October-March. Pakshe vihitham adaykkendathu oro maasavum, aa maasam theernnu 15 divasathinullil. Ningalude shambala file-il kaalayalavu kurichittundo?")
