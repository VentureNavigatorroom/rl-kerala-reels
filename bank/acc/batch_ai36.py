# acc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd172', 'small_trader_acc', 'B', 'home', '22 സെപ്റ്റംബർ മുതൽ.\nGST നിരക്കുകൾ മാറി.\nനിങ്ങളുടെ ബിൽ ശരിയാണോ?', [('A', 'wide', 'അരുണേ, 22 സെപ്റ്റംബർ 2025 മുതൽ ജി.എസ്.ടി നിരക്കുകൾ മാറിയതായി ശ്രദ്ധിക്കുക.'), ('V', 'V', 'സ്നേഹേ, പഴയ ബില്ലുകൾ കൈയിലുണ്ട്. പുതിയ നിരക്കിൽ എങ്ങനെ ബിൽ കിട്ടും?'), ('A', 'A', 'പല സാധനങ്ങൾക്കും 5%, 18%, 40% എന്നിങ്ങനെ നിരക്ക് മാറിയതായുള്ള അറിയിപ്പ് ഉണ്ട്. ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിൽ അത് അപ്\u200cഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'പുതിയ നിരക്കുകൾ ശരിയാണോ എന്ന് എല്ലാ ബില്ലിലും ചെക്ക് ചെയ്യൂ.')],
 'നിരക്ക് മാറിയാൽ ബില്ലും മാറണം.\nസോഫ്റ്റ്\u200cവെയർ അപ്\u200cഡേറ്റ്\nചെയ്യൂ.', topics.CTAS['acc'][1], theme='faq',
 cap_ml='22 സെപ്റ്റംബർ 2025 മുതൽ ജി.എസ്.ടി നിരക്കുകളിൽ മാറ്റങ്ങൾ വന്നിട്ടുണ്ട്. പല സാധനങ്ങൾക്കും 5%, 18%, 40% എന്നിങ്ങനെ നിരക്ക് മാറിയതായുള്ള അറിയിപ്പ് ഉണ്ട്. നിങ്ങളുടെ ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയറിൽ ഇത് അപ്\u200cഡേറ്റ് ചെയ്തുവോ?',
 cap_en='GST rates have changed from 22 September 2025. Several items have new rates like 5%, 18%, and 40%. Have you updated your billing software accordingly?',
 cap_mg='22 September 2025 muthu GST nirakkukalil maattangal vannittundo. Pala saadhanaangalukku 5%, 18%, 40% enningane nirakku maaritheeyaalulla arichiappu undo. Ningalude billing softwareil ithu update cheythuvo?')

duo('acd174', 'notice_holder', 'B', 'hospital', 'എല്ലാ ബില്ലും അക്കൗണ്ടിൽ.\nഒരുപക്ഷേ നിങ്ങൾ ഓർത്തിട്ടില്ല.\nഅക്കൗണ്ട് നോട്ടീസ് ഒഴിവാക്കാൻ.', [('A', 'wide', 'ജോസഫേ, അക്കൗണ്ട് നോട്ടീസ് കിട്ടാൻ പ്രധാന കാരണം എല്ലാ ബില്ലും അക്കൗണ്ടിൽ എത്തിയില്ല എന്നതാണ്.'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാ ബില്ലും എങ്ങനെ അക്കൗണ്ടിൽ എത്തിക്കും?'), ('A', 'A', 'ഓരോ റിസീപ്റ്റും, ബില്ലും അക്കൗണ്ടിൽ രേഖപ്പെടുത്തണം. കറൻസി ട്രാക്കിംഗ് ശരിയായിരിക്കണം.'), ('V', 'wide', 'അക്കൗണ്ടിൽ എല്ലാ ബില്ലും ലഭിച്ചാൽ നോട്ടീസ് ഒഴിവാക്കാം.')],
 'അക്കൗണ്ടിൽ എല്ലാം\nലഭിക്കാൻ ശ്രദ്ധിക്കൂ.\nനോട്ടീസ് ഒഴിവാക്കാൻ.', topics.CTAS['acc'][1], theme='new',
 cap_ml='അക്കൗണ്ട് നോട്ടീസ് കിട്ടാൻ പ്രധാന കാരണം എല്ലാ ബില്ലും അക്കൗണ്ടിൽ എത്തിയില്ല എന്നതാണ്. ഓരോ റിസീപ്റ്റും, ബില്ലും അക്കൗണ്ടിൽ രേഖപ്പെടുത്തണം. നിങ്ങളുടെ ബില്ലുകൾ എല്ലാം അക്കൗണ്ടിൽ എത്തുന്നുണ്ടോ?',
 cap_en='The main reason for getting an account notice is that not all bills reach the books. Every receipt and bill should be recorded in the books. Are all your bills reaching the books?',
 cap_mg='Account notice kittan pradhana karanam ellaa billum accountil ethiyilla ennanthano. Oru receiptum, billum accountil rekhapepaduthanam. Ningalude billukal ellam accountil ethunundo?')

duo('acd175', 'freelancer_itr', 'A', 'beach', 'ബിസിനസ് ഇല്ലെങ്കിലും\nITR വേണോ?\nപ്രെസംപ്റ്റീവ് ടാക്സേഷൻ', [('A', 'wide', 'നിഖിലേ, ബിസിനസ് ഇല്ലെങ്കിലും ITR ഫയൽ ചെയ്യേണ്ടി വരുമോ എന്ന് തോന്നുന്നുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, പ്രെസംപ്റ്റീവ് ടാക്സേഷൻ ഉപയോഗിച്ചാൽ എങ്ങനെ ഫയൽ ചെയ്യാം?'), ('A', 'A', 'ചില നിർദ്ദിഷ്ട നിബന്ധനകളിൽ പ്രെസംപ്റ്റീവ് ടാക്സേഷൻ ഉപയോഗിച്ച് ITR ഫയൽ ചെയ്യാം. ഇത് ലളിതമാക്കും.'), ('V', 'wide', 'നിങ്ങളുടെ സാഹചരണം അനുസരിച്ച് പ്രെസംപ്റ്റീവ് ടാക്സേഷൻ ഉപയോഗിക്കാം.')],
 'പ്രെസംപ്റ്റീവ് ടാക്സേഷൻ\nITR ലളിതമാക്കും.\nനിങ്ങളുടെ സാഹചരണം പരിശോധിക്കൂ.', topics.CTAS['acc'][0], theme='crm',
 cap_ml='ബിസിനസ് ഇല്ലെങ്കിലും ITR ഫയൽ ചെയ്യേണ്ടി വരുമോ എന്ന് തോന്നുന്നുണ്ടോ? ചില നിർദ്ദിഷ്ട നിബന്ധനകളിൽ പ്രെസംപ്റ്റീവ് ടാക്സേഷൻ ഉപയോഗിച്ച് ITR ഫയൽ ചെയ്യാം. ഇത് ലളിതമാക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="Do you think you don't need to file ITR if you have no business? Under certain conditions, you can file ITR using presumptive taxation. It simplifies the process. What is your question about this? Comment below, and we will make a reel for good questions.",
 cap_mg='Business illenkilum ITR file cheyyendikarum ennanu thonnundo? Chila nirdhishtha nibandhanakil presumptive taxation upayogichu ITR file cheyyaam. Ith labithaakum. Ningalku ithil ennanthanu samsayam? Comment cheyyu, nalla chodyangalkku njanngal reel cheyyum.')

duo('act176', 'small_trader_acc', 'B', 'rooftop', '3 കാര്യം:\nGSTR-3B ഫയൽ ചെയ്യുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'ശ്യാമേ, GSTR-3B ഫയൽ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ആര്യേ, ഏതെല്ലാമാണ് ആ 3 കാര്യങ്ങൾ?'), ('A', 'A', '1. GSTR-1-ൽ ബില്ലുകൾ ശരിയാണോ. 2. GSTR-1A-ൽ തിരുത്തലുകൾ ചെയ്തുവോ. 3. 3B-ൽ ഡേറ്റ ശരിയാണോ.'), ('V', 'wide', 'ഇവ ശരിയാണെങ്കിൽ 3B സുരക്ഷിതം.')],
 'GSTR-1 ശരിയാണോ\nGSTR-1A ചെയ്തുവോ\n3B സുരക്ഷിതം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='GSTR-3B ഫയൽ ചെയ്യുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണം. GSTR-1-ൽ ബില്ലുകൾ ശരിയാണോ, GSTR-1A-ൽ തിരുത്തലുകൾ ചെയ്തുവോ, 3B-ൽ ഡേറ്റ ശരിയാണോ. നിങ്ങളുടെ GSTR-3B സുരക്ഷിതമാണോ?',
 cap_en='When filing GSTR-3B, pay attention to 3 things. Are the bills in GSTR-1 correct, have you made corrections in GSTR-1A, and is the data in 3B correct? Is your GSTR-3B safe?',
 cap_mg='GSTR-3B file cheyyumbol 3 karyam shradhikkunam. GSTR-1-il billukal shariyaano, GSTR-1A-il thiruthalukal cheythuvo, 3B-il data shariyaano. Ningalude GSTR-3B surakshithamaano?')

