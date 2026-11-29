# cap toon 01 (30 Nov): 2D story series "ഫാത്തിമയുടെ ഷെയർ കണക്ക്", eps 1-4. Facts only from topics.FACTS_CAP. Never a company value, price or fee; never promise funding.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, toon, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.toon, _h.S, _h.C, _h.T, _h.topics
CTA_CAPTABLE, CTA_SHARES = topics.CTA_CAPTABLE, topics.CTA_SHARES
SER = "ഫാത്തിമയുടെ ഷെയർ കണക്ക്"

toon("ctx01", "pre_round", "A", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ", "C": "ഷഹീൻ"}, "\"ക്യാപ് ടേബിൾ\nഎന്റെ എക്സൽ\nഷീറ്റിലുണ്ട്!\"", [
 ("C", "ഫാത്തിമേ, ഇൻവെസ്റ്റർ ക്യാപ് ടേബിൾ ചോദിച്ചു. എന്താ ഈ സാധനം?"),
 ("A", "അത് എന്റെ എക്സൽ ഷീറ്റിലുണ്ട് ഷഹീനേ. ആർക്ക് എത്ര ഷെയർ എന്ന് ഞാൻ എഴുതി വെച്ചിട്ടുണ്ട്!"),
 ("B", "ക്യാപ് ടേബിൾ എന്നാൽ അതുതന്നെ മോളേ: ഫൗണ്ടർമാർ, ഇൻവെസ്റ്റർമാർ, ഇസോപ് പൂൾ, ആർക്ക് എത്ര ഷെയർ."),
 ("B", "പക്ഷേ ഷീറ്റ് മാത്രം പോരാ. കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സുമായും ROC ഫയലിംഗുമായും അത് ഒത്തുപോകണം."),
 ("A", "അപ്പോ എക്സൽ കണക്കല്ല, കമ്പനിയുടെ രേഖയാണ് യഥാർത്ഥ കണക്ക്!")],
 dict(title="ക്യാപ് ടേബിൾ ഒത്തുനോക്കാൻ", rows=[("ഷെയർ സർട്ടിഫിക്കറ്റ് / ഡീമാറ്റ്", "ഒത്തുപോണം"), ("രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്", "പുതുക്കിയത്"), ("ROC ഫയലിംഗ്", "ഓരോ ഇഷ്യൂവിനും")], total=("എക്സൽ മാത്രം", "പോരാ")),
 ["ഷീറ്റ് കമ്പനിയുടെ രേഖകൾ കണ്ട് എഴുതുക, മറിച്ചല്ല.", "ഓരോ മാറ്റത്തിനും ശേഷം ഷീറ്റും രജിസ്റ്ററും ഒരുമിച്ച് പുതുക്കുക."],
 "ഷീറ്റ് കണക്കല്ല,\nരേഖയാണ് കണക്ക്", CTA_CAPTABLE, mentor="B", series=SER, ep=1, next="പേപ്പർ സർട്ടിഫിക്കറ്റോ ഡീമാറ്റോ?", scene="home", theme="faq",
 cap_ml="ക്യാപ് ടേബിൾ എന്നാൽ ആർക്ക് എത്ര ഷെയർ എന്ന പട്ടിക: ഫൗണ്ടർമാർ, ഇൻവെസ്റ്റർമാർ, ഇസോപ് (ജീവനക്കാർക്കുള്ള ഷെയർ ഓപ്ഷൻ) പൂൾ. അത് ഷെയർ സർട്ടിഫിക്കറ്റ് അല്ലെങ്കിൽ ഡീമാറ്റ്, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്, ROC ഫയലിംഗ് എന്നിവയുമായി ഒത്തുപോകണം. നിങ്ങളുടെ ക്യാപ് ടേബിൾ എവിടെയാണ്?",
 cap_en="Fathima thought her Excel sheet was the cap table. A cap table shows who owns how many shares (founders, investors, ESOP pool), but it must match the company's own records: share certificates or demat records, the register of members and the ROC (Registrar of Companies) filings. Where is yours?",
 cap_mg="Cap table ennaal aarkku ethra share enna pattika: founders, investors, ESOP pool. Athu share certificate allenkil demat, register of members, ROC filing ennivayumaayi otthupokanam. Ningalude cap table evideyaanu?")

toon("ctx02", "demat_due", "B", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ"}, "അലമാരയിൽ\nഷെയർ സർട്ടിഫിക്കറ്റ്.\nഇത് മതിയോ?", [
 ("A", "അമ്മാവാ, ഞങ്ങളുടെ ഷെയർ സർട്ടിഫിക്കറ്റുകൾ അലമാരയിൽ ഭദ്രമായി ഉണ്ട്. ഇനി ഒന്നും വേണ്ടല്ലോ?"),
 ("B", "ഷെയർ സർട്ടിഫിക്കറ്റ് പേപ്പർ രേഖയാണ് മോളേ. ഡീമാറ്റ് എന്നാൽ അതേ ഷെയർ ഇലക്ട്രോണിക് അക്കൗണ്ടിൽ സൂക്ഷിക്കുന്നത്."),
 ("A", "ഞങ്ങൾക്ക് ഡീമാറ്റ് നിർബന്ധമാണോ?"),
 ("B", "സ്മോൾ കമ്പനി അല്ലാത്ത പ്രൈവറ്റ് കമ്പനികൾ ഷെയർ ഇഷ്യൂവും കൈമാറ്റവും ഡീമാറ്റിൽ മാത്രം ചെയ്യണം. സ്മോൾ കമ്പനികൾക്ക് ഇളവുണ്ട്."),
 ("A", "അപ്പോ ആദ്യം ഞങ്ങൾ സ്മോൾ കമ്പനി ആണോ എന്ന് ഉറപ്പാക്കണം!")],
 dict(title="പേപ്പറോ ഡീമാറ്റോ", rows=[("സ്മോൾ കമ്പനി", "ഇളവ്"), ("മറ്റ് പ്രൈവറ്റ് കമ്പനി", "ഡീമാറ്റ്"), ("പുതിയ ഇഷ്യൂവിന് മുമ്പ്", "പ്രൊമോട്ടർ ഷെയർ ഡീമാറ്റിൽ")], total=("അലമാര മാത്രം", "ഉറപ്പല്ല")),
 ["കമ്പനി ഏത് വിഭാഗമാണെന്ന് ആദ്യം ഉറപ്പാക്കുക.", "പുതിയ ഇഷ്യൂ പ്ലാൻ ചെയ്യും മുമ്പ് ഡീമാറ്റ് നോക്കുക."],
 "അലമാരയിൽ ഭദ്രം,\nനിയമത്തിൽ ഉറപ്പോ?", CTA_SHARES, mentor="B", series=SER, ep=2, next="പുതിയ ഇൻവെസ്റ്റർ വന്നാൽ എന്റെ ശതമാനം?", scene="office", theme="new",
 cap_ml="ഷെയർ സർട്ടിഫിക്കറ്റ് പേപ്പർ രേഖ; ഡീമാറ്റ് എന്നാൽ ഷെയർ ഇലക്ട്രോണിക് ആയി സൂക്ഷിക്കുന്നത്. MCA നിയമപ്രകാരം സ്മോൾ കമ്പനി അല്ലാത്ത പ്രൈവറ്റ് കമ്പനികൾ ഇഷ്യൂവും കൈമാറ്റവും ഡീമാറ്റിൽ ചെയ്യണം; സ്മോൾ കമ്പനികൾക്ക് ഇളവ്. നിങ്ങളുടേത് ഏതാണ്?",
 cap_en="Fathima's share certificates sit safely in a cupboard. A share certificate is the paper record; demat means holding the same shares electronically. Under MCA (Ministry of Corporate Affairs) rules, private companies other than small companies must issue and transfer shares only in demat form; small companies are exempt. Which is yours?",
 cap_mg="Share certificate paper rekha; demat ennaal share electronic aayi sookshikkunnathu. Small company allaatha private company-kal issue-um transfer-um demat-il cheyyanam; small company-kalkku ilavu. Ningaludethu ethaanu?")

toon("ctx03", "founder_split", "A", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ", "C": "ഷഹീൻ"}, "\"ഇൻവെസ്റ്റർ വന്നാലും\nഎന്റെ 50%\nഅങ്ങനെതന്നെ!\"", [
 ("C", "ഫാത്തിമേ, പുതിയ ഇൻവെസ്റ്റർ വന്നാലും നിന്റെ അമ്പത് ശതമാനം അങ്ങനെതന്നെ നിൽക്കുമല്ലോ?"),
 ("A", "പിന്നല്ലാതെ! എന്റെ ഷെയർ ഞാൻ ആർക്കും കൊടുക്കുന്നില്ലല്ലോ."),
 ("B", "ഷെയർ എണ്ണം അതേ മോളേ, പക്ഷേ പുതിയ ഷെയർ ഇറക്കുമ്പോൾ ആകെ എണ്ണം കൂടും. അതാണ് ഡൈല്യൂഷൻ."),
 ("B", "100-ൽ 50 ആയിരുന്നു. 25 പുതിയ ഷെയർ ഇറക്കിയാൽ 125-ൽ 50. ശതമാനം 40 ആയി."),
 ("A", "ഷെയർ കുറഞ്ഞില്ല, ശതമാനം കുറഞ്ഞു. ഓരോ റൗണ്ടിലും ഇത് കണക്കാക്കണം!")],
 dict(title="ഡൈല്യൂഷൻ കണക്ക്", rows=[("മുമ്പ്", "100-ൽ 50 = 50%"), ("പുതിയ ഷെയർ", "25"), ("ശേഷം", "125-ൽ 50 = 40%")], total=("ഷെയർ എണ്ണം", "അതേ; ശതമാനം കുറയും")),
 ["ഓരോ റൗണ്ടിനും മുമ്പ് ശേഷമുള്ള ശതമാനം കണക്കാക്കുക.", "ഇസോപ് പൂളും ഈ കണക്കിൽ ഉൾപ്പെടുത്തുക."],
 "ഷെയർ അതേ,\nശതമാനം കുറയും", CTA_CAPTABLE, mentor="B", series=SER, ep=3, next="ഷഹീന്റെ ഷെയർ അനിയന് കൈമാറാമോ?", scene="teashop", theme="crm",
 cap_ml="ഡൈല്യൂഷൻ: പുതിയ ഷെയർ ഇറക്കുമ്പോൾ നിങ്ങളുടെ ഷെയർ എണ്ണം അതേ, പക്ഷേ ശതമാനം കുറയും. 100-ൽ 50 ഉള്ളയാൾക്ക് 25 പുതിയ ഷെയർ വന്നാൽ 125-ൽ 50, അതായത് 40%. നിങ്ങൾ ഈ കണക്ക് ചെയ്തിട്ടുണ്ടോ?",
 cap_en="Her friend thinks her 50% stays 50% when an investor comes in. Dilution: each new round adds shares, so existing holders keep the same number but a smaller percentage. 50 of 100 shares is 50%; after 25 new shares it's 50 of 125, or 40%. Have you worked yours out?",
 cap_mg="Dilution: puthiya share irakkumpol ningalude share ennam athe, pakshe shathamaanam kurayum. 100-il 50 ullayaalkku 25 puthiya share vannaal 125-il 50, athaayathu 40%. Ningal ee kanakku cheythittundo?")

toon("ctx04", "share_transfer", "B", {"A": "ഫാത്തിമ", "B": "അമ്മാവൻ", "C": "ഷഹീൻ"}, "\"എന്റെ ഷെയർ\nഅനിയന് കൊടുത്തു,\nവാക്കാൽ\"", [
 ("C", "ഫാത്തിമേ, എന്റെ കുറച്ച് ഷെയർ ഞാൻ അനിയന് കൊടുത്തു. വീട്ടിൽ പറഞ്ഞു, കഴിഞ്ഞു."),
 ("A", "അമ്മാവാ, അങ്ങനെ കൊടുത്താൽ മതിയോ?"),
 ("B", "പോരാ. ഷെയർ കൈമാറ്റവും കമ്പനിയുടെ രേഖയിൽ വരണം: രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് പുതുക്കണം, ROC ഫയലിംഗും വേണം."),
 ("B", "സ്മോൾ കമ്പനി അല്ലെങ്കിൽ കൈമാറ്റം ഡീമാറ്റിൽ മാത്രം. പിന്നെ ക്യാപ് ടേബിളും മാറ്റണം."),
 ("C", "അപ്പോ രേഖയിൽ ഇപ്പോഴും ഷെയർ എന്റെ പേരിൽ തന്നെ!")],
 dict(title="ഷെയർ കൈമാറ്റം", rows=[("രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്", "പുതുക്കുക"), ("ROC ഫയലിംഗ്", "ചെയ്യുക"), ("ഡീമാറ്റ്", "ബാധകമെങ്കിൽ")], total=("വീട്ടിൽ പറഞ്ഞാൽ", "കൈമാറ്റമല്ല")),
 ["കൈമാറ്റം കഴിഞ്ഞാൽ ക്യാപ് ടേബിളും രജിസ്റ്ററും ഒരേ ദിവസം പുതുക്കുക.", "ഡ്യൂ ഡിലിജൻസിൽ ഓരോ കൈമാറ്റവും പരിശോധിക്കും."],
 "പറഞ്ഞാൽ പോരാ,\nരേഖയിൽ വരണം", CTA_SHARES, mentor="B", series=SER, ep=4, next="ഇൻവെസ്റ്റർ രേഖകൾ ഒത്തുനോക്കുമ്പോൾ", scene="shop", theme="faq",
 cap_ml="ഷെയർ കൈമാറ്റം വീട്ടിൽ പറഞ്ഞാൽ പൂർത്തിയാകില്ല. രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് പുതുക്കണം, ROC ഫയലിംഗ് വേണം, സ്മോൾ കമ്പനി അല്ലെങ്കിൽ ഡീമാറ്റിൽ മാത്രം. ക്യാപ് ടേബിളും മാറ്റണം. നിങ്ങളുടെ കൈമാറ്റം രേഖയിലുണ്ടോ?",
 cap_en="Shaheen gave some shares to his brother just by telling the family. A share transfer must reach the company's records: the register of members updated and the ROC filing done, in demat form unless it's a small company, and the cap table changed too. Is your transfer on record?",
 cap_mg="Share transfer veettil paranjaal poorthiyaakilla. Register of members puthukkanam, ROC filing venam, small company allenkil demat-il maathram. Cap table-um maattanam. Ningalude transfer rekhayil undo?")
