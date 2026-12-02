# cap toon 02 (2 Dec, 12:17 slot): series "ഫാത്തിമയുടെ ഷെയർ കണക്ക്", eps 5-6. Facts only from topics.FACTS_CAP. Never a company value; never promise funding.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_CAPTABLE, CTA_SHARES = topics.CTA_CAPTABLE, topics.CTA_SHARES
SER = "ഫാത്തിമയുടെ ഷെയർ കണക്ക്"

toon("ctx05", "pre_round", "A", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ"}, "ഇൻവെസ്റ്റർ പറഞ്ഞു:\n\"നിങ്ങളുടെ ഷീറ്റല്ല,\nരജിസ്റ്റർ കാണിക്കൂ\"", [
 ("A", "അമ്മാവാ, ഇൻവെസ്റ്റർക്ക് എന്റെ ക്യാപ് ടേബിൾ ഷീറ്റ് അയച്ചു. അവർ കമ്പനിയുടെ രജിസ്റ്റർ ചോദിക്കുന്നു."),
 ("B", "ഷീറ്റ് നീ ഉണ്ടാക്കിയതാണ് മോളേ. അവർ വിശ്വസിക്കുന്നത് കമ്പനിയുടെ സ്വന്തം രേഖകളെയാണ്."),
 ("A", "ഏതൊക്കെ രേഖകൾ?"),
 ("B", "രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്, സർട്ടിഫിക്കറ്റ് അല്ലെങ്കിൽ ഡീമാറ്റ്, ഓരോ ഷെയർ ഇറക്കലിനും ഉള്ള ഫയലിംഗ്. എല്ലാം ഷീറ്റുമായി ഒത്തുപോകണം."),
 ("A", "അയക്കും മുമ്പ് ഞാൻ തന്നെ ഒത്തുനോക്കാം. വ്യത്യാസം ഉണ്ടെങ്കിൽ ആദ്യം പറയാം.")],
 dict(title="ഇൻവെസ്റ്റർ ഒത്തുനോക്കുന്നത്", rows=[("ക്യാപ് ടേബിൾ", "നിന്റെ ഷീറ്റ്"), ("രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്", "കമ്പനിയുടെ രേഖ"), ("ആർഒസി ഫയലിംഗ്", "ഓരോ ഇറക്കലിനും")], total=("പൊരുത്തക്കേട്", "വലിയ ചോദ്യം")),
 ["ഷീറ്റ് ഒരു സംഗ്രഹം, രജിസ്റ്ററാണ് സത്യം.", "അവർ കണ്ടുപിടിക്കും മുമ്പ് നീ കണ്ടുപിടിക്കുക."],
 "ഷീറ്റല്ല,\nരജിസ്റ്ററാണ് സത്യം", CTA_CAPTABLE, mentor="B", series=SER, ep=5, next="ഷഹീൻ കമ്പനി വിടുന്നു: അവന്റെ ഷെയർ?", scene="office", theme="faq",
 cap_ml="ഇൻവെസ്റ്റർമാർ ഡ്യൂ ഡിലിജൻസിൽ (കമ്പനിയുടെ രേഖ പരിശോധന) ക്യാപ് ടേബിൾ ഷീറ്റ് മാത്രമല്ല, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്, സർട്ടിഫിക്കറ്റ് അല്ലെങ്കിൽ ഡീമാറ്റ് രേഖ, ROC ഫയലിംഗുകൾ എന്നിവയും ഒത്തുനോക്കും. അയക്കും മുമ്പ് നിങ്ങൾ തന്നെ നോക്കുക. എല്ലാം ഒത്തുപോകുന്നുണ്ടോ?",
 cap_en="Fathima sent her cap table sheet and the investor asked for the company's register. In due diligence (the check of company records) investors compare the sheet with the register of members, certificates or demat records and the ROC filings. Check them yourself first. Do yours match?",
 cap_mg="Investormaar due diligenceil cap table sheet maathramalla, register of members, certificate allenkil demat rekha, ROC filingukal ennivayum otthunokkum. Ayakkum munpu ningal thanne nokkuka. Ellaam otthupokunnundo?")

toon("ctx06", "share_transfer", "B", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ", "C": "ഷഹീൻ"}, "\"ഞാൻ പോകുന്നു.\nഎന്റെ ഷെയർ\nഎന്റെ കയ്യിൽ\"", [
 ("C", "ഫാത്തിമാ, ഞാൻ ഗൾഫിലേക്ക് പോകുന്നു. കമ്പനിയിൽ ഇനി ജോലി ചെയ്യില്ല. ഷെയർ എന്റെ പേരിൽ തന്നെ ഇരിക്കട്ടെ."),
 ("A", "അമ്മാവാ, അവൻ പോയാലും ഷെയർ അവന്റേതാണോ?"),
 ("B", "രേഖയിൽ മാറ്റുന്നത് വരെ അതെ. നിങ്ങൾ മുമ്പ് എന്ത് സമ്മതിച്ചു എന്ന് കരാറിൽ നോക്ക്."),
 ("C", "അങ്ങനെ ഒരു കരാർ നമ്മൾ എഴുതിയില്ലല്ലോ."),
 ("B", "അപ്പോൾ ഇപ്പോൾ സംസാരിച്ച് എഴുതുക. ട്രാൻസ്ഫർ ചെയ്താൽ രജിസ്റ്ററിലും ക്യാപ് ടേബിളിലും അന്ന് തന്നെ മാറ്റം.")],
 dict(title="ആൾ പോകുമ്പോൾ", rows=[("ഷെയർ", "രേഖ മാറ്റും വരെ അവന്റേത്"), ("ധാരണ", "എഴുതി ഒപ്പിടുക"), ("ട്രാൻസ്ഫർ", "രജിസ്റ്ററും ടേബിളും")], total=("വാക്ക്", "രേഖയല്ല")),
 ["ആൾ പോകുന്ന ദിവസമല്ല, ചേരുന്ന ദിവസം എഴുതണം.", "ഓരോ മാറ്റവും അന്ന് തന്നെ രേഖയിൽ."],
 "ചേരുന്ന ദിവസം\nതന്നെ എഴുതുക", CTA_SHARES, mentor="B", series=SER, ep=6, next="പുതിയ റൗണ്ടിന് മുമ്പ് ഡീമാറ്റ് വേണോ?", scene="home", theme="crm",
 cap_ml="കോ-ഫൗണ്ടർ കമ്പനി വിട്ടാലും ഷെയർ ട്രാൻസ്ഫർ ചെയ്ത് രേഖ മാറ്റുന്നത് വരെ അത് അദ്ദേഹത്തിന്റേതാണ്. പോകുമ്പോൾ എന്ത് സംഭവിക്കുമെന്ന് തുടക്കത്തിൽ തന്നെ കരാറിൽ എഴുതുക; ട്രാൻസ്ഫർ ചെയ്താൽ രജിസ്റ്ററും ക്യാപ് ടേബിളും അന്ന് തന്നെ മാറ്റുക. നിങ്ങളുടെ കരാറിൽ ഇതുണ്ടോ?",
 cap_en="Shaheen is leaving and wants to keep his shares. Until a transfer is done and the records change, they stay his. Write down at the start what happens when a founder leaves, and on any transfer update the register and the cap table the same day. Does your agreement cover this?",
 cap_mg="Co-founder company vittaalum share transfer cheythu rekha maattunnathu vare athu adhehatthintethaanu. Pokumbol enthu sambhavikkumennu thudakkatthil thanne karaaril ezhuthuka; transfer cheythaal registerum cap tableum annu thanne maattuka. Ningalude karaaril ithundo?")
