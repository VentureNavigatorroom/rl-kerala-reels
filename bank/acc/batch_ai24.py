# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd115', 'notice_holder', 'A', 'rooftop', 'ജി.എസ്.ടി റിട്ടേൺ വൈകിയാൽ എന്ത്\nസംഭവിക്കും?', [('A', 'wide', 'ശ്യാമേ, റിട്ടേൺ വൈകിയാൽ നോട്ടീസ് വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'ആര്യേ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യാം.'), ('A', 'A', 'സമയബന്ധിതമായി ഫയൽ ചെയ്യുകയാണ് വഴി.'), ('V', 'wide', 'നഷ്ടങ്ങൾ ഒഴിവാക്കാൻ കൃത്യത പാലിക്കുക.')],
 'വൈകാതെ ഫയൽ ചെയ്യുക\nപിഴ ഒഴിവാക്കാം', topics.CTAS['acc'][1], theme='new',
 cap_ml='വൈകി ഫയൽ ചെയ്യുന്നത് വഴി പോർട്ടൽ ബ്ലോക്ക് ആകാൻ സാധ്യതയുണ്ട്. സമയത്തിന് റിട്ടേൺ നൽകാൻ ശ്രദ്ധിക്കുക. ഇതിനെക്കുറിച്ച് എന്താണ് അഭിപ്രായം?',
 cap_en='Delaying returns can lead to portal blocking after a period. Always file on time to avoid issues.',
 cap_mg='Returns vaykiyal portal block aakan sadhyathayundu. Samayathu file cheyyuka.')

toon('acx20', 'notice_holder', 'B', {'A': 'സനൽ', 'B': 'അമ്മൂമ്മ', 'C': 'മീര'}, 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ\nGST പോർട്ടൽ\nഎന്ത് ചെയ്യും?', [('A', 'അമ്മൂമ്മേ, പഴയൊരു ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യാൻ നോക്കി. പോർട്ടൽ എടുക്കുന്നില്ല!'), ('B', 'സനലേ, ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞು മൂന്ന് വർഷം ആയാൽ പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('A', 'അയ്യോ, അപ്പോൾ പിന്നെ പഴയത് ഫയൽ ചെയ്യാൻ പറ്റില്ലേ?'), ('B', 'ഇല്ല മകനേ, നിയമപ്രകാരം ആ കാലയളവ് കഴിഞ്ഞാൽ പോർട്ടൽ ആ വഴി അടയ്ക്കും.')],
 {'title': 'പോർട്ടൽ ബ്ലോക്ക്', 'rows': [('കാലാവധി', 'മൂന്ന് വർഷം'), ('നിയമം', 'പോർട്ടൽ ബ്ലോക്ക്'), ('ശ്രദ്ധ', 'സമയം തെറ്റരുത്')], 'total': ('അവസ്ഥ', 'ബ്ലോക്ക് ചെയ്യും')},
 ['ഡ്യൂ ഡേറ്റ് കഴിഞ്ഞ് മൂന്ന് വർഷം ആയാൽ പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.', 'സമയബന്ധിതമായി റിട്ടേണുകൾ ഫയൽ ചെയ്യാൻ പ്രത്യേകം ശ്രദ്ധിക്കുക.'],
 'വൈകിയാൽ പോർട്ടൽ വഴി അടയും,\nസമയത്തിന് ഫയൽ ചെയ്യുക.', topics.CTAS['acc'][1], mentor='B', series='സനലിന്റെ കണക്കുപുസ്തകം', ep=20, next='അടുത്ത എപ്പിസോഡിൽ പുതിയ വിഷയവുമായി കാണാം.', scene='office', theme='faq',
 cap_ml='സനലിന്റെ കണക്കുപുസ്തകം, എപ്പിസോഡ് 20: GST റിട്ടേൺ നൽകാൻ വൈകിയാൽ പോർട്ടൽ എന്ത് ചെയ്യുമെന്ന് അമ്മൂമ്മ വ്യക്തമാക്കുന്നു. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യുക.',
 cap_en='Sanalinte Kanakkupusthakam, episode 20: Ammumma explains what happens to late GST returns on the portal after three years. What are your doubts? Comment ACCOUNTS. Follow to not miss the next episode.',
 cap_mg='Sanalinte Kanakkupusthakam, episode 20: Moonu varsham kazhinjal portal block cheyyum ennu ammumma parayunnu. Comment ACCOUNTS.')

