# staff batch 01 (28 Nov night): seed 3D reels. Facts only from topics.FACTS_STAFF. No prices, no promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_STAFF, CTA_OFFERLETTER = topics.CTA_STAFF, topics.CTA_OFFERLETTER

duo('sad001', 'staff_left', 'A', 'office', 'ജീവനക്കാരൻ പോയി.\nക്ലയന്റുകളും\nകൂടെ പോയി', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സെയിൽസ് ജീവനക്കാരൻ പോയി. ക്ലയന്റ് ലിസ്റ്റും കൊണ്ടുപോയി.'), ('V', 'V', 'നേഹ, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ രഹസ്യസ്വഭാവ ക്ലോസ് ഉണ്ടായിരുന്നോ?'), ('A', 'A', 'ഇല്ല. ഒരു വരി ഓഫർ മാത്രം.'), ('V', 'V', 'രഹസ്യസ്വഭാവം, ക്ലയന്റ് ഡാറ്റ കമ്പനിയുടേത്, പോകുമ്പോൾ എല്ലാം തിരികെ. ഇവ എഴുതണം.'), ('A', 'wide', 'ജോലിയിലിരിക്കുമ്പോൾ ക്ലയന്റുകളെ കൊണ്ടുപോകരുതെന്നും.'), ('V', 'wide', 'ഒരു വരി ഓഫർ പോരാ.')],
 'ഒരു വരി ഓഫർ\nപോരാ', CTA_STAFF, theme='crm',
 cap_ml='സ്റ്റാഫ് അഗ്രിമെന്റിൽ രഹസ്യസ്വഭാവം, ക്ലയന്റ് ഡാറ്റ കമ്പനിയുടേത്, പോകുമ്പോൾ ലാപ്ടോപ്പും ഡാറ്റയും തിരികെ, ജോലിയിലിരിക്കുമ്പോൾ ക്ലയന്റുകളെ കൊണ്ടുപോകരുത് എന്നിവ വേണം. നിങ്ങളുടെ ജീവനക്കാർക്ക് ഒപ്പിട്ട അഗ്രിമെന്റ് ഉണ്ടോ?',
 cap_en='Their salesperson left and took the client list, and his offer was one line. A staff agreement needs confidentiality, client data owned by the company, return of laptops and data on exit, and no taking clients while employed. Do your staff have signed agreements?',
 cap_mg='Staff agreement-il confidentiality, client data company-yudethu, pokumbol laptop-um data-um thirike, joliyilirikkumbol clients-ine kondupokaruthu ennivaa venam. Ningalude jeevanakkaarkku oppitta agreement undo?')

duo('sad002', 'training_bond', 'B', 'library', 'രണ്ട് വർഷത്തെ\nനോൺ കോംപീറ്റ്.\nകോടതിയിൽ?', [('A', 'wide', 'അനൂപേ, എഗ്രിമെന്റിൽ എഴുതിയിട്ടുണ്ട്: വിട്ടാൽ രണ്ട് വർഷം എതിരാളിയുടെ അടുത്ത് ജോലി ചെയ്യരുത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇന്ത്യയിൽ ജോലി വിട്ട ശേഷമുള്ള അത്തരം നോൺ കോംപീറ്റ് സാധാരണ സാധുവല്ല.'), ('A', 'A', 'അപ്പോ എങ്ങനെ സംരക്ഷിക്കും?'), ('V', 'V', 'രഹസ്യസ്വഭാവ ക്ലോസ്, ജോലിയിൽ ഉണ്ടാക്കിയ IP കമ്പനിക്ക്, ജോലിയിലിരിക്കുമ്പോഴുള്ള നിയന്ത്രണം.'), ('A', 'wide', 'ട്രെയിനിംഗ് ബോണ്ടിനും മുഴുവൻ തുക കിട്ടണമെന്നില്ല. ന്യായമായ നഷ്ടപരിഹാരം മാത്രം.'), ('V', 'wide', 'നിരോധനം അല്ല, സംരക്ഷണം.')],
 'നിരോധനം അല്ല,\nസംരക്ഷണം', CTA_OFFERLETTER, theme='faq',
 cap_ml='സെക്ഷൻ 27 പ്രകാരം ജോലി വിട്ട ശേഷമുള്ള നോൺ കോംപീറ്റ് സാധാരണ സാധുവല്ല. രഹസ്യസ്വഭാവം, IP അസൈൻമെന്റ്, ജോലിയിലിരിക്കുമ്പോഴുള്ള നിയന്ത്രണം എന്നിവ ഉപയോഗിക്കൂ. ട്രെയിനിംഗ് ബോണ്ടിൽ ന്യായമായ നഷ്ടപരിഹാരം മാത്രം. നിങ്ങളുടെ അഗ്രിമെന്റിൽ നോൺ കോംപീറ്റ് ഉണ്ടോ?',
 cap_en='Their agreement bans joining a competitor for two years after leaving. Under Section 27, post-employment non-competes are generally void in India; rely on confidentiality, IP assignment and restrictions during employment, and training bonds only recover reasonable compensation. Does yours have a non-compete?',
 cap_mg='Section 27 prakaaram joli vitta sheshamulla non-compete saadhaarana saadhuvalla. Confidentiality, IP assignment, joliyilirikkumbozhulla niyanthranam upayogikku. Training bond-il nyaayamaaya nashtaparihaaram maathram. Ningalude agreement-il non-compete undo?')

duo('sad003', 'tech_team', 'A', 'rooftop', 'ഡെവലപ്പർ എഴുതിയ\nകോഡ് ആരുടേത്?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ ഡെവലപ്പർ പോകുന്നു. അവൻ എഴുതിയ കോഡ് അവന്റേതാണെന്ന് പറയുന്നു.'), ('V', 'V', 'ആര്യേ, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ IP ക്ലോസ് ഉണ്ടോ?'), ('A', 'A', 'ഇല്ല.'), ('V', 'V', 'ജോലിയിൽ ഉണ്ടാക്കുന്ന എല്ലാ കോഡും ഡിസൈനും കമ്പനിക്ക് എന്ന് വ്യക്തമായി എഴുതണം.'), ('A', 'wide', 'കൺസൾട്ടന്റുമാർക്ക് പ്രത്യേകിച്ചും. അവർക്ക് വേറെ കൺസൾട്ടന്റ് അഗ്രിമെന്റ്.'), ('V', 'wide', 'എഴുതിയാൽ കോഡ് കമ്പനിയുടേത്.')],
 'എഴുതിയാൽ കോഡ്\nകമ്പനിയുടേത്', CTA_STAFF, theme='new',
 cap_ml='ജീവനക്കാരും കൺസൾട്ടന്റുമാരും ജോലിയിൽ ഉണ്ടാക്കുന്ന കോഡും ഡിസൈനും കമ്പനിക്ക് എന്ന് അഗ്രിമെന്റിൽ വ്യക്തമായി എഴുതണം. കൺസൾട്ടന്റുമാർക്ക് പ്രത്യേക കൺസൾട്ടന്റ് അഗ്രിമെന്റ്. നിങ്ങളുടെ അഗ്രിമെന്റിൽ IP ക്ലോസ് ഉണ്ടോ?',
 cap_en='Their developer is leaving and says the code he wrote is his. Staff and consultant agreements should clearly assign all code and designs made on the job to the company, and consultants need their own consultant agreement. Does yours have an IP clause?',
 cap_mg='Jeevanakkaarum consultants-um joliyil undaakkunna code-um design-um company-kku ennu agreement-il vyakthamaayi ezhuthanam. Consultants-inu prathyeka consultant agreement. Ningalude agreement-il IP clause undo?')

