# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd170', 'investor_asked', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിച്ചു ഫോൾഡർ\nഇല്ലേ?', [('A', 'wide', 'ശ്യാമേ, ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിച്ചപ്പോൾ ലിങ്ക് കൊടുക്കാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ആര്യേ, എല്ലാ ഫയലുകളും ഒരൊറ്റ ഫോൾഡറിൽ വെച്ചാൽ മതിയോ?'), ('A', 'A', 'ഓരോ രേഖയും കൃത്യമായ ഫോൾഡറുകളിൽ മാറ്റണം.'), ('V', 'wide', 'വ്യക്തമായ ഘടന ഇല്ലാത്ത ഫയലുകൾ പണി തരും.')],
 'കൃത്യമായ ഫോൾഡർ\nഇൻവെസ്റ്ററെ ആകർഷിക്കും.', topics.CTAS['dr'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിക്കുമ്പോൾ എങ്ങനെ ഫോൾഡർ സജ്ജീകരിക്കണം എന്ന് നോക്കാം.',
 cap_en="Let's see how to set up folders when an investor asks for a data room.",
 cap_mg='Investor data room chodikkumbol engane folder sajjeekarikkanam ennu nokkaam.')

duo('drd171', 'messy_docs', 'A', 'library', 'ഡാറ്റ റൂമിലെ രേഖകളിൽ ഈ തെറ്റുകൾ\nഉണ്ടോ?', [('A', 'wide', 'അനൂപേ, ക്യാപ് ടേബിളും ഷെയർ രേഖകളും തമ്മിൽ പൊരുത്തമില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് പരിശോധനയിൽ വലിയ പ്രശ്നമാകും.'), ('A', 'A', 'രണ്ട് രേഖകളിലെയും കണക്കുകൾ ഒരേപോലെ വരണം.'), ('V', 'wide', 'ചെറിയ അശ്രദ്ധ വലിയ റെഡ് ഫ്ലാഗ് ഉണ്ടാക്കും.')],
 'രേഖകൾ തമ്മിൽ\nപൊരുത്തം വേണം.', topics.CTAS['dr'][0], theme='new',
 cap_ml='ഡാറ്റ റൂമിലെ രേഖകളിൽ ഉണ്ടാകുന്ന പൊരുത്തക്കേടുകൾ എങ്ങനെ ഒഴിവാക്കാം എന്ന് നോക്കാം.',
 cap_en="Let's see how to avoid inconsistencies in data room documents.",
 cap_mg='Data roomile rekhakalil undaakunna poruthakkedukal engane ozhivaakaam ennu nokkaam.')

duo('drt175', 'unregistered_dr', 'A', 'classroom', '3 കാര്യം: ഡാറ്റ റൂം സുരക്ഷിതമായി\nസൂക്ഷിക്കാൻ', [('A', 'wide', 'ആദർശേ, ഡാറ്റ റൂം ലിങ്ക് ആർക്കൊക്കെ നൽകാം എന്ന് നിശ്ചയിക്കണം.'), ('V', 'V', 'നിമ്മീ, രേഖകൾ ഡൗൺലോഡ് ചെയ്യാൻ കഴിയാത്ത രീതിയിൽ ലോക്ക് ചെയ്യുക.'), ('A', 'A', 'രഹസ്യസ്വഭാവമുള്ള രേഖകൾക്ക് പ്രത്യേക അനുമതി നൽകുക.'), ('V', 'wide', 'സുരക്ഷ ഉറപ്പാക്കാൻ ഈ കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.')],
 'സുരക്ഷിതമായി\nഡാറ്റ റൂം പങ്കിടുക.', topics.CTAS['dr'][0], theme='tip',
 cap_ml='ഡാറ്റ റൂം സുരക്ഷിതമായി സൂക്ഷിക്കാനും പങ്കിടാനും അറിഞ്ഞിരിക്കേണ്ട 3 കാര്യങ്ങൾ.',
 cap_en='3 things to know to keep your data room secure and share it safely.',
 cap_mg='Data room surakshithamaayi sookshikkaanum pankidaanum arinjirikkenda 3 kaaryangal.')
