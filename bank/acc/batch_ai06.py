# acc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('acd038', 'new_company_acc', 'A', 'office', "പുതിയ നിയമം. 2026 മുതൽ\n'ടാക്സ് ഇയർ' ആണ് വിളി", [('A', 'wide', 'രാഹുലേ, 2026 ഏപ്രിൽ ഒന്ന് മുതൽ പുതിയ ഇൻകം ടാക്സ് നിയമം പ്രാബല്യത്തിൽ.'), ('V', 'V', 'നേഹ, അപ്പോൾ പഴയ സെക്ഷൻ നമ്പറുകൾ ഇനി വർക്ക് ചെയ്യും?'), ('A', 'A', "അല്ല, ഇനി 'ടാക്സ് ഇയർ' എന്നാണ് പറയുക. പുതിയ സെക്ഷൻ നമ്പറുകളാണ് ഉപയോഗിക്കേണ്ടത്."), ('V', 'wide', 'പഴയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ മാറ്റിവെക്കൂ.')],
 'നിയമം മാറുമ്പോൾ\nഅറിവ് പുതുക്കണം', topics.CTAS['acc'][1], theme='new',
 cap_ml="2026 ഏപ്രിൽ ഒന്ന് മുതൽ 1961-ലെ ഇൻകം ടാക്സ് നിയമം പകരം പുതിയ 2025 നിയമം പ്രാബല്യത്തിൽ വരുന്നു. ഇനി 'ടാക്സ് ഇയർ' എന്നാണ് പറയുകയും പുതിയ സെക്ഷൻ നമ്പറുകൾ ഉപയോഗിക്കുകയും ചെയ്യും. പഴയ മാർഗ്ഗനിർദ്ദേശങ്ങളോട് വെച്ചുനിൽക്കരുത്.",
 cap_en="From April 1, 2026, the new Income-tax Act, 2025 replaces the 1961 Act. The term 'Tax Year' will be used, and new section numbers will apply. Do not rely on old guidelines.",
 cap_mg="2026 April 1 nuthil 1961 le income tax niyamam pakaram puthiya 2025 niyamam prabalyathil varum. Ini 'Tax Year' ennanon parayookum puthiya section numbers upayogikkumookum. Pazhaya margagnirdeshangalod vazhunilkkaruthu.")

duo('acd039', 'notice_holder', 'B', 'hospital', '2023ലെ റിട്ടേൺ പൂർത്തിയാക്കി\nപോർട്ടൽ മറഞ്ഞു', [('A', 'wide', 'ജോസഫേ, 2023ലെ ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യാൻ പോയപ്പോൾ പോർട്ടൽ മറഞ്ഞു.'), ('V', 'V', 'ലക്ഷ്മീ, എന്തുകൊണ്ട്? ഞാൻ ഇപ്പോൾ ഫയൽ ചെയ്യാമല്ലോ?'), ('A', 'A', '2025 ജൂലൈ മുതൽ, ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞ് 3 വർഷം കാണുമ്പോൾ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'wide', 'മുൻകരുതൽ എടുക്കൂ. വൈകേണ്ട.')],
 '3 വർഷം കഴിഞ്ഞാൽ\nവഴി അടയ്ക്കും', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി റിട്ടേൺ ഡ്യൂ ഡേറ്റിൽ നിന്ന് 3 വർഷം കഴിഞ്ഞാൽ, 2025 ജൂലൈ മുതൽ പോർട്ടൽ റിട്ടേൺ ഫയലിംഗ് ബ്ലോക്ക് ചെയ്യും. പഴയ റിട്ടേണുകൾ മാറ്റി എഴുതാൻ വൈകാൻ കഴിയില്ല. സമയത്ത് ഫയൽ ചെയ്യാനുള്ള മുൻകരുതൽ എടുക്കുക.',
 cap_en='The GST portal will block return filing 3 years after the due date, starting from July 2025. You cannot file or amend old returns after this period. Take preventive measures to file on time.',
 cap_mg='GST return due date ninnu 3 varsham kazhinnaal, 2025 July nuthil portal return filing block cheyyum. Pazhaya returns makka eruthaana vaikaam kazhiyill. Samayath file cheyyaana enna mugkaraan edukkoo.')

duo('acd040', 'small_trader_acc', 'B', 'classroom', 'GSTR-1 ലെ സെയിൽസ്\n3B-യിൽ ലോക്ക് ആയി', [('A', 'wide', 'ആദർശേ, GSTR-1-ൽ സെയിൽസ് എൻട്രി തെറ്റായി. 3B ഫയൽ ചെയ്യാൻ പോയപ്പോൾ ലോക്ക്.'), ('V', 'V', 'നിമ്മീ, 3B-യിൽ നേരിട്ട് മാറ്റി എഴുതാം എന്ന് വിചാരണം.'), ('A', 'A', 'അല്ല, GSTR-1-ൽ നിന്ന് 3B-യിലേക്ക് ലോക്ക് ചെയ്യുന്നു. GSTR-1A വഴി മാറ്റണം.'), ('V', 'wide', '1A വിട്ടുപോകരുത്.')],
 'GSTR-1A\nമാർഗ്ഗമാണ്', topics.CTAS['acc'][1], theme='new',
 cap_ml='2025 ജൂലൈ മുതൽ GSTR-1-ലേക്ക് സെയിൽസ് ഡേറ്റ GSTR-3B-യിൽ ലോക്ക് ചെയ്യുന്നു. 3B-യിൽ നേരിട്ട് മാറ്റാൻ പറ്റില്ല. GSTR-1A ഫോം വഴി മാറ്റി എഴുതണം.',
 cap_en='From July 2025, sales data from GSTR-1 is locked in GSTR-3B. You cannot edit it directly in 3B. You must amend it via GSTR-1A.',
 cap_mg='2025 July nuthil GSTR-1 le sales data GSTR-3B lo lock cheyyunnu. 3B lo nerdik makka pattill. GSTR-1A form vazhi makka eruthanam.')

duo('act041', 'nil_filer', 'A', 'gym', '3 കാര്യം: GST റിട്ടേൺ\nസമയത്ത് ഫയൽ ചെയ്യാൻ', [('A', 'wide', 'ജസ്റ്റിനേ, 3 കാര്യം: GST റിട്ടേൺ സമയത്ത് ഫയൽ ചെയ്യാൻ.'), ('V', 'V', 'റിയാ, ഒന്ന് പറയൂ? ഞാൻ ഗുട്ട ആണ്.'), ('A', 'A', 'ഒന്ന്, നിൽ മാസങ്ങളിലും ഫയൽ ചെയ്യൂ. രണ്ട്, GSTR-1 ശരിയാക്കി 3B ഫയൽ ചെയ്യൂ. മൂന്ന്, 3 വർഷം കഴിക്കരുത്.'), ('V', 'wide', 'ചെക്ക് ലിസ്റ്റ് സേവ് ചെയ്യൂ.')],
 'സംപ്രദായം\nലാഭം കൊഴിക്കും', topics.CTAS['acc'][1], theme='tip',
 cap_ml='GST റിട്ടേൺ സമയത്ത് ഫയൽ ചെയ്യാൻ 3 കാര്യം: 1. നിൽ മാസങ്ങളിലും ഫയൽ ചെയ്യണം. 2. GSTR-1 ശരിയാക്കി 3B ഫയൽ ചെയ്യണം. 3. 3 വർഷം കഴിക്കരുത്. ഇത് ലിസ്റ്റ് സേവ് ചെയ്യൂ.',
 cap_en='3 things to file GST returns on time: 1. File even in nil months. 2. Correct GSTR-1 before filing 3B. 3. Do not let 3 years pass. Save this list.',
 cap_mg='GST return samayath file cheyyaana 3 kaaryam: 1. Nil maasangilum file cheyyanam. 2. GSTR-1 shariyakki 3B file cheyyanam. 3. 3 varsham kazhikaruthu. Itho list save cheyyoo.')
