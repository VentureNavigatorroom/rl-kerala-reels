# Contract tips 03 (3 Dec 12:17 refill): duo3d tip scenes. theme="tip". Facts only from topics.FACTS_CONTRACT. General information, not legal advice; no stamp duty amounts, no fees.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, S, C, T, topics = _h.duo, _h.S, _h.C, _h.T, _h.topics
CTA_CONTRACT, CTA_VENDOR = topics.CTA_CONTRACT, topics.CTA_VENDOR

duo("kct006", "vendor_deal", "B", "office", "ഒപ്പിടും മുമ്പ്\nകരാറിൽ\nഈ 9 വാക്ക് തിരയൂ", [
 ("A","wide","സുനിലേ, സപ്ലയർ കരാർ ഇന്ന് ഒപ്പിടണം. പത്ത് പേജ്. എവിടെ നോക്കണം?"),
 ("V","V","റസിയേ, ആദ്യം മൂന്ന്: ആരൊക്കെ കക്ഷികൾ, എന്ത് പണി അല്ലെങ്കിൽ സാധനം, പേയ്മെന്റ് ടേംസ്."),
 ("V","wide","പിന്നെ മൂന്ന്: ഡെലിവറി സമയം, പണിയുടെ ഉടമസ്ഥത, രഹസ്യ സൂക്ഷിപ്പ്."),
 ("A","A","ബാക്കി മൂന്ന്?"),
 ("V","V","ബാധ്യതയുടെ പരിധി, കരാർ നിർത്തൽ, തർക്കം എങ്ങനെ തീർക്കും. ഒന്ന് കാണാനില്ലെങ്കിൽ ചോദിക്ക്.")],
 "3 + 3 + 3\nഒപ്പിന് മുമ്പ്", CTA_VENDOR, theme="tip",
 cap_ml="കരാർ ഒപ്പിടും മുമ്പ് 9 കാര്യം: കക്ഷികൾ, പണി അല്ലെങ്കിൽ സാധനം, പേയ്മെന്റ് ടേംസ്, ഡെലിവറി, പണിയുടെ ഉടമസ്ഥത (IP), രഹസ്യ സൂക്ഷിപ്പ്, ബാധ്യതാ പരിധി, കരാർ നിർത്തൽ, തർക്ക പരിഹാരം. പൊതു വിവരം മാത്രം, നിയമോപദേശമല്ല. ഇതിൽ ഏതാണ് നിങ്ങളുടെ കരാറിൽ ഇല്ലാത്തത്?",
 cap_en="Nine things to find before you sign a contract: the parties, the work or goods, payment terms, delivery, who owns the work (IP), confidentiality, liability limits, termination and dispute resolution. General information, not legal advice. Which one is missing from yours?",
 cap_mg="Karaar oppidum mumpu 9 kaaryam: kakshikal, pani allenkil saadhanam, payment terms, delivery, paniyude udamastha (IP), rahasya sookshippu, baadhyathaa paridhi, karaar nirthal, tharkka parihaaram. Pothu vivaram maathram, niyamopadeshamalla. Ithil ethaanu ningalude karaaril illaathathu?")

duo("kct007", "freelance_service", "B", "home", "സ്റ്റാമ്പ് ഇല്ലാത്ത\nകരാർ\nതെളിവായി എടുക്കുമോ?", [
 ("A","wide","ദീപക്കേ, ക്ലയന്റുമായുള്ള കരാർ വെള്ള പേപ്പറിൽ ആണ്. സ്റ്റാമ്പ് വേണോ?"),
 ("V","V","ഹിബേ, കേരളത്തിൽ കേരള സ്റ്റാമ്പ് ആക്ട് ബാധകം. ശരിയായി സ്റ്റാമ്പ് ചെയ്യാത്ത കരാർ തെളിവായി എടുക്കാൻ വിസമ്മതിക്കാം."),
 ("A","A","പിന്നെ ഒരിക്കലും പറ്റില്ലേ?"),
 ("V","wide","കുറവുള്ള ഡ്യൂട്ടിയും പിഴയും അടച്ചാലേ പറ്റൂ. ഇ-സ്റ്റാമ്പിംഗ് ഉണ്ട്, ഒപ്പിടുമ്പോൾ തന്നെ ചെയ്യാം."),
 ("V","V","തർക്കം വന്നിട്ട് സ്റ്റാമ്പ് തിരയരുത്.")],
 "ഒപ്പിന്റെ ദിവസം\nസ്റ്റാമ്പും", CTA_CONTRACT, theme="tip",
 cap_ml="കേരളത്തിൽ കരാറുകൾക്ക് കേരള സ്റ്റാമ്പ് ആക്ട്, 1959 ബാധകം. ശരിയായി സ്റ്റാമ്പ് ചെയ്യാത്ത കരാർ, കുറവുള്ള ഡ്യൂട്ടിയും പിഴയും അടയ്ക്കും വരെ തെളിവായി എടുക്കാതിരിക്കാം. ഇ-സ്റ്റാമ്പിംഗ് ലഭ്യമാണ്. പൊതു വിവരം മാത്രം, നിയമോപദേശമല്ല. നിങ്ങളുടെ കരാർ സ്റ്റാമ്പ് ചെയ്തതാണോ?",
 cap_en="In Kerala, agreements fall under the Kerala Stamp Act, 1959. An agreement that is not properly stamped can be refused as evidence until the deficit duty and a penalty are paid. E-stamping is available. General information, not legal advice. Is yours stamped?",
 cap_mg="Kerala-yil karaarukalkku Kerala Stamp Act, 1959 baadhakam. Shariyaayi stamp cheyyaatha karaar, kuravulla duty-yum pizhayum adakkum vare thelivaayi edukkaathirikkaam. E-stamping labhyamaanu. Pothu vivaram maathram, niyamopadeshamalla. Ningalude karaar stamp cheythathaano?")
