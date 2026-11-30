# Toon batch 04 for sk (1 Dec), episodes 8-9 of "അഞ്ജലിയുടെ ഐഡിയ" (ep 7 teased "അടുത്ത സീസൺ"). Facts only from topics.FACTS_SK.
# Never grant amounts, never promise selection.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "../_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
toon, S, C, T, topics = _h.toon, _h.S, _h.C, _h.T, _h.topics
SER = "അഞ്ജലിയുടെ ഐഡിയ"

toon("mx08", "kerala_registered", "B", {"A": "അഞ്ജലി", "B": "അപ്പൂപ്പൻ", "C": "കിരൺ"}, "ഗ്രാന്റിന്റെ\nആദ്യ ഗഡു വന്നു.\nശമ്പളം എടുക്കാമോ?", [
 ("C", "അഞ്ജലീ, ഗ്രാന്റിന്റെ ആദ്യ ഗഡു അക്കൗണ്ടിൽ വന്നു! മൂന്ന് മാസമായി നമ്മൾ ശമ്പളം എടുത്തിട്ടില്ല."),
 ("A", "അപ്പൂപ്പാ, അതിൽ നിന്ന് ഞങ്ങളുടെ ശമ്പളവും ഓഫീസ് വാടകയും കൊടുത്താലോ?"),
 ("B", "പാടില്ല മോളേ. KSUM ഗ്രാന്റ് ഫൗണ്ടറുടെ ശമ്പളത്തിനും വാടകയ്ക്കും ഉള്ളതല്ല. അപേക്ഷയിൽ പറഞ്ഞ പണിക്ക് മാത്രം."),
 ("A", "അപ്പോ ബാക്കി പകുതി എപ്പോ കിട്ടും?"),
 ("B", "ആദ്യത്തേത് ശരിയായി ചെലവാക്കി, ഇടക്കാല റിപ്പോർട്ടും കണക്കും കൊടുത്താലേ അടുത്ത ഗഡുവിന്റെ കാര്യം വരൂ.")],
 dict(title="ഗ്രാന്റിന്റെ ആദ്യ ഗഡു", rows=[("ശമ്പളം, വാടക", "പാടില്ല"), ("അപേക്ഷയിലെ പണി", "മാത്രം"), ("ഓരോ ചെലവും", "ബില്ലോടെ")], total=("അടുത്ത ഗഡു", "റിപ്പോർട്ടിന് ശേഷം")),
 ["ഗ്രാന്റ് പണത്തിന് ഒരു പ്രത്യേക കണക്ക് വെക്കുക.", "അപേക്ഷയിൽ പറഞ്ഞ പണിക്ക് മാത്രം ചെലവാക്കുക."],
 "ഗ്രാന്റ് പണിക്ക്,\nശമ്പളത്തിനല്ല", topics.CTA_GRANT, mentor="B", series=SER, ep=8, next="ചെലവിന്റെ സർട്ടിഫിക്കറ്റ്", scene="office", theme="faq",
 cap_ml="KSUM ഗ്രാന്റ് ഗഡുക്കളായാണ് വരുന്നത്, ഫൗണ്ടറുടെ ശമ്പളത്തിനും ഓഫീസ് വാടകയ്ക്കും ഉപയോഗിക്കാൻ പാടില്ല. ആദ്യ ഗഡു അപേക്ഷയിലെ പണിക്ക് ചെലവാക്കി കണക്ക് കൊടുത്താലേ അടുത്തതിന്റെ കാര്യം വരൂ. നിങ്ങൾ ഗ്രാന്റ് പണത്തിന് പ്രത്യേക കണക്ക് വെക്കാറുണ്ടോ?",
 cap_en="KSUM innovation grants are paid in tranches and cannot pay founder salaries or office rent. Spend the first tranche on the work in your application and report on it before the next one comes up. Do you keep a separate account for grant money?",
 cap_mg="KSUM grant gadukkalaayaanu varunnathu, founder-ude shambalathinum office vaadakaykkum upayogikkaan paadilla. Aadya gadu apekshayile panikku chelavaakki kanakku koduthaale aduthathinte kaaryam varoo. Ningal grant panathinu prathyeka kanakku vekkaarundo?")

toon("mx09", "kerala_registered", "B", {"A": "അഞ്ജലി", "B": "അപ്പൂപ്പൻ"}, "\"UC എവിടെ?\"\nരണ്ടാം ഗഡു\nനിന്നുപോയി", [
 ("A", "അപ്പൂപ്പാ, രണ്ടാം ഗഡുവിന് UC വേണം എന്ന് മെയിൽ. ഇത് എന്താ പുതിയ സാധനം?"),
 ("B", "UC എന്നാൽ യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ്. കിട്ടിയ പണം എന്തിന്, എത്ര ചെലവാക്കി എന്ന് കാണിക്കുന്ന രേഖ."),
 ("A", "ബില്ലുകൾ ഒക്കെ എവിടെയൊക്കെയോ ഉണ്ട്. ചിലത് വാട്സ്ആപ്പിൽ ആണ്."),
 ("B", "അതാണ് പ്രശ്നം. ഓരോ ബില്ലും പണം പോയ ദിവസം തന്നെ ഒരു ഫോൾഡറിൽ ഇടണം. ഒപ്പം നിന്റെ സ്വന്തം വിഹിതവും കാണിക്കണം."),
 ("A", "മാർജിൻ മണി, അല്ലേ? ഗ്രാന്റിനൊപ്പം നമ്മൾ ഇടുന്ന പങ്ക്.")],
 dict(title="UC ഒരുക്കം", rows=[("UC", "ചെലവിന്റെ കണക്ക്"), ("ബില്ലുകൾ", "അന്നന്ന് ഫോൾഡറിൽ"), ("മാർജിൻ മണി", "നമ്മുടെ പങ്ക്")], total=("രണ്ടാം ഗഡു", "കണക്ക് കഴിഞ്ഞ്")),
 ["ബില്ല് പണം പോയ ദിവസം തന്നെ സൂക്ഷിക്കുക.", "സ്വന്തം വിഹിതം ചെലവാക്കിയതിനും തെളിവ് വെക്കുക."],
 "ബില്ല് ഇന്ന്,\nUC എളുപ്പം", topics.CTA_GRANT, mentor="B", series=SER, ep=9, next="ഗ്രാന്റിന്റെ അടുത്ത പടി", scene="home", theme="faq",
 cap_ml="UC അഥവാ യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റ്: ഗ്രാന്റ് പണം എന്തിന് ചെലവാക്കി എന്ന് കാണിക്കുന്ന രേഖ. KSUM ഗ്രാന്റിന്റെ അടുത്ത ഗഡു സാധാരണ ഇടക്കാല റിപ്പോർട്ടിനും UC-ക്കും ശേഷമാണ്. ബില്ലുകൾ അന്നന്ന് സൂക്ഷിക്കൂ. നിങ്ങളുടെ ബില്ലുകൾ ഇപ്പോൾ എവിടെ?",
 cap_en="UC means utilisation certificate: a record of how grant money was spent. The next tranche of a KSUM grant usually comes after an interim report and a UC, and you also show your own margin money. File every bill the day you pay. Where are your bills right now?",
 cap_mg="UC athava utilisation certificate: grant panam enthinu chelavaakki ennu kaanikkunna rekha. KSUM grant-inte aduttha gadu saadhaarana idakkaala report-inum UC-kkum shesham aanu. Billukal annannu sookshikkoo. Ningalude billukal ippol evide?")
