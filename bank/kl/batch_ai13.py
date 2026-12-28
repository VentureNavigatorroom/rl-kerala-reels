# kl: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lcd069', 'no_staff_shop', 'A', 'rooftop', 'ജീവനക്കാർ ഇല്ലെങ്കിലും ലൈസൻസ് വേണോ?', [('A', 'wide', 'ശ്യാമേ, കടയിൽ ആരും ജോലിക്ക് ഇല്ലെങ്കിലും പ്രശ്നമുണ്ട്.'), ('V', 'V', 'ആര്യേ, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('A', 'A', 'എല്ലാ കച്ചവട സ്ഥാപനങ്ങൾക്കും ഇത് ബാധകമാണ്.'), ('V', 'wide', 'തുടങ്ങി അറുപത് ദിവസത്തിനകം ചെയ്യണം.')],
 'നിയമങ്ങൾ അറിയുക\nസുരക്ഷിതമായി മുന്നോട്ട്', topics.CTAS['kl'][0], theme='crm',
 cap_ml='കടയിൽ ജീവനക്കാർ ഇല്ലെങ്കിലും ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷൻ എടുക്കണം. എല്ലാ വാണിജ്യ സ്ഥാപനങ്ങൾക്കും ഇത് ബാധകമാണ്.',
 cap_en='Even with zero staff, Shops Act registration is mandatory for all commercial establishments.',
 cap_mg='kadayi jeevanakkarkal illengilum shops act registration edukkanam. ella vanijya stapanangalkkum ithu badhakamanu.')

toon('lcx18', 'town_business', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സൽമ'}, 'ഏത് ലോക്കൽ ബോഡിയിൽ\nലൈസൻസ് എടുക്കണം?', [('A', 'അപ്പൂപ്പേ, ഞാൻ താമസിക്കുന്നത് പഞ്ചായത്തിലാണ്, കട ഉള്ളത് മുനിസിപ്പാലിറ്റിയിലാണ്.'), ('B', 'ബിനുവേ, നിങ്ങൾ താമസിക്കുന്ന സ്ഥലത്തല്ല, കട സ്ഥിതി ചെയ്യുന്ന സ്ഥലത്തെ ലൈസൻസ് ആണ് എടുക്കേണ്ടത്.'), ('A', 'അപ്പോൾ ആ പഞ്ചായത്തിന്റെ ലൈസൻസ് മതിയോ?'), ('B', 'പോരാ, കട എവിടെയാണോ ആ ലോക്കൽ ബോഡിയുടെ അനുമതിയാണ് വേണ്ടത്.')],
 {'title': 'ലോക്കൽ ബോഡി', 'rows': [('താമസസ്ഥലം', 'പഞ്ചായത്ത്'), ('കട സ്ഥിതി ചെയ്യുന്നത്', 'മുനിസിപ്പാലിറ്റി'), ('ആവശ്യം', 'കടയുടെ സ്ഥലം')], 'total': ('ശരിയായ', 'ലൈസൻസ്')},
 ['കട സ്ഥിതി ചെയ്യുന്ന സ്ഥലത്തെ ലൈസൻസ് എടുക്കുക', 'താമസസ്ഥലം അല്ല പരിഗണിക്കുന്നത്'],
 'ശരിയായ സ്ഥലത്തുനിന്ന് അനുമതി\nവാങ്ങുക, നിയമങ്ങൾ കൃത്യമായി\nപാലിക്കുക.', topics.CTAS['kl'][1], mentor='B', series='ബിനുവിന്റെ പുതിയ കട', ep=18, next='അടുത്ത എപ്പിസോഡിൽ പുതിയ വിശേഷങ്ങളുമായി!', scene='shop', theme='faq',
 cap_ml='ബിനുവിന്റെ പുതിയ കട, എപ്പിസോഡ് 18: കട എവിടെയാണോ ആ ലോക്കൽ ബോഡിയുടെ ലൈസൻസ് ആണ് എടുക്കേണ്ടത്, താമസസ്ഥലമനല്ല. KSMART എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Binu's new shop, episode 18: The license must be from where the shop is located, not where you live. Comment KSMART.",
 cap_mg='Binuvinte puthiya kada, episode 18: Kada ulla sthalathu ninnu license edukkuka. KSMART enn comment cheyyu.')

desk('lck001', 'town_business', 'A', 'ലൈസൻസ് എടുക്കാൻ ആദ്യം എന്ത് ചെയ്യണം?', [('W', 'wide', 'ലൈസൻസ് എടുക്കാൻ ആദ്യം എന്ത് ചെയ്യണം? ഞാൻ പേടിച്ച് വീട് പൂട്ടി പോകേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നിമ്മി ചെയ്തതുപോലെ നീ തന്നെ ചെയ്യണം.'), ('W', 'close', 'ഏത് ലൈസൻസ് ആണ് ആദ്യം എടുക്കേണ്ടത് എന്ന് അറിയാമോ?'), ('K', 'panel:docs', 'അവൾ ആദ്യം കട നിൽക്കുന്ന പഞ്ചായത്ത് അല്ലെങ്കിൽ മുനിസിപ്പാലിറ്റി ലൈസൻസ് എടുത്തു.'), ('K', 'panel:phone', 'ടൗൺ ഏരിയ ആണെങ്കിൽ കെസ്മാർട്ട് പോർട്ടൽ വഴിയാണ് ഇത് ചെയ്തത്.'), ('W', 'think:search', 'ഈ ലൈസൻസ് മാത്രം മതിയാകുമോ എന്റെ പുതിയ ബിസിനസിന്?'), ('K', 'panel:notice', 'ഇല്ല, ഷോപ്സ് ആക്ട് രജിസ്ട്രേഷന് ഈ ലൈസൻസിന്റെ കോപ്പി നിർബന്ധമായും വെക്കണം.'), ('K', 'panel:tick', 'ജിഎസ്ടി വന്നാലും ഈ ലൈസൻസുകൾ മാറ്റിസ്ഥാപിക്കാൻ കഴിയില്ല.'), ('W', 'gag:shake', 'ഈ കാര്യങ്ങളെല്ലാം ഞാൻ ഒന്നിച്ച് നോക്കേണ്ടി വരുമല്ലോ!'), ('K', 'react:laugh', 'ക്രമപ്രകാരം ഓരോന്നായി ചെയ്യൂ, എല്ലാം ശരിയാകും.')],
 'ലോക്കൽ ബോഡി ലൈസൻസ്\nആദ്യം എടുക്കുക', topics.CTAS['kl'][1], example='നിമ്മി', theme='faq', opener='office',
 cap_ml='ലോക്കൽ ബോഡി ലൈസൻസ് എടുത്ത ശേഷമേ ഷോപ്സ് ആക്ട് ചെയ്യാനാകൂ. കെസ്മാർട്ട് വഴിയും ഇത് ചെയ്യാം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Get the local body licence first before applying for other registrations.',
 cap_mg='Local body licence Kerala')

