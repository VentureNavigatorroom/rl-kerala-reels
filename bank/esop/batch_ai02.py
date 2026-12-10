# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd113', 'esop_employee', 'B', 'library', 'ഒരു വർഷം കാത്തിരിക്കണം എന്ന് കേട്ടോ?', [('A', 'wide', 'അനൂപേ, ഓപ്ഷൻ കിട്ടിയ ഉടൻ എടുക്കാമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇല്ല, ഗ്രാന്റ് മുതൽ വെസ്റ്റിംഗിന് കുറഞ്ഞത് ഒരു വർഷം വേണം.'), ('A', 'A', 'അതായത് ഒരു വർഷം പൂർത്തിയായാൽ മാത്രമേ അത് വളരുകയുള്ളൂ.'), ('V', 'wide', 'നിയമപരമായ ഈ സമയം നിർബന്ധമാണ്.')],
 'ഒരു വർഷം\nകാത്തിരിക്കണം.', topics.CTAS['esop'][1], theme='faq',
 cap_ml='ഗ്രാന്റും വെസ്റ്റിംഗും തമ്മിൽ കുറഞ്ഞത് ഒരു വർഷത്തെ വ്യത്യാസം വേണം. നിയമങ്ങൾ അറിയുക. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='There must be at least one year between grant and vesting. Know the rules well.',
 cap_mg='Grantum vestingum thammil kuranjathu oru varshathe vyathyasam venam. Niyamangal ariyuka. Kooduthal ariyan comment cheyyoo.')

duo('esd114', 'founder_esop', 'A', 'home', 'പ്രൊമോട്ടർമാർക്ക് ഓപ്ഷൻ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ള ഡയറക്ടറാണ്.'), ('V', 'V', 'സ്നേഹേ, സാധാരണ ഇവർക്ക് ഇത് ലഭിക്കാറില്ല.'), ('A', 'A', 'എന്നാൽ ഡിപിഐഐടി അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് ഇളവുണ്ട്.'), ('V', 'wide', 'പത്ത് വർഷം വരെ ഇവർക്കും നൽകാം.')],
 'ഡിപിഐഐടി അംഗീകാരം\nവളരെ പ്രധാനം.', topics.CTAS['esop'][1], theme='crm',
 cap_ml='പത്ത് ശതമാനത്തിൽ കൂടുതൽ ഓഹരിയുള്ളവർക്ക് സാധാരണ നിയമങ്ങൾ ബാധകമല്ല. ഡിപിഐഐടി അംഗീകാരമുള്ള സ്റ്റാർട്ടപ്പുകൾക്ക് ഇതിൽ ഇളവുണ്ട്.',
 cap_en='Promoters holding over ten percent usually cannot get options, with exceptions for DPIIT recognized startups.',
 cap_mg='Pathu shathamnathil kooduthal ohariyullavarkku sadharana niyamangal badhakamalla. DPIIT angikaramaulla startupukalkku ithil ilavundu.')

duo('esd115', 'esop_employee', 'A', 'metro', 'നികുതി അടക്കേണ്ടി വരുമോ?', [('A', 'wide', 'കിരണേ, ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ പണം നൽകണം.'), ('V', 'V', 'അഞ്ജലീ, അതിന് പിന്നാലെ നികുതിയും വരുമോ?'), ('A', 'A', 'ഫെയർ വിലയും നൽകിയ വിലയും തമ്മിലുള്ള വ്യത്യാസം ശമ്പളമായി കണക്കാക്കും.'), ('V', 'wide', 'അതിന്മേൽ പെർക്വിസിറ്റ് നികുതി ബാധകമാകും.')],
 'എക്സർസൈസ് ചെയ്യുമ്പോൾ\nനികുതി വരാം.', topics.CTAS['esop'][0], theme='faq',
 cap_ml='ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ വരുന്ന വ്യത്യാസം ശമ്പളമായി കണക്കാക്കി നികുതി ഈടാക്കും. വിവരങ്ങൾ മനസ്സിലാക്കുക.',
 cap_en='Tax applies as perquisite when exercising the option based on fair value difference.',
 cap_mg='Option exercise cheyyumbol varunna vyathyasam sambalalay kanakakki nikuthi eedakkum. Vivarangal manasvilakkuka.')

duo('est116', 'investor_pool', 'B', 'classroom', '3 കാര്യം: പൂൾ ഉണ്ടാക്കുമ്പോൾ', [('A', 'wide', 'ആദർശേ, ഓപ്ഷൻ പൂൾ വേഗത്തിൽ തീരുമാനിച്ചു.'), ('V', 'V', 'നിമ്മീ, പക്ഷേ അതുകൊണ്ട് എന്ത് സംഭവിക്കും?'), ('A', 'A', 'ഫൗണ്ടർമാരുടെ ഓഹരി ശതമാനം കുറയാം.'), ('V', 'wide', 'നിക്ഷേപകർ കാപ് ടേബിളിൽ ഇത് പരിശോധിക്കും.')],
 'കാപ് ടേബിൾ\nശ്രദ്ധയോടെ കൈകാര്യം ചെയ്യുക.', topics.CTAS['esop'][1], theme='tip',
 cap_ml='ഓപ്ഷൻ പൂൾ ഉണ്ടാക്കുമ്പോൾ ഫൗണ്ടർമാരുടെ ശതമാനം കുറയാം. നിക്ഷേപകർ പരിശോധിക്കുന്ന കാപ് ടേബിൾ കൃത്യമായി സൂക്ഷിക്കുക.',
 cap_en='Creating an option pool reduces founder percentage and appears in the cap table checked by investors.',
 cap_mg='Option pool undakkumbol founderamarude shathamnam kurayam. Nikshepakar parisohikkunna cap table kruthyamayi sookshikkuka.')
