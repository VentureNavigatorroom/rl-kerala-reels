# Tips and tricks 04 (3 Dec, refill): tip reels as duo3d scenes. theme="tip". Facts only from topics.FACTS_INV. Never investment advice or returns.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_INVEST, CTA_TERMSHEET, CTA_FUNDING = topics.CTA_INVEST, topics.CTA_TERMSHEET, topics.CTA_FUNDING

# tip: founder's three-question check before sending the bank account number to an investor
duo('vt012', 'founder_raising', "B", 'office', 'ഇൻവെസ്റ്റർ പണം\nഅയക്കാൻ റെഡി.\nനിങ്ങൾ റെഡിയോ?', [
 ("V","wide","ശ്വേതേ, ഏഞ്ചൽ ഇൻവെസ്റ്റർ നാളെ പണം അയക്കാം എന്ന് പറഞ്ഞു. കമ്പനിയുടെ അക്കൗണ്ട് നമ്പർ ഇപ്പോ അയക്കട്ടെ?"),
 ("A","A","ഗോകുലേ, നിൽക്ക്. മൂന്ന് ചോദ്യം. ഒന്ന്: നമ്മൾ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാണോ? ഷെയർ ഇറക്കാൻ അതിനേ പറ്റൂ."),
 ("V","V","അതെ, ശ്വേതേ. രണ്ട്?"),
 ("A","A","ഷെയർഹോൾഡർമാരുടെ സ്പെഷ്യൽ റെസല്യൂഷനും, ഇൻവെസ്റ്റർക്കുള്ള ഓഫർ ലെറ്ററായ PAS-4-ഉം റെഡിയാണോ? പണം അതിന് ശേഷം."),
 ("A","A","മൂന്ന്: പണം ഇൻവെസ്റ്ററുടെ സ്വന്തം അക്കൗണ്ടിൽ നിന്ന്, കമ്പനിയുടെ ഒരു പ്രത്യേക അക്കൗണ്ടിലേക്ക്. അത് തുറന്നോ?"),
 ("V","wide","മൂന്നിൽ ഒന്നേ ഉള്ളൂ. അക്കൗണ്ട് നമ്പർ അവസാനം അയക്കുന്ന കാര്യമാ, ആദ്യത്തേതല്ല.")],
 'അക്കൗണ്ട് നമ്പർ\nഅവസാനം', CTA_INVEST, names=("ശ്വേത", "ഗോകുൽ"), theme="tip",
 cap_ml='ഇൻവെസ്റ്റർക്ക് അക്കൗണ്ട് നമ്പർ അയക്കും മുമ്പ് മൂന്ന് ചോദ്യം: കമ്പനി പ്രൈവറ്റ് ലിമിറ്റഡ് ആണോ? സ്പെഷ്യൽ റെസല്യൂഷനും PAS-4 ഓഫർ ലെറ്ററും റെഡിയാണോ? പണം ഇൻവെസ്റ്ററുടെ സ്വന്തം അക്കൗണ്ടിൽ നിന്ന് കമ്പനിയുടെ പ്രത്യേക അക്കൗണ്ടിലേക്ക് വരുമോ? നിങ്ങൾക്ക് എത്ര യെസ്?',
 cap_en='Three questions before you send an investor your bank details: is the company a private limited company (only it can issue shares)? Are the special resolution and the PAS-4 offer letter ready? Will the money come from the investor\'s own account into a separate company account? How many yeses do you have?',
 cap_mg='Investor-kku account number ayakkum mumbu moonnu chodyam: company private limited aano? Special resolution-um PAS-4 offer letter-um ready aano? Paisa investor-ude swantham account-il ninnu company-yude prathyeka account-ilekku varumo? Ningalkku ethra yes?')

# tip: tag-along vs drag-along in plain words, and both need the Articles
duo('vt013', 'angel', "B", 'metro', 'ടാഗ്-അലോങ്,\nഡ്രാഗ്-അലോങ്:\nപേര് ഇരട്ട, പണി എതിര്', [
 ("V","wide","ദീപ്തീ, ഷെയർഹോൾഡേഴ്സ് എഗ്രിമെന്റിൽ ടാഗ്-അലോങ്, ഡ്രാഗ്-അലോങ് എന്ന് രണ്ട് വാക്ക്. ഒരക്ഷരമല്ലേ വ്യത്യാസം?"),
 ("A","A","വരുണേ, അക്ഷരം ഒന്ന്, അർത്ഥം നേരെ തിരിച്ച്. ടാഗ്-അലോങ്: വലിയ ഓഹരിക്കാർ ഷെയർ വിൽക്കുമ്പോൾ, ചെറിയവർക്കും അതേ ഡീലിൽ കൂടെ വിൽക്കാം."),
 ("V","V","അപ്പോ ഡ്രാഗ്-അലോങ്?"),
 ("A","A","ഭൂരിപക്ഷം കമ്പനി വിൽക്കാൻ തീരുമാനിച്ചാൽ, ചെറിയ ഓഹരിക്കാരും അതേ നിബന്ധനയിൽ കൂടെ വിൽക്കേണ്ടി വരും."),
 ("A","A","രണ്ടും കമ്പനിയെ ബാധിക്കണമെങ്കിൽ, കമ്പനിയുടെ നിയമപുസ്തകമായ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിലും എഴുതണം."),
 ("V","wide","ടാഗ് നമ്മളെ കൂടെ കൂട്ടും. ഡ്രാഗ് നമ്മളെ കൂടെ വലിക്കും.")],
 'ടാഗ് കൂട്ടും,\nഡ്രാഗ് വലിക്കും', CTA_TERMSHEET, names=("ദീപ്തി", "വരുൺ"), theme="tip",
 cap_ml='ടാഗ്-അലോങ്: വലിയ ഓഹരിക്കാർ വിൽക്കുമ്പോൾ ചെറിയവർക്കും അതേ ഡീലിൽ കൂടെ വിൽക്കാനുള്ള അവകാശം. ഡ്രാഗ്-അലോങ്: ഭൂരിപക്ഷം വിൽക്കാൻ തീരുമാനിച്ചാൽ ചെറിയവരും കൂടെ വിൽക്കേണ്ടി വരും. രണ്ടും ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിലും എഴുതണം. നിങ്ങളുടെ എഗ്രിമെന്റിൽ ഏതാണ് ഉള്ളത്?',
 cap_en='Tag-along lets smaller shareholders sell alongside when the bigger holders sell, on the same deal. Drag-along lets the majority make smaller holders sell too when the company is sold. Both bind the company only if they are also written into the Articles of Association. Which one is in your agreement?',
 cap_mg='Tag-along: valiya shareholders vilkkumbol cheriyavarkkum athe deal-il koode vilkkaanulla avakaasham. Drag-along: bhooripaksham vilkkaan theerumaanichaal cheriyavarum koode vilkkendi varum. Randum Articles of Association-ilum ezhuthanam. Ningalude agreement-il ethaanu ullathu?')
