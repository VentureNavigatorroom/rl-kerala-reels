# clause toon 02 (3 Dec, 08:17 run): "ഷെറിന്റെ കരാർ പാഠങ്ങൾ" eps 5-6 (franchise royalty and territory; MSMED late payment). Facts only from topics.FACTS_CLAUSE.
# General information, not legal advice; never "court-proof", no stamp duty amounts, no interest % figures, never promise a dispute outcome.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "ഷെറിന്റെ കരാർ പാഠങ്ങൾ"

toon("clx05", "lease_franchise", "B", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ"}, "ഫ്രാഞ്ചൈസി കിട്ടി.\nറോയൽറ്റി ലാഭത്തിലല്ല,\nമൊത്തം വിൽപനയിൽ!", [
 ("A", "അപ്പൂപ്പാ, ഷവർമ ഫ്രാഞ്ചൈസി കരാർ വന്നു. റോയൽറ്റി ലാഭത്തിൽ നിന്നല്ല, മൊത്തം വിൽപനയിൽ നിന്നാണ്."),
 ("B", "മോളേ, അതിന്റെ അർത്ഥം നഷ്ടമുള്ള മാസവും റോയൽറ്റി പോകും. നിന്റെ കണക്കിൽ അത് പിടിക്കുമോ എന്ന് നോക്ക്."),
 ("A", "തൊട്ടടുത്ത ജംഗ്ഷനിൽ അവർ വേറൊരു ഔട്ട്‌ലെറ്റ് തുറന്നാലോ?"),
 ("B", "ടെറിട്ടറി, അതായത് നിന്റെ പ്രദേശം, സംരക്ഷിക്കുന്ന വരി ഇല്ലെങ്കിൽ അവർക്ക് തുറക്കാം."),
 ("A", "ലോക്ക്-ഇന്നും ഉണ്ട്. ഇടയ്ക്ക് നിർത്തിയാൽ ബാക്കി കാലത്തെ വാടകയും."),
 ("B", "അപ്പോ ഒപ്പിടും മുമ്പ് മൂന്നും ചോദിക്ക്. ഉത്തരം കരാറിൽ എഴുതി വാങ്ങ്.")],
 dict(title="ഫ്രാഞ്ചൈസി കരാറിൽ", rows=[("റോയൽറ്റി", "മൊത്തം വിൽപനയിലോ ലാഭത്തിലോ"), ("ടെറിട്ടറി", "പ്രദേശ സംരക്ഷണം ഉണ്ടോ"), ("ലോക്ക്-ഇൻ", "ഇടയ്ക്ക് നിർത്തിയാൽ എന്ത്")], total=("ഒപ്പിന് മുമ്പ്", "മൂന്നും എഴുതി വാങ്ങുക")),
 ["മൊത്തം വിൽപനയിലെ റോയൽറ്റി നഷ്ടത്തിലും പോകും.", "പ്രദേശം എഴുതിയില്ലെങ്കിൽ അത് നിന്റേതല്ല."],
 "പ്രദേശം എഴുതിയില്ലെങ്കിൽ\nഅത് നിന്റേതല്ല", topics.CTA_REDFLAG, mentor="B", series=SER, ep=5, next="പണം 45 ദിവസം കഴിഞ്ഞിട്ടും", scene="shop", theme="faq",
 cap_ml="ഫ്രാഞ്ചൈസി കരാർ ഒപ്പിടുന്നോ? മൂന്ന് വരി നോക്കുക: റോയൽറ്റി മൊത്തം വിൽപനയിലാണോ (നഷ്ടമുള്ള മാസവും പോകും), ടെറിട്ടറി സംരക്ഷണം ഉണ്ടോ, ലോക്ക്-ഇൻ കാലത്ത് നിർത്തിയാൽ ബാക്കി വാടക അടയ്ക്കണോ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാറിൽ ടെറിട്ടറി ഉണ്ടോ?",
 cap_en="Signing a franchise agreement? Check three lines: is the royalty on gross sales (it goes out even in a loss month), is your territory protected, and does the lock-in make you pay rent for the rest of the term if you stop. General information, not legal advice. Does yours protect your territory?",
 cap_mg="Franchise karaar oppidunno? Moonnu vari nokkuka: royalty mottham vilpanayilaano (nashtamulla maasavum pokum), territory samrakshanam undo, lock-in kaalathu nirthiyaal baakki vaadaka adaykkano. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude karaaril territory undo?")

toon("clx06", "late_payment", "A", {"A": "ഷെറിൻ", "B": "അപ്പൂപ്പൻ"}, "\"90 ദിവസം കഴിഞ്ഞ്\nപണം\" എന്ന് കരാർ.\nഞാൻ ചെറിയ സപ്ലയർ", [
 ("A", "അപ്പൂപ്പാ, വലിയ ഹോട്ടൽ ചെയിനിന്റെ കരാർ: ബിൽ കൊടുത്ത് 90 ദിവസം കഴിഞ്ഞേ പണം തരൂ എന്ന്. ഞാൻ ഉദ്യം ഉള്ള ചെറിയ സപ്ലയർ."),
 ("B", "മോളേ, രജിസ്റ്റർ ചെയ്ത സൂക്ഷ്മ, ചെറുകിട സപ്ലയർമാർക്ക് എംഎസ്എംഇഡി നിയമം ഒരു പരിധി വെക്കുന്നു."),
 ("A", "എന്താ ആ പരിധി?"),
 ("B", "സമ്മതിച്ച സമയത്ത്, പക്ഷേ ഒരിക്കലും 45 ദിവസത്തിൽ കൂടരുത്. എഴുതിയ കരാർ ഇല്ലെങ്കിൽ 15 ദിവസം."),
 ("A", "വൈകിയാൽ?"),
 ("B", "കരാറിൽ എന്ത് എഴുതിയാലും, ആർബിഐ ബാങ്ക് നിരക്കിന്റെ മൂന്ന് മടങ്ങ് കൂട്ടുപലിശ നിയമം പറയുന്നു. ഒപ്പിടും മുമ്പ് ഇത് ഓർക്ക്.")],
 dict(title="ചെറുകിട സപ്ലയർക്ക് പണം", rows=[("എഴുതിയ കരാറുണ്ടെങ്കിൽ", "45 ദിവസത്തിൽ കൂടരുത്"), ("കരാർ ഇല്ലെങ്കിൽ", "15 ദിവസം"), ("വൈകിയാൽ", "നിയമപ്രകാരം കൂട്ടുപലിശ")], total=("ആദ്യപടി", "ഉദ്യം രജിസ്ട്രേഷൻ")),
 ["കരാറിലെ 90 ദിവസം നിയമത്തിലെ 45-നെ മറികടക്കില്ല.", "ബിൽ തീയതി എഴുതി സൂക്ഷിക്കുക."],
 "കരാറിലെ 90,\nനിയമത്തിലെ 45", topics.CTA_CLAUSE, mentor="B", series=SER, ep=6, next="അൺലിമിറ്റഡ് ഇൻഡെംനിറ്റി", scene="office", theme="faq",
 cap_ml="കരാറിൽ 90 ദിവസം കഴിഞ്ഞ് പണം എന്നോ? ഉദ്യം രജിസ്റ്റർ ചെയ്ത സൂക്ഷ്മ, ചെറുകിട സപ്ലയർക്ക് എംഎസ്എംഇഡി (MSMED) നിയമപ്രകാരം പണം സമ്മതിച്ച സമയത്ത്, പക്ഷേ 45 ദിവസത്തിൽ കൂടരുത് (എഴുതിയ കരാർ ഇല്ലെങ്കിൽ 15). വൈകിയാൽ ആർബിഐ ബാങ്ക് നിരക്കിന്റെ മൂന്ന് മടങ്ങ് കൂട്ടുപലിശ. ഇത് പൊതുവായ വിവരം, നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാറിൽ എത്ര ദിവസം?",
 cap_en="Contract says payment 90 days after the bill? For registered micro and small suppliers, the MSMED Act sets payment within the agreed time but never over 45 days (15 with no written agreement), and late payment carries compound interest at three times the RBI bank rate, whatever the contract says. General information, not legal advice. How many days does yours say?",
 cap_mg="Karaaril 90 divasam kazhinju panam enno? Udyam register cheytha sookshma, cherukida supplier-kku MSMED niyamaprakaaram panam sammathicha samayathu, pakshe 45 divasathil koodaruthu (ezhuthiya karaar illenkil 15). Vaikiyaal RBI bank nirakkinte moonnu madangu koottupalisha. Ithu pothuvaaya vivaram, niyamopadeshamalla. Ningalude karaaril ethra divasam?")
