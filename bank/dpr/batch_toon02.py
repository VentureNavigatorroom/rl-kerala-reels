# dpr toon 02 (2 Dec, 12:17 slot): series "ജോബിയുടെ ലോൺ ഫയൽ", eps 5-6. Facts only from topics.FACTS_DPR. Never promise a loan, sanction, subsidy or timeline; no prices.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTREPORT, CTA_DPR = topics.CTA_PROJECTREPORT, topics.CTA_DPR
SER = "ജോബിയുടെ ലോൺ ഫയൽ"

toon("dpx05", "pmegp_dpr", "A", {"A": "ജോബി", "B": "അമ്മൂമ്മ"}, "ബാങ്കിനും സ്കീമിനും\nരണ്ട് റിപ്പോർട്ട്.\nരണ്ടിലും രണ്ട് കണക്ക്", [
 ("A", "അമ്മൂമ്മേ, ബാങ്കിന് ഒരു റിപ്പോർട്ട് കൊടുത്തു. സ്കീമിന് വേറൊന്ന് എഴുതി. വിൽപ്പന രണ്ടിലും വേറെ."),
 ("B", "രണ്ടും ഒരേ ബേക്കറിയെപ്പറ്റിയല്ലേ മോനേ? ഒരാൾ രണ്ടും കണ്ടാൽ എന്ത് തോന്നും?"),
 ("A", "പക്ഷേ ഫോർമാറ്റ് രണ്ടാണ്."),
 ("B", "ഫോർമാറ്റ് മാറ്റാം. ചെലവും വിൽപ്പനയും ലാഭവും ഒന്നുതന്നെ ആകണം. ഒരു കണക്ക്, പല കുപ്പായം."),
 ("A", "ആദ്യം ഒരു അടിസ്ഥാന കണക്ക്. അതിൽ നിന്ന് ഓരോ ഫോർമാറ്റും.")],
 dict(title="ഒരു കണക്ക്, പല ഫയൽ", rows=[("ബാങ്ക് റിപ്പോർട്ട്", "അതേ കണക്ക്"), ("സ്കീം അപേക്ഷ", "അതേ കണക്ക്"), ("നിക്ഷേപകന്", "അതേ കണക്ക്")], total=("മാറുന്നത്", "ഫോർമാറ്റ് മാത്രം")),
 ["സത്യം ഒന്നേയുള്ളൂ, അത് എല്ലാ ഫയലിലും ഒന്നാകണം.", "ഓരോ ഫയൽ അയക്കും മുമ്പ് പ്രധാന അക്കങ്ങൾ ഒത്തുനോക്കുക."],
 "ഫോർമാറ്റ് പലത്,\nകണക്ക് ഒന്ന്", CTA_DPR, mentor="B", series=SER, ep=5, next="ബാങ്ക് മൂന്ന് ചോദ്യങ്ങളുമായി തിരിച്ചയച്ചു!", scene="home", theme="crm",
 cap_ml="ബാങ്കിനും സ്കീമിനും നിക്ഷേപകനും ഫോർമാറ്റ് വേറെയാകാം, പക്ഷേ ചെലവും വിൽപ്പനയും ലാഭവും എല്ലാ ഫയലിലും ഒന്നാകണം. ഒരു അടിസ്ഥാന കണക്ക് ഉണ്ടാക്കി അതിൽ നിന്ന് ഓരോ ഫോർമാറ്റും. നിങ്ങളുടെ ഫയലുകൾ ഒത്തുനോക്കിയോ?",
 cap_en="Joby gave the bank one report and the scheme another, with different sales in each. Formats can differ, but cost, sales and profit must be the same everywhere: build one base set of numbers and make each format from it. Have you cross-checked your files?",
 cap_mg="Bankinum schemeinum niksheepakanum format vereyaakaam, pakshe chelavum vilppanayum laabhavum ella fileilum onnaakanam. Oru base kanakku undaakki athil ninnu oro formatum. Ningalude filukal otthunokkiyo?")

toon("dpx06", "term_loan", "B", {"A": "ജോബി", "B": "അമ്മൂമ്മ"}, "റിപ്പോർട്ട് തിരിച്ചുവന്നു.\n3 ചോദ്യങ്ങൾ.\n\"തീർന്നു, ലോൺ പോയി\"", [
 ("A", "അമ്മൂമ്മേ, ബാങ്ക് റിപ്പോർട്ട് തിരിച്ചയച്ചു. മൂന്ന് ചോദ്യങ്ങൾ. ഇനി ലോൺ കിട്ടില്ലല്ലേ?"),
 ("B", "ചോദ്യം വന്നാൽ അവർ ഫയൽ വായിച്ചു എന്നാണ് അർത്ഥം. ഓരോന്നിനും എഴുതി ഉത്തരം കൊടുക്കാം."),
 ("A", "ഒന്ന് മാവിന്റെ ചെലവിനെപ്പറ്റി. ഞാൻ ഊഹിച്ചാണ് എഴുതിയത്."),
 ("B", "അപ്പോൾ കടയിൽ നിന്നുള്ള ബിൽ വെച്ച് തിരുത്ത്. ആ അക്കം മാറിയാൽ അത് വരുന്ന എല്ലാ പേജും മാറ്റണം."),
 ("A", "മൂന്നിനും തെളിവ് വെച്ച് ഉത്തരം, എല്ലാ പേജും ഒത്തുനോക്കി തിരിച്ച് കൊടുക്കാം.")],
 dict(title="ചോദ്യം വന്നാൽ", rows=[("ഓരോ ചോദ്യത്തിനും", "എഴുതി ഉത്തരം"), ("ഊഹിച്ച അക്കം", "ബില്ല് വെച്ച് തിരുത്ത്"), ("മാറിയ അക്കം", "എല്ലാ പേജിലും")], total=("ചോദ്യം", "അവസാനമല്ല")),
 ["ചോദ്യത്തിന് ദേഷ്യമല്ല, തെളിവാണ് ഉത്തരം.", "ഒരു അക്കം മാറ്റിയാൽ മുഴുവൻ ഫയലും ഒന്ന് വായിക്കുക."],
 "ചോദ്യം വന്നാൽ\nതെളിവ് കൊടുക്കുക", CTA_PROJECTREPORT, mentor="B", series=SER, ep=6, next="പഴയ ബേക്കറിക്ക് പുതിയ ഓവൻ: റിപ്പോർട്ട് എങ്ങനെ?", scene="shop", theme="faq",
 cap_ml="പ്രോജക്ട് റിപ്പോർട്ടിൽ ബാങ്ക് ചോദ്യങ്ങൾ ചോദിച്ചാൽ ഓരോന്നിനും എഴുതി, തെളിവ് വെച്ച് ഉത്തരം കൊടുക്കുക. ഊഹിച്ച അക്കം ബില്ലോ ക്വട്ടേഷനോ വെച്ച് തിരുത്തുക, അത് വരുന്ന എല്ലാ പേജിലും മാറ്റുക. നിങ്ങൾക്ക് ചോദ്യങ്ങൾ വന്നോ?",
 cap_en="The bank sent Joby's report back with three questions. Questions mean they read it: answer each in writing with proof, fix any guessed figure with a bill or quotation, and change it on every page where it appears. Did you get questions?",
 cap_mg="Project reportil bank chodyangal chodicchaal oronninum ezhuthi, theliv vecchu uttharam kodukkuka. Oohiccha akkam billo quotationo vecchu thirutthuka, athu varunna ella pageilum maattuka. Ningalkku chodyangal vanno?")
