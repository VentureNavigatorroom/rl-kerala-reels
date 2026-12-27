# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd170', 'agency_client', 'B', 'office', 'സ്വതന്ത്രമായി കണ്ടെത്തിയ വിവരങ്ങൾ\nNDA-യിൽ പെപെടുമോ?', [('A', 'wide', 'രാഹുലേ, ഞങ്ങൾ സ്വന്തമായി വികസിപ്പിച്ചെടുത്ത വിവരങ്ങൾ ക്ലയന്റ് തടയാൻ നോക്കുന്നു.'), ('V', 'V', 'നേഹ, അത് നിയമപരമാണോ?'), ('A', 'A', 'ഇല്ല, ഇൻഡിപെൻഡന്റായി ഡെവലപ്പ് ചെയ്ത വിവരങ്ങൾ എൻഡിഎ ഒഴിവാക്കലുകളിൽ പെടും.'), ('V', 'wide', 'സ്വന്തം അധ്വാനം സംരക്ഷിക്കപ്പെടും.')],
 'സ്വന്തം കണ്ടുപിടുത്തങ്ങൾ\nഎൻഡിഎയിൽ ഒഴിവാക്കപ്പെടും', topics.CTAS['nda'][1], theme='faq',
 cap_ml='സ്വതന്ത്രമായി കണ്ടെത്തിയ വിവരങ്ങൾ എൻഡിഎയിൽ എങ്ങനെ ബാധകമാകുന്നു?',
 cap_en='How do independently developed findings apply to an NDA?',
 cap_mg='Swathanthramayi kandethiya vivarangal NDA-yil engane badhakamakunnu?')

desk('ndk009', 'freelancer_nda', 'A', 'NDA ഒപ്പിട്ടാൽ\nകോടതിയിൽ നിൽക്കുമോ?', [('W', 'wide', 'സത്യം പറ, NDA സാധാരണ പേപ്പറിൽ ഒപ്പിട്ടാൽ കോടതിയിൽ നിൽക്കുമോ?'), ('K', 'react:shock', 'നിൽക്കും. പക്ഷേ സ്റ്റാമ്പ് നിയമം കൂടി പാലിക്കണം.'), ('W', 'close', 'അതായത് സ്റ്റാമ്പ് ഒട്ടിക്കണം എന്നാണോ?'), ('K', 'panel:docs', 'ഷാഹിന ചെയ്ത പോലെ സംസ്ഥാന സ്റ്റാമ്പ് നിയമപ്രകാരം സ്റ്റാമ്പ് ചെയ്യണം.'), ('K', 'panel:shield', 'എങ്കിൽ മാത്രമേ ഇത് നിയമപരമായി സാധുവാകൂ.'), ('W', 'think:laptop', 'ഞാൻ ഓൺലൈനിൽ നിന്ന് കോപ്പി ചെയ്തതാണല്ലോ.'), ('K', 'panel:tick', 'രഹസ്യ വിവരങ്ങൾ കൃത്യമായി നിർവചിച്ചിട്ടുണ്ടെന്ന് നോക്കണം.'), ('K', 'panel:scale', 'ഒപ്പം ലംഘനമുണ്ടായാൽ ഇൻജങ്ഷൻ പരിഹാരവും വേണം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കണമായിരുന്നോ!'), ('K', 'react:laugh', 'അതെ, ഇല്ലെങ്കിൽ കോടതിയിൽ ചോദ്യം ചെയ്യപ്പെടും.'), ('W', 'close', 'ശരി, ഇനിമുതൽ ശ്രദ്ധിക്കാം.')],
 'NDA ഒപ്പിടുമ്പോൾ\nസ്റ്റാമ്പ് പ്രധാനം.', topics.CTAS['nda'][0], example='ഷാഹിന', theme='faq', opener='notice',
 cap_ml='സാധാരണ പേപ്പറിൽ ഒപ്പിട്ട NDA കോടതിയിൽ നിൽക്കുമോ? സ്റ്റാമ്പ് നിയമപ്രകാരം എങ്ങനെ തയ്യാറാക്കണം എന്ന് അറിയൂ.',
 cap_en='Does an NDA on plain paper hold up in court? Learn how stamp duty rules affect your contract.',
 cap_mg='ഇതിൽ നിങ്ങൾക്ക് എന്താണ് സംശയം? താഴെ കമന്റ് ചെയ്യൂ.')

desk('ndk010', 'founder_pitching', 'A', 'ഇൻവെസ്റ്റർ NDA ഒപ്പിടില്ല.\nജിതിൻ എന്ത് ചെയ്യും?', [('W', 'wide', 'NDA ഒപ്പിടാത്ത ഇൻവെസ്റ്റർക്ക് മുൻപിൽ എൻ്റെ ഐഡിയ സേഫ് ആണോ?'), ('K', 'react:shock', 'പല ഇൻവെസ്റ്റർമാരും പിച്ച് സ്റ്റേജിൽ NDA ഒപ്പിടാറില്ല.'), ('W', 'close', 'അപ്പോൾ എൻ്റെ ആശയങ്ങൾ ആരും കൊണ്ടുപോകില്ലേ?'), ('K', 'panel:docs', 'ജിതിൻ ആദ്യം ചെയ്തതുപോലെ കോൺഫിഡൻഷ്യൽ ആയ വിവരങ്ങൾ കൃത്യമായി ഡിഫൈൻ ചെയ്യുക.'), ('K', 'panel:shield', 'പബ്ലിക്കായ കാര്യങ്ങൾക്കോ സ്വന്തമായി ഡെവലപ്പ് ചെയ്തവയ്ക്കോ NDA ബാധകമല്ല.'), ('W', 'think:idea', 'എങ്കിൽ പിന്നെ ഞാൻ ലീഗൽ റെമഡിയായി എന്താണ് ചെയ്യേണ്ടത്?'), ('K', 'panel:scale', 'ഇഞ്ചങ്ഷൻ പോലുള്ള നിയമപരമായ പരിഹാരങ്ങൾ കരാറിൽ ഉൾപ്പെടുത്താം.'), ('K', 'panel:tick', 'മ്യൂച്വൽ അല്ലെങ്കിൽ വൺ വേ കോൺട്രാക്ട് സ്റ്റേറ്റ് സ്റ്റാമ്പ് നിയമപ്രകാരം ഡ്രാഫ്റ്റ് ചെയ്യുക.'), ('W', 'gag:shake', 'ഇതൊരു പുതിയ അറിവാണല്ലോ.'), ('K', 'wide', 'ആശയത്തിന്റെ തത്വം മാത്രം ആദ്യം അവതരിപ്പിക്കൂ.'), ('W', 'close', 'തീർച്ചയായും, ശ്രദ്ധിക്കാം.')],
 'ഇൻവെസ്റ്റർ പിച്ച്\nശ്രദ്ധയോടെ ചെയ്യുക.', topics.CTAS['nda'][1], example='ജിതിൻ', theme='faq', opener='idea',
 cap_ml='ഇൻവെസ്റ്റർ NDA ഒപ്പിടാൻ തയ്യാറല്ലെങ്കിൽ സ്റ്റാർട്ടപ്പ് സ്ഥാപകർ എന്താണ് ചെയ്യേണ്ടത്? അറിയാൻ വായിക്കൂ.',
 cap_en='What should founders do when investors refuse to sign an NDA? Read to find out.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.')

