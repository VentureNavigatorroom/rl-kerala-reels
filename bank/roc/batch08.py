# ROC batch 08 (2 Dec, 08:17 run): "What is X?" explainer reels for ROC glossary terms (plain-words rule):
# ROC itself, AOC-4, MGT-7 / MGT-7A, DIR-3 KYC, LLP Form 11 vs Form 8. New people, jobs and scenes.
# Facts only from topics.FACTS_ROC. People, sectors and towns invented. No prices of ours.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_ROC = topics.CTA_ROC

# new, explainer: what is the ROC (a new founder thinks registration was the last step)
duo("rcd019", "new_company_roc", "B", "library", "\"ROC-ൽ ഫയൽ ചെയ്തോ?\"\nROC ആരാ?\nഒരു ഓഫീസറാണോ?", [
 ("A","wide","അനൂപേ, കമ്പനി തുടങ്ങിയിട്ട് 2 മാസം. ഓഡിറ്റർ ചോദിച്ചു, ROC-ൽ എന്തൊക്കെ ഫയൽ ചെയ്യണമെന്ന് അറിയാമോന്ന്. ROC ആരാ?"),
 ("V","V","ഗ്രീഷ്മേ, ROC എന്നാൽ രജിസ്ട്രാർ ഓഫ് കമ്പനീസ്. കമ്പനികൾ ഫോമുകളും വാർഷിക റിട്ടേണുകളും കൊടുക്കുന്ന MCA ഓഫീസ്."),
 ("A","A","രജിസ്ട്രേഷൻ കഴിഞ്ഞാൽ അവരുമായി ബന്ധം തീർന്നില്ലേ?"),
 ("V","V","ഇല്ല. 180 ദിവസത്തിനകം INC-20A, പിന്നെ എല്ലാ വർഷവും AGM, AOC-4, MGT-7. ബിസിനസ് ഇല്ലെങ്കിലും."),
 ("A","A","അപ്പോ സർട്ടിഫിക്കറ്റ് തുടക്കം മാത്രം."),
 ("V","wide","രജിസ്ട്രേഷൻ ഒരു ദിവസം. ROC എല്ലാ വർഷവും.")],
 "രജിസ്ട്രേഷൻ ഒരു ദിവസം,\nROC എല്ലാ വർഷവും", CTA_ROC, theme="new",
 cap_ml="ROC എന്നാൽ രജിസ്ട്രാർ ഓഫ് കമ്പനീസ്: കമ്പനികൾ ഫോമുകളും വാർഷിക റിട്ടേണുകളും ഫയൽ ചെയ്യുന്ന MCA ഓഫീസ്. 180 ദിവസത്തിനകം INC-20A, പിന്നെ എല്ലാ വർഷവും AGM, AOC-4, MGT-7, ബിസിനസ് ഇല്ലെങ്കിലും. പുതിയ കമ്പനി തുടങ്ങിയ ഒരാൾക്ക് അയക്കൂ.",
 cap_en="ROC means Registrar of Companies: the MCA office where companies file their forms and annual returns. INC-20A within 180 days, then every year an AGM, AOC-4 and MGT-7, even with no business. Send this to someone who just registered a company.",
 cap_mg="ROC ennaal Registrar of Companies: companies forms-um annual returns-um file cheyyunna MCA office. 180 divasathinakam INC-20A, pinne ellaa varshavum AGM, AOC-4, MGT-7, business illenkilum. Puthiya company thudangiya oraalkku ayakku.")

# faq, explainer: what AOC-4 is (a bakery company's accounts are audited but not filed)
duo("rcd020", "new_company_roc", "B", "bakery", "\"ഓഡിറ്റ് കഴിഞ്ഞു,\nഫയൽ റെഡി.\"\nROC-ൽ കൊടുത്തോ?", [
 ("A","wide","സാബൂ, ഓഡിറ്റ് കഴിഞ്ഞു, AGM-ഉം നടത്തി. ബാലൻസ് ഷീറ്റ് ഫയലിൽ ഭദ്രമായി ഇരിപ്പുണ്ട്. ഇനി എന്താ?"),
 ("V","V","ജിഷേ, ഫയലിൽ ഇരുന്നാൽ പോരാ. ആ കണക്കുകൾ ROC-ൽ ഫയൽ ചെയ്യുന്ന ഫോമാണ് AOC-4."),
 ("A","A","അതിന് എത്ര സമയം ഉണ്ട്?"),
 ("V","V","AGM കഴിഞ്ഞ് 30 ദിവസത്തിനകം. വൈകിയാൽ ദിവസം 100 രൂപ, പരിധിയില്ല."),
 ("A","A","അപ്പോ AGM കഴിഞ്ഞ ദിവസം മുതൽ കൗണ്ട് തുടങ്ങി."),
 ("V","wide","കണക്ക് അലമാരയിൽ അല്ല, ROC-ൽ എത്തണം.")],
 "കണക്ക് അലമാരയിൽ അല്ല,\nROC-ൽ എത്തണം", CTA_ROC, theme="faq",
 cap_ml="AOC-4 എന്നാൽ കമ്പനിയുടെ ഓഡിറ്റ് ചെയ്ത കണക്കുകൾ ROC-ൽ ഫയൽ ചെയ്യുന്ന ഫോം. AGM കഴിഞ്ഞ് 30 ദിവസത്തിനകം വേണം. വൈകിയാൽ ദിവസം 100 രൂപ, പരിധിയില്ലാതെ. നിങ്ങളുടെ AGM കഴിഞ്ഞോ?",
 cap_en="AOC-4 is the form that files a company's audited financial statements with the ROC, within 30 days of the AGM. Late filing costs Rs 100 a day with no cap. Has your AGM happened yet?",
 cap_mg="AOC-4 ennaal company-yude audit cheytha kanakkukal ROC-il file cheyyunna form. AGM kazhinju 30 divasathinakam venam. Vaikiyaal divasam 100 roopa, paridhiyillaathe. Ningalude AGM kazhinjo?")

# faq, explainer: MGT-7 vs MGT-7A (a small tailoring company thinks AOC-4 was the annual return)
duo("rcd021", "new_company_roc", "B", "tailor", "\"AOC-4 കൊടുത്തു,\nവർഷത്തെ പണി തീർന്നു\"\nഇല്ല, ഒന്നുകൂടി", [
 ("A","wide","മോഹനേട്ടാ, നമ്മുടെ സ്റ്റിച്ചിംഗ് കമ്പനിയുടെ AOC-4 കൊടുത്തു. ഈ വർഷത്തെ ROC പണി തീർന്നല്ലോ."),
 ("V","V","ഉഷേ, AOC-4 കണക്കുകൾക്ക്. കമ്പനിയുടെ വാർഷിക റിട്ടേൺ വേറെയാണ്: MGT-7. ചെറിയ കമ്പനികൾക്ക് MGT-7A."),
 ("A","A","അതിൽ എന്താ കൊടുക്കേണ്ടത്?"),
 ("V","V","ഡയറക്ടർമാർ, ഷെയർ ഹോൾഡർമാർ, ഷെയറുകൾ, മീറ്റിംഗുകൾ. AGM കഴിഞ്ഞ് 60 ദിവസത്തിനകം."),
 ("A","A","ഒന്ന് കണക്ക്, മറ്റേത് കമ്പനിയുടെ വിവരം."),
 ("V","wide","രണ്ട് ഫോം, രണ്ട് ഡെഡ്‌ലൈൻ. ഒന്ന് മറന്നാലും ലേറ്റ് ഫീ.")],
 "രണ്ട് ഫോം,\nരണ്ട് ഡെഡ്‌ലൈൻ", CTA_ROC, theme="faq",
 cap_ml="AOC-4 കമ്പനിയുടെ കണക്കുകൾക്ക്; MGT-7 (ചെറിയ കമ്പനികൾക്ക് MGT-7A) കമ്പനിയുടെ വാർഷിക റിട്ടേൺ: ഡയറക്ടർമാർ, ഷെയർ ഹോൾഡർമാർ, മീറ്റിംഗുകൾ. AOC-4 AGM കഴിഞ്ഞ് 30 ദിവസത്തിനകം, MGT-7 60 ദിവസത്തിനകം. രണ്ടും കൊടുത്തോ?",
 cap_en="AOC-4 files the accounts; MGT-7 (MGT-7A for small companies) is the company's annual return: directors, shareholders, meetings. AOC-4 is due within 30 days of the AGM, MGT-7 within 60 days. Have you filed both?",
 cap_mg="AOC-4 company-yude kanakkukalkku; MGT-7 (cheriya companies-nu MGT-7A) company-yude annual return: directors, shareholders, meetings. AOC-4 AGM kazhinju 30 divasathinakam, MGT-7 60 divasathinakam. Randum koduttho?")

# new, explainer: DIR-3 KYC is per director (a pharmacy company with a director abroad)
duo("rcd022", "nri_director", "B", "pharmacy", "\"കമ്പനിയുടെ KYC കഴിഞ്ഞു.\"\nനിന്റെ KYC\nകഴിഞ്ഞോ?", [
 ("A","wide","പ്രവീണേ, ഫാർമസി കമ്പനിയുടെ ROC ഫോമുകൾ എല്ലാം കൊടുത്തു. ഇനി ഒന്നും ബാക്കി ഇല്ലല്ലോ."),
 ("V","V","സിനീ, DIR-3 KYC? അത് കമ്പനിക്കല്ല, ഓരോ ഡയറക്ടർക്കും വെവ്വേറെ. സെപ്റ്റംബർ 30-നകം."),
 ("A","A","ചേട്ടൻ കുവൈറ്റിലാണ്, പേരിന് മാത്രം ഡയറക്ടർ. അതിനും വേണോ?"),
 ("V","V","പേരിന് ആയാലും ഡയറക്ടർ ഡയറക്ടറാ. ഗൾഫിലുള്ള ഡയറക്ടർക്കും KYC വേണം."),
 ("A","A","ഇന്ന് രാത്രി ചേട്ടനെ വിളിക്കാം."),
 ("V","wide","കമ്പനിക്ക് ഫോം. ഡയറക്ടർക്ക് KYC.")],
 "കമ്പനിക്ക് ഫോം,\nഓരോ ഡയറക്ടർക്കും KYC", CTA_ROC, theme="new",
 cap_ml="DIR-3 KYC കമ്പനിയുടെ ഫോമല്ല, ഓരോ ഡയറക്ടറുടെയും KYC ആണ്, സെപ്റ്റംബർ 30-നകം. പേരിന് മാത്രം ഡയറക്ടറായവർക്കും ഗൾഫിലുള്ളവർക്കും വേണം. ഡയറക്ടറായ ഒരു പ്രവാസിക്ക് അയക്കൂ.",
 cap_en="DIR-3 KYC is not a company form: every director files their own KYC by 30 September, including directors in name only and directors living in the Gulf. Send this to an NRI who is a director.",
 cap_mg="DIR-3 KYC company-yude form alla, oro director-teyum KYC aanu, September 30-nakam. Perinu maathram director aayavarkkum Gulf-il ullavarkkum venam. Director aaya oru pravaasikku ayakku.")

# faq, explainer: LLP Form 11 vs Form 8 (a two-partner design LLP)
duo("rcd023", "llp_owner", "B", "salon", "\"LLP ഫോം 11\nകൊടുത്തു.\"\nഫോം 8 എവിടെ?", [
 ("A","wide","വിനീതേ, നമ്മുടെ സലൂൺ LLP-യുടെ ഫോം 11 മെയ് മാസം കൊടുത്തു. ഈ വർഷം ഫ്രീ ആയി."),
 ("V","V","സോണിയേ, ഫോം 11 വാർഷിക റിട്ടേൺ, പങ്കാളികളുടെ വിവരം. കണക്കുകൾക്ക് വേറെ ഫോം ഉണ്ട്: ഫോം 8."),
 ("A","A","അതിന്റെ ഡേറ്റ് എപ്പോഴാ?"),
 ("V","V","ഒക്ടോബർ 30-നകം. ഫോം 11 മെയ് 30-നകം. ബിസിനസ് ഇല്ലാത്ത വർഷവും രണ്ടും വേണം."),
 ("A","A","മെയ് കഴിഞ്ഞാൽ ഒക്ടോബർ. കലണ്ടറിൽ ഇടാം."),
 ("V","wide","LLP-ക്ക് രണ്ട് ഫോം. ഒന്ന് കൊടുത്ത് ഉറങ്ങരുത്.")],
 "LLP-ക്ക് രണ്ട് ഫോം,\nഒന്ന് കൊടുത്ത് ഉറങ്ങരുത്", CTA_ROC, theme="faq",
 cap_ml="LLP (പങ്കാളികളുടെ ബാധ്യത പരിമിതമായ പാർട്ണർഷിപ്പ്) ഓരോ വർഷവും രണ്ട് ഫോം കൊടുക്കണം: ഫോം 11 (വാർഷിക റിട്ടേൺ) മെയ് 30-നകം, ഫോം 8 (കണക്കുകൾ) ഒക്ടോബർ 30-നകം. ബിസിനസ് ഇല്ലാത്ത വർഷവും. LLP നടത്തുന്ന ഒരാൾക്ക് അയക്കൂ.",
 cap_en="An LLP (a partnership where partners' liability is limited) files two forms every year: Form 11 (annual return) by 30 May and Form 8 (accounts) by 30 October, even in a year with no business. Send this to someone who runs an LLP.",
 cap_mg="LLP (partners-nte baadhyatha parimithamaaya partnership) oro varshavum randu form kodukkanam: Form 11 (annual return) May 30-nakam, Form 8 (kanakkukal) October 30-nakam. Business illaatha varshavum. LLP nadathunna oraalkku ayakku.")
