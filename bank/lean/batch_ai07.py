# lean: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('lnd045', 'preorder_test', 'A', 'home', 'പ്രീ-ഓർഡർ എടുത്തു. പിന്നെ എന്ത്\nചെയ്യണം?', [('A', 'wide', 'അരുണേ, സാധനം നൽകും മുൻപ് പ്രീ-ഓർഡർ എടുത്തു നോക്കി.'), ('V', 'V', 'സ്നേഹേ, പണം വാങ്ങിയ ശേഷം കൃത്യസമയത്ത് നൽകാൻ പറ്റുമോ?'), ('A', 'A', 'വ്യക്തമായ റീഫണ്ട് വ്യവസ്ഥകൾ ആദ്യം തന്നെ പറയണം.'), ('V', 'wide', 'വാഗ്ദാനങ്ങൾ പാലിച്ചാൽ മാത്രമേ വിശ്വാസം കിട്ടൂ.')],
 'കൃത്യമായ വ്യവസ്ഥകൾ\nപാലിക്കുക', topics.CTAS['lean'][0], theme='faq',
 cap_ml='പ്രീ-ഓർഡർ എടുക്കുമ്പോൾ റീഫണ്ട് വ്യവസ്ഥകളും തീയതിയും വ്യക്തമാക്കുക. വിശ്വാസമാണ് പ്രധാനം. നിങ്ങളുടെ സംശയം കമന്റ് ചെയ്യൂ.',
 cap_en='Set clear refund terms and delivery dates when taking pre-orders. Trust is key. Comment your questions below.',
 cap_mg='Pre-order edukumbol refund termsum theeyathiyum vyakthamakuka. Viswasamanu pradhanam. Commentsil chodyangal eduthu chodikuka.')

toon('lnx18', 'mvp_builder', 'B', {'A': 'മീര', 'B': 'അമ്മൂമ്മ'}, 'ആപ്പ് ഉണ്ടാക്കാതെ\nബിസിനസ്\nതുടങ്ങാമോ?', [('A', 'അമ്മൂമ്മേ, ആപ്പ് ഉണ്ടാക്കാതെ എങ്ങനെ ടെസ്റ്റ് ചെയ്യും?'), ('B', 'മീരയേ, ഏറ്റവും ചെറിയ ടെസ്റ്റ് ആണ് MVP അഥവാ കുറഞ്ഞത് ഉപകാരപ്രദമായ ഉത്പന്നം.'), ('A', 'അത് പകുതി ആപ്പ് ആണോ?'), ('B', 'അല്ല, ഉപഭോക്താക്കളുടെ സംശയം തീർക്കാൻ കൈകൊണ്ട് ചെയ്യുന്ന സേവനമോ ലാൻഡിംഗ് പേജോ ആകാം.')],
 {'title': 'MVP അറിവുകൾ', 'rows': [('ആദ്യം', 'ഏറ്റവും ചെറിയ ടെസ്റ്റ്'), ('ഉദ്ദേശ്യം', 'റിസ്ക് പരിശോധിക്കൽ'), ('രൂപം', 'ലാൻഡിംഗ് പേജ് അല്ലെങ്കിൽ കൈകൊണ്ട്')], 'total': ('ലക്ഷ്യം', 'യഥാർത്ഥ പെരുമാറ്റം അറിയുക')},
 ['ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് ഏറ്റവും ചെറിയ ടെസ്റ്റ് ചെയ്യുക.', 'ഇത് പകുതി ആപ്പ് അല്ല, ആവശ്യമായ പരിശോധനയാണ്.'],
 'ആപ്പ് വേഗത്തിൽ ഉണ്ടാക്കാം,\nപക്ഷേ ടെസ്റ്റ് ആദ്യം വേണം.', topics.CTAS['lean'][0], mentor='B', series='മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ', ep=18, next='അടുത്ത പരിശോധനയിലേക്ക് കടക്കാം', scene='home', theme='faq',
 cap_ml='മീരയുടെ ചെറിയ ടെസ്റ്റുകൾ, എപ്പിസോഡ് 18: ആപ്പ് നിർമ്മിക്കുന്നതിന് മുൻപ് എങ്ങനെ ടെസ്റ്റ് ചെയ്യാം എന്ന് നോക്കാം. ഉപഭോക്താക്കളുടെ റിസ്ക് പരിശോധിക്കാൻ MVP സഹായിക്കുന്നു. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. പുതിയ എപ്പിസോഡ് നഷ്ടപ്പെടാകാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Meera's Small Tests, episode 18: Learn how to test your idea before building an app using an MVP. Comment your questions below! Follow for the next episode.",
 cap_mg="Meera's cheriya testukal, episode 18: App undakkum munpu eppadi test cheyyum ennariyoo. Comment cheyyoo, follow cheyyoo.")

