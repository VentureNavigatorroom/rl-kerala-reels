# fundfit: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd028', 'partnership_raise', 'A', 'home', 'പാർട്ണർഷിപ്പിലെ ഇൻവെസ്റ്റർ.\nഷെയർ എങ്ങനെ കൊടുക്കാം?\nതെറ്റിദ്ധാരണ ഒഴിവാക്കൂ.', [('A', 'wide', 'അരുണേ, എന്റെ പാർട്ണർഷിപ്പിൽ ഇൻവെസ്റ്റർ വേണം. ഷെയർ കൊടുക്കാം.'), ('V', 'V', 'സ്നേഹേ, പാർട്ണർഷിപ്പിൽ ഷെയർ എന്നുണ്ടോ? ഇല്ല.'), ('A', 'A', 'ഇൻവെസ്റ്റർ പാർട്ണറായി ചേരുമോ, അല്ലെങ്കിൽ എൽ.എൽ.പി ആക്കി മാറ്റണോ.'), ('V', 'wide', 'പാർട്ണർഷിപ്പിൽ ഷെയർ ഇല്ല. ബാധ്യത പങ്കിടണം.')],
 'പാർട്ണർഷിപ്പിൽ ഷെയർ ഇല്ല.\nപാർട്ണറായി വരണം.', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='പാർട്ണർഷിപ്പ് ഫേമിൽ ഇൻവെസ്റ്റർക്ക് ഷെയർ കൊടുക്കാൻ സാധ്യമല്ല. ഇവർ ഒരു പാർട്ണറായി ചേരുകയോ ബിസിനസ് എൽ.എൽ.പി ആക്കി മാറ്റുകയോ ആയിരിക്കണം. ഇത് തിരിച്ചറിഞ്ഞാൽ മാത്രം നിയമപരമായ സാധ്യതകൾ മനസ്സിലാക്കാം. നിങ്ങളുടെ ബിസിനസ് ഘടന ഏതാണ്?',
 cap_en='Partnership firms cannot issue shares to investors. The investor must join as a partner or the business must convert to an LLP. Understanding this clarifies the legal options available. What is your current business structure?',
 cap_mg='Partnership firm-il investor-ku share kodukkaan saadhya mall. Ivra oru partner-ayi cherukayyo business- enna LLP aakki maattukayyo aayirikkanam. Ith thirichiriththaal maaranam niyamapraaya saadhyathakal manassilaakkanam. Ningalude business ghatthana ethaanam?')

duo('ffd029', 'direct_import', 'A', 'metro', 'ചൈനയിൽ നിന്ന് നേരിട്ട് സ്റ്റോക്ക്.\nഏത് രേഖയാണ് ആദ്യം വേണ്ടത്?\nമറന്നാൽ കസ്റ്റംസ് അടച്ച് കിടക്കും.', [('A', 'wide', 'കിരണേ, ചൈനയിൽ നിന്ന് നേരിട്ട് സ്റ്റോക്ക് കൊണ്ടുവരാം. ലാഭം കുറയും.'), ('V', 'V', 'അഞ്ജലീ, ലാഭം കുറയുമോ? ഉണ്ടെങ്കിൽ ഏത് രേഖ വേണം?'), ('A', 'A', 'ഐ.ഇ.സി. ഇല്ലാതെ ഇറക്കുമതി ചെയ്യാൻ സാധ്യമല്ല. കസ്റ്റംസ് ഡ്യുറ്റി ഉണ്ട്.'), ('V', 'wide', 'ഐ.ഇ.സി. അപേക്ഷിക്കാൻ മുമ്പ് പ്രോഡക്റ്റ് നിയമങ്ങൾ പഠിക്കൂ.')],
 'ഐ.ഇ.സി. ഇല്ലാതെ ഇറക്കുമതി ഇല്ല.\nമാർജിൻ കണക്കുകൂട്ടൂ.', topics.CTAS['fundfit'][0], theme='new',
 cap_ml='പുറത്തുനിന്ന് നേരിട്ട് സ്റ്റോക്ക് കൊണ്ടുവരുന്നത് ലാഭകരമാണെന്ന് തോന്നാം. എന്നാൽ ഐ.ഇ.സി. ഇല്ലാതെ ഇത് ചെയ്യാൻ സാധ്യമല്ല. കസ്റ്റംസ് ഡ്യുറ്റിയും മറ്റ് നിയമങ്ങളും കണക്കിലെടുക്കണം. നിങ്ങളുടെ പ്രോഡക്റ്റിന് ഐ.ഇ.സി. വേണ്ടതാണോ?',
 cap_en='Importing stock directly seems profitable. But you cannot do it without an IEC. Customs duty and other rules must be considered. Does your product require an IEC?',
 cap_mg='Puraththuninndu neeridht stock koduvraattum laabakaramaneennna thonnam. Ennaale IEC illaathay ith cheyyaan saadhya mall. Customs dutyum mattiyum niyamangalum kannakiledukkanna. Ningalude product-in IEC vendathanam?')

duo('ffd030', 'returnee_expand', 'A', 'beach', 'ഗൾഫിൽ നിന്ന് തിരിച്ചുവന്നു.\nബിസിനസ് തുടങ്ങാൻ ഏത് ഷെമ?\nനോർക്ക മാത്രമല്ല.', [('A', 'wide', 'നിഖിലേ, ഗൾഫിൽ നിന്ന് വന്നു. കൊല്ലത്തിൽ ബിസിനസ് തുടങ്ങാം.'), ('V', 'V', 'ദിവ്യേ, ഏത് ഷെമ ഉപയോഗിക്കാം? നോർക്ക മാത്രമാണോ?'), ('A', 'A', 'നോർക്കയ്ക്ക് സ്വന്തം നിയമങ്ങൾ ഉണ്ട്. പി.എം.ഇ.ജി.പി പുതിയ യൂണിറ്റുകൾക്കാണ്.'), ('V', 'wide', 'നിങ്ങളുടെ യോഗ്യത പരിശോധിച്ച് ശരിയായ ഷെമ തിരഞ്ഞെടുക്കൂ.')],
 'യോഗ്യത പരിശോധിക്കൂ.\nശരിയായ ഷെമ തിരഞ്ഞെടുക്കൂ.', topics.CTAS['fundfit'][1], theme='crm',
 cap_ml='ഗൾഫിൽ നിന്ന് മലയാളത്തിലേക്ക് തിരിച്ചുവരുന്നവർക്കു വേണ്ടി നിരവധി സർക്കാർ ഷെമുകൾ ഉണ്ട്. നോർക്കയ്ക്ക് സ്വന്തം നിയമങ്ങളുണ്ട്. പി.എം.ഇ.ജി.പി പ്രധാനമായും പുതിയ യൂണിറ്റുകൾക്കാണ്. നിങ്ങളുടെ ബിസിനസ് അനുയോജ്യമാണോ എന്നറിയാം.',
 cap_en='There are many government schemes for returnees from the Gulf. Norka has its own specific rules. PMEGP is mainly for new units. Find out if your business qualifies for any of these.',
 cap_mg='Gulf-il ninnu Malayalam-ilekk thirichuvarnessukku vendhi niravadhi sarkara scheme-kal undu. Norka-ku savntham niyamangal undu. PMEGP pradhanaayam puthiya unit-kk aanu. Ningalude business anujoyamaanonam enna ariyaam.')
