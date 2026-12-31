# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd156', 'raising_first', 'A', 'office', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം ഏത്?\nരേഖകൾ റെഡിയാണോ?', [('A', 'wide', 'രാഹുലേ, ആദ്യ റൗണ്ട് ഫണ്ടിംഗിന് ഡാറ്റ റൂം വേണം.'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റർ പരിശോധിക്കാൻ സുരക്ഷിത ഫോൾഡർ.'), ('A', 'A', 'രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് മുതൽ പാസ് ബുക്ക് വരെ.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ ഡീലുകൾ വേഗത്തിലാക്കും.')],
 'കൃത്യമായ രേഖകൾ\nവിശ്വാസം കൂട്ടും', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം എങ്ങനെ തയ്യാറാക്കണം എന്ന് നോക്കാം. സുരക്ഷിതമായി രേഖകൾ സൂക്ഷിക്കാൻ എന്തൊക്കെ വേണം? ഈ വിഷയം നിങ്ങൾക്ക് വ്യക്തമായോ?',
 cap_en='How to set up a data room for your first funding round. What documents do you need to keep secure? Did this help clear your doubts?',
 cap_mg='Aadhyam funding-ku data room engane thayarakanam enn nokam. Itha patti enth doubts undu?')

duo('drd157', 'investor_asked', 'B', 'library', 'ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിച്ചു.\nകയ്യിൽ ഒന്നുമില്ല!', [('A', 'wide', 'അനൂപേ, ഇൻവെസ്റ്റർ പെട്ടെന്ന് ഡാറ്റ റൂം ആവശ്യപ്പെട്ടു.'), ('V', 'V', 'ഗ്രീഷ്മേ, രേഖകൾ പലയിടത്തായി കിടക്കുന്നു.'), ('A', 'A', 'ആവശ്യത്തിന് ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ഇല്ല.'), ('V', 'wide', 'കൃത്യമായ തയ്യാറെടുപ്പുകൾ ഇല്ലെങ്കിൽ പണി കിട്ടും.')],
 'മുൻകൂട്ടി നോക്കൂ\nബുദ്ധിമുട്ട് ഒഴിവാക്കൂ', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിക്കുമ്പോൾ പെട്ടെന്ന് രേഖകൾ കിട്ടാൻ എന്ത് ചെയ്യണം? നിങ്ങളുടെ അഭിപ്രായങ്ങൾ താഴെ എഴുതുമോ?',
 cap_en='What to do when an investor suddenly asks for a data room and documents are missing? What are your thoughts on this?',
 cap_mg='Investor data room chodichal documents engane shari akam? Enthaanu ningalude abhiprayam?')

duo('drd158', 'loan_dd', 'A', 'rooftop', 'ബാങ്ക് ലോണിന് ഡാറ്റ റൂം വേണം.\nഅറിയാമോ ഇത്?', [('A', 'wide', 'ശ്യാമേ, ബാങ്കിൽ ലോൺ ചോദിക്കുമ്പോൾ ഡാറ്റ റൂം പരിശോധിക്കും.'), ('V', 'V', 'ആര്യേ, ജിഎസ്ടി റിട്ടേൺസും ബാങ്ക് സ്റ്റേറ്റ്മെന്റും വേണം.'), ('A', 'A', 'കണക്കുകൾ കൃത്യമല്ലെങ്കിൽ ലോൺ വൈകും.'), ('V', 'wide', 'എല്ലാ രേഖകളും ഒന്നിച്ച് സൂക്ഷിക്കുക.')],
 'ബാങ്ക് ലോണിന്\nകണക്കുകൾ പ്രധാനം', topics.CTAS['dr'][0], theme='new',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും എൻബിഎഫ്സി ധനസഹായങ്ങൾക്കും ഡാറ്റ റൂം എങ്ങനെ സഹായിക്കുന്നു? ഈ വിഷയത്തിൽ നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='How data rooms help with bank loans and NBFC funding. Feel free to ask your questions about this topic.',
 cap_mg='Bank loan-um data room-um തമ്മിൽ എന്ത് ബന്ധം? Ningalude doubts comment cheyyu.')

duo('drt161', 'messy_docs', 'B', 'classroom', '3 കാര്യം: ഡാറ്റ റൂമിൽ\nഈ തെറ്റുകൾ വരുത്തരുത്', [('A', 'wide', 'ആദർശേ, രേഖകൾ ചിതറി കിടക്കുന്നത് വലിയ പ്രശ്നമാണ്.'), ('V', 'V', 'നിമ്മീ, ഷെയർഹോൾഡർ കരാർ ഒപ്പിടാത്തത് റെഡ് ഫ്ലാഗ് ആണ്.'), ('A', 'A', 'പ്രൊജക്ഷനുകൾ പഴയതാകരുത്.'), ('V', 'wide', 'എല്ലാം കൃത്യമായി ഫോൾഡർ ചെയ്യുക.')],
 'തെറ്റുകൾ ഒഴിവാക്കൂ\nഡാറ്റ റൂം മിനുക്കൂ', topics.CTAS['dr'][1], theme='tip',
 cap_ml='ഡാറ്റ റൂം തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Key things to keep in mind while preparing your data room. Send this reel to a friend who is starting their business.',
 cap_mg='Data room tayarakkumbol sredhikenda karyangal. Indha reel business cheyyunna koottukarukku send cheyyu.')

