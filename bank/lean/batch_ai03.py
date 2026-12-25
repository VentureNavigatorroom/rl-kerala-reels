# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd035', 'preorder_test', 'B', 'home', 'നൂറ് പേർ ലൈക്ക് ചെയ്തു.\nപക്ഷേ ആരും പണം തന്നില്ല.', [('A', 'wide', 'അരുണേ, അഭിനന്ദനങ്ങൾ മാത്രം കിട്ടിയാൽ അത് തെളിവാകില്ല.'), ('V', 'V', 'സ്നേഹേ, പ്രീ-ഓർഡർ എടുത്തു നോക്കൂ.'), ('A', 'A', 'പണവും മുൻകൂർ ഓർഡറുമാണ് ഏറ്റവും വലിയ സിഗ്നൽ.'), ('V', 'wide', 'യഥാർത്ഥ ഉപഭോഗം തിരിച്ചറിയുക.')],
 'വാങ്ങാം എന്ന് പറഞ്ഞതല്ല,\nപണം തന്നതാണ് പ്രധാനം.', topics.CTAS['lean'][1], theme='crm',
 cap_ml='വിലമതിപ്പുകൾ തെളിവല്ല. പ്രീ-ഓർഡർ എടുത്ത ശേഷം എന്ത് ചെയ്യണം? നിങ്ങളുടെ അനുഭവം പങ്കുവെക്കൂ.',
 cap_en='Compliments are not proof. Pre-orders matter most. Share your experience.',
 cap_mg='Abhinandanam thelivalla. Pre-order eduthu nokku. Ningalude anubhavam പങ്കുവെക്കൂ.')

duo('lnd036', 'pivot_point', 'A', 'rooftop', 'ടെസ്റ്റ് പരാജയപ്പെട്ടോ?\nഎല്ലാം മാറ്റേണ്ടതില്ല.', [('A', 'wide', 'ശ്യാമേ, ആദ്യ പരീക്ഷണം പരാജയപ്പെടുന്നത് സ്വാഭാവികമാണ്.'), ('V', 'V', 'ആര്യേ, ഉപഭോക്താവിനെയോ പ്രശ്നത്തെയോ ചാനലോ മാറ്റുക.'), ('A', 'A', 'പഠിച്ച കാര്യങ്ങൾ നിലനിർത്തി പുതിയ വഴി നോക്കൂ.'), ('V', 'wide', 'ഇതാണ് പിവറ്റ് തീരുമാനം.')],
 'പിവറ്റ് എന്നാൽ\nഎല്ലാം കളയലല്ല.', topics.CTAS['lean'][1], theme='new',
 cap_ml='ടെസ്റ്റ് പരാജയപ്പെട്ടാൽ എന്ത് ചെയ്യണം? പിവറ്റ് ചെയ്യേണ്ട വിധം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What to do when a test fails? How to pivot. Comment your questions.',
 cap_mg='Test parajayappettal enthu cheyyanam? Pivot cheyyenda vidham. Samshayam comment cheyyoo.')

duo('lnd037', 'interview_mistake', 'A', 'library', 'അഭിമുഖത്തിൽ ചോദിക്കേണ്ടത്\nഒരു പ്രധാന ചോദ്യം.', [('A', 'wide', 'അനൂപേ, നിങ്ങൾ ഇത് വാങ്ങുമോ എന്ന് ചോദിക്കരുത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, കഴിഞ്ഞ മാസം ഇതിനായി എന്ത് ചെയ്തു?'), ('A', 'A', 'കഴിഞ്ഞ കാലത്തെ പെരുമാറ്റമാണ് യഥാർത്ഥ തെളിവ്.'), ('V', 'wide', 'ആളുകളുടെ മുൻകാല ശീലങ്ങൾ പരിശോധിക്കുക.')],
 'വാങ്ങാം എന്ന് പറഞ്ഞതല്ല,\nകഴിഞ്ഞകാല ചെലവാണ് പ്രധാനം.', topics.CTAS['lean'][0], theme='faq',
 cap_ml='കസ്റ്റമർ ഇന്റർവ്യൂവിൽ എന്തൊക്കെ ചോദിക്കണം? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='What to ask in customer interviews? Comment your doubts below.',
 cap_mg='Customer interview-il enthennu chodikkanam? Ningalude samshayam comment cheyyoo.')

toon('lnx13', 'interview_mistake', 'B', {'A': 'മീര', 'B': 'അമ്മൂമ്മ'}, 'അഭിനന്ദനം കിട്ടി.\nപണം തന്നില്ല.\nഇനി എന്ത് ചെയ്യും?', [('A', 'അമ്മൂമ്മേ, ആളുകൾ നല്ല അഭിപ്രായം പറഞ്ഞു. അഭിനന്ദനങ്ങൾ കിട്ടി.'), ('B', 'അനഘേ, അഭിനന്ദനങ്ങൾ തെളിവല്ല. പണം തന്നോ എന്ന് നോക്കണം.'), ('A', 'അവർ വാങ്ങാം എന്ന് പറഞ്ഞല്ലോ.'), ('B', 'വാങ്ങാം എന്ന് പറയുന്നതും യഥാർത്ഥത്തിൽ പണം തരുന്നതും തമ്മിൽ വ്യത്യാസമുണ്ട്.')],
 {'title': 'അഭിനന്ദനവും തെളിവും', 'rows': [('തെറ്റായ വഴി', 'അഭിനന്ദനം കേൾക്കുക'), ('ശരിയായ വഴി', 'പണം നൽകൽ'), ('ലക്ഷ്യം', 'യഥാർത്ഥ ഉപയോഗം')], 'total': ('ഫലം', 'വിലയിരുത്തൽ')},
 ['അഭിനന്ദനങ്ങളെ തെളിവായി എടുക്കരുത്.', 'പണവും പ്രീ-ഓർഡറുമാണ് ശക്തമായ സിഗ്നൽ.'],
 'യഥാർത്ഥ പ്രവൃത്തിമാത്രം\nഅളക്കുക. ബിസിനസ് വിജയിക്കട്ടെ.', topics.CTAS['lean'][0], mentor='B', series='മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ', ep=13, next='അടുത്ത പരിശോധന തുടങ്ങാം', scene='home', theme='faq',
 cap_ml='മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ, എപ്പിസോഡ് 13: അഭിനന്ദനങ്ങൾ തെളിവല്ലെന്ന് അമ്മൂമ്മ ഓർമ്മിപ്പിക്കുന്നു. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ലീൻ എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Meera's small tests, episode 13: Compliments are not evidence. Comment your questions and follow for more.",
 cap_mg="Meera's small tests, episode 13: Ammumma paranja karyangal. LEAN enn COMMENT cheyyoo. Follow cheyyoo.")

