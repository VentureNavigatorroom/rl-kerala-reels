# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd155', 'esop_employee', 'B', 'library', '1 വർഷം കാത്തിരിക്കണം\nഎന്ന് മാനേജർ\nപറഞ്ഞത് സത്യമോ?', [('A', 'wide', 'അനൂപേ, ഗ്രാന്റും വെസ്റ്റിംഗും തമ്മിൽ വലിയ വ്യത്യാസമുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, എങ്ങനെയാണ് ഇത് കണക്കാക്കുന്നത്?'), ('A', 'A', 'ഗ്രാന്റ് ചെയ്ത തീയതി മുതൽ കുറഞ്ഞത് ഒരു വർഷം വേണം.'), ('V', 'wide', 'പിന്നീട് ഷെയറുകൾ ഓരോന്നായി വെസ്റ്റ് ആകും.')],
 'ഒരു വർഷം കാത്തിരിപ്പ്\nനിയമപരമാണ്.', topics.CTAS['esop'][1], theme='crm',
 cap_ml='ഗ്രാന്റും വെസ്റ്റിംഗും തമ്മിലുള്ള വ്യത്യാസം എന്താണ്? കൃത്യമായി മനസ്സിലാക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What is the difference between grant and vesting? Understand the rules. Comment your thoughts below.',
 cap_mg='Grantum vestingum തമ്മിൽ entha vyathyasam? Rules manassilakkू. Comments cheyyu.')

duo('esd156', 'investor_pool', 'A', 'rooftop', '15 ശതമാനം പൂൾ\nനിക്ഷേപകർ\nകണ്ടെത്തി.', [('A', 'wide', 'ശ്യാമേ, പുതിയതായി ഓപ്ഷൻ പൂൾ ഉണ്ടാക്കിയപ്പോൾ ഫൗണ്ടറുടെ ഷെയർ കുറഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഇത് കാപ്പ് ടേബിളിൽ എങ്ങനെ ബാധിക്കും?'), ('A', 'A', 'ഇൻവെസ്റ്റർമാർ പരിശോധിക്കുന്ന പ്രധാന രേഖയാണിത്.'), ('V', 'wide', 'ശതമാനക്കണക്ക് കൃത്യമായിരിക്കണം.')],
 'കാപ്പ് ടേബിൾ\nശ്രദ്ധയോടെ കൈകാര്യം ചെയ്യുക.', topics.CTAS['esop'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റർമാർ പരിശോധിക്കുന്ന കാപ്പ് ടേബിളിൽ പൂൾ എങ്ങനെ ബാധിക്കുന്നു? കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='How does an option pool affect the cap table investors check? Comment to know more.',
 cap_mg='Cap table investors engane check cheyyunnu? Pool yenthu cheyyണം? Comment cheyyu.')

duo('esd157', 'founder_esop', 'A', 'home', 'പ്രൊമോട്ടർക്ക് കമ്പനിയിൽ\nഓപ്ഷൻ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള ഡയറക്ടർക്ക് കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, സാധാരണ ചട്ടപ്രകാരം ഇത് തടസ്സമാണ്.'), ('A', 'A', 'ഡി.പി.ഐ.ഐ.ടി അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പിന് ഇളവുണ്ട്.'), ('V', 'wide', 'പത്ത് വർഷം വരെ ഈ ഇളവ് ലഭിക്കും.')],
 'ഡി.പി.ഐ.ഐ.ടി അംഗീകാരം\nഇവിടെ നിർണ്ണായകമാണ്.', topics.CTAS['esop'][1], theme='faq',
 cap_ml='പ്രൊമോട്ടർമാർക്ക് ഓപ്ഷൻ ലഭിക്കാൻ എന്ത് ചെയ്യണം? DPIIT അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പുകളുടെ നിയമങ്ങൾ അറിയുക.',
 cap_en='Can promoters get options? Know the rules for DPIIT-recognised startups. Comment below.',
 cap_mg='Promoter-ku option kittumo? DPIIT rules ariyuka. Comment cheyyu.')

duo('esd158', 'key_hire', 'A', 'metro', 'എക്സർസൈസ് ചെയ്ത ഉടൻ\nനികുതി വന്നു.', [('A', 'wide', 'കിരണേ, ഓപ്ഷൻ വാങ്ങി ഷെയർ ആക്കിയ ഉടനെ നികുതി അടക്കേണ്ടി വന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇത് ശമ്പളമായി കണക്കാക്കുമോ?'), ('A', 'A', 'ഫെയർ വാല്യൂവും വിലയും തമ്മിലുള്ള വ്യത്യാസം പെർക്വിസിറ്റാണ്.'), ('V', 'wide', 'വിൽക്കുമ്പോൾ വീണ്ടും കാപിറ്റൽ ഗെയിൻസ് വരും.')],
 'നികുതി ഘട്ടങ്ങൾ\nമനസ്സിലാക്കുക.', topics.CTAS['esop'][0], theme='crm',
 cap_ml='ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ നികുതി എങ്ങനെ വരുന്നു? പെർക്വിസിറ്റ് എന്നാൽ എന്ത്? കമന്റ് ചെയ്യൂ.',
 cap_en='How does tax apply when exercising options? What is a perquisite? Comment below.',
 cap_mg='Tax engane varunnu exercise cheyyumbol? Perquisite enthanu? Comment cheyyu.')

duo('esd160', 'investor_pool', 'A', 'classroom', 'ഐ.എം.ബി സർട്ടിഫിക്കറ്റ്\nഇല്ലാതെ നികുതി നീട്ടാൻ പറ്റുമോ?', [('A', 'wide', 'ആദർശേ, ഡി.പി.ഐ.ഐ.ടി മാത്രം പോരെ എന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'നിമ്മീ, ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡ് സർട്ടിഫിക്കറ്റ് വേണം.'), ('A', 'A', 'അത് ഉണ്ടെങ്കിൽ മാത്രമേ നികുതി അടക്കുന്നത് നീട്ടി വെക്കാൻകൂട്ടുപറ്റൂ.'), ('V', 'wide', 'നിയമപരമായ വ്യവസ്ഥകൾ പാലിക്കണം.')],
 'ഐ.എം.ബി സർട്ടിഫിക്കറ്റ്\nഇവിടെ ആവശ്യമാണ്.', topics.CTAS['esop'][0], theme='faq',
 cap_ml='IMB സർട്ടിഫിക്കറ്റ് എന്തിനാണ് ആവശ്യമായി വരുന്നത്? നികുതി ഇളവുകളെക്കുറിച്ച് അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Why is the IMB certificate needed for tax deferral? Comment to know more.',
 cap_mg='IMB certificate enthinanu thevyaam? Tax rules ariyuka. Comment cheyyu.')
