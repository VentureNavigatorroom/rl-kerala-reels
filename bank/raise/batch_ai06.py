# raise: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzd046', 'preseed_mvp', 'B', 'office', 'ഐഡിയ മാത്രം. എങ്ങനെ പ്രീ-സീഡ് പണം?', [('A', 'wide', 'രാഹുലേ, പ്രോട്ടോടൈപ്പ് പോലും ഇല്ല, പിന്നെങ്ങനെ?'), ('V', 'V', 'നേഹ, ഐഡിയയും MVP ഉണ്ടെങ്കിൽ തുടങ്ങാം.'), ('A', 'A', 'MVP എന്നാൽ ഏറ്റവും ചെറിയ പ്രൊഡക്റ്റ്.'), ('V', 'wide', 'ആദ്യം കസ്റ്റമറുടെ ഫീഡ്ബാക്ക് എടുക്കൂ.')],
 'ഐഡിയയല്ല പ്രധാനം,\nലഭിക്കുന്ന ആദ്യ ഫീഡ്ബാക്ക്.', topics.CTAS['raise'][0], theme='faq',
 cap_ml='പ്രൊട്ടോടൈപ്പ് ഇല്ലാതെ പ്രീ-സീഡ് ഫണ്ടിംഗ് ചോദിക്കാമോ? MVP എന്നാൽ എന്താണെന്ന് നോക്കാം. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Can you raise pre-seed without a prototype? Learn what MVP means for early startups.',
 cap_mg='Prototypes illathe pre-seed funding chodikkamo? MVP ennal enthanu nokkam.')

duo('rzd047', 'community_first', 'B', 'library', 'കമ്മ്യൂണിറ്റിയിൽ നിന്ന് പണം\nപിരിക്കുമ്പോൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'അനൂപേ, രണ്ണനൂറു പേരിൽ കൂടാൻ പാടില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഓഫർ ലെറ്റർ നൽകണം പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ്.'), ('A', 'A', 'ബോർഡ് നിർദ്ദേശിക്കുന്നവർക്ക് മാത്രം.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി പാലിക്കണം.')],
 'നിയമം അറിഞ്ഞു മാത്രം,\nഫണ്ട് സ്വീകരിക്കുക.', topics.CTAS['raise'][0], theme='new',
 cap_ml='പബ്ലിക്കായി ഫണ്ട് പിരിക്കുന്നതിന് നിയമങ്ങളുണ്ട്. പ്രൈവറ്റ് പ്ലേസ്\u200cമെന്റ് എന്താണെന്ന് അറിയാമോ?',
 cap_en='There are rules for raising funds from people. Know about private placement limits.',
 cap_mg='Fund pirikkumbol niyamangal parijayappeduka. Private placement limits ariyuka.')

duo('rzd049', 'angel_round', 'A', 'beach', 'കൺവെർട്ടബിൾ നോട്ട് എന്താണെന്ന്\nഅറിയാമോ?', [('A', 'wide', 'നിഖിലേ, പണം പിന്നീട് ഷെയറായി മാറും.'), ('V', 'V', 'ദിവ്യേ, ഡിപിഐഐടി സ്റ്റാർട്ടപ്പുകൾക്ക് ഇത് കിട്ടും.'), ('A', 'A', 'പത്തു വർഷത്തിനകം മാറ്റാം.'), ('V', 'wide', 'നിബന്ധനകൾ ശ്രദ്ധയോടെ വായിക്കുക.')],
 'വ്യക്തമായ നിബന്ധനകൾ,\nഭാവി സുരക്ഷിതമാക്കും.', topics.CTAS['raise'][1], theme='faq',
 cap_ml='കൺവെർട്ടബിൾ നോട്ട് വഴി എങ്ങനെ ഫണ്ട് സ്വീകരിക്കാം? സ്റ്റാർട്ടപ്പുകൾ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en='How convertible notes work for eligible startups seeking early funds.',
 cap_mg='Convertible note vazhi engane fund sveekarikkam? Startup ariyendathaaya karyangal.')

desk('rzk001', 'marketplace_raise', 'A', 'മാർക്കറ്റ് സൈസ് വലുതായാൽ\nഫണ്ട് കിട്ടുമോ?', [('W', 'wide', 'മാർക്കറ്റ് സൈസ് വലുതായി കാണിച്ചാൽ ആഷിക് ഫണ്ട് തരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ബോ്ട്ടം-അപ്പ് കണക്കുകൾ നീ തന്നെ വ്യക്തമായി കാണിക്കണം.'), ('W', 'close', 'ആകെ വിപണിയുടെ ഒരു ശതമാനം എന്ന് പറഞ്ഞാൽ പോരെ?'), ('K', 'panel:search', 'ആഷിക് യഥാർത്ഥ ഉപഭോക്താക്കളെ താഴെ നിന്ന് മുകളിലേക്ക് എണ്ണി തിട്ടപ്പെടുത്തി.'), ('K', 'panel:growth', 'ആദ്യം നിങ്ങളെ തേടി വരുന്ന യഥാർത്ഥ ഉപഭോക്താക്കൾ എത്രയെന്ന് കണക്കാക്കി.'), ('W', 'think:chat', 'ഇതര ആപ്പുകളുമായി താരതമ്യം ചെയ്താൽ ഇൻവെസ്റ്റർമാർ സമ്മതിക്കുമോ?'), ('K', 'panel:cross', 'മറ്റു വലിയ ആപ്പുകളോട് ഉപമിച്ചാൽ മാത്രം പോരാ, എന്താണ് വ്യത്യാസമെന്ന് പറയണം.'), ('K', 'wide', 'നിങ്ങളുടെ ബിസിനസ്സ് എങ്ങനെ വളരുമെന്ന് വ്യക്തമായ കണക്കുകൾ നൽകണം.'), ('W', 'gag:shake', 'ഈ കണക്കുകൾ എല്ലാം ഒന്നിച്ച് ശരിയാക്കുമ്പോഴേക്കും തല കറങ്ങുന്നു!'), ('K', 'wide', 'ആധി വേണ്ട, വിപണിയിലെ യഥാർത്ഥ സാധ്യതകൾ പഠിച്ച് പതുക്കെ മുന്നോട്ട് പോകൂ.')],
 'യഥാർത്ഥ കണക്കുകൾ\nശരിയായ വഴി', topics.CTAS['raise'][1], example='ആഷിക്', theme='faq', opener='scale',
 cap_ml='മാർക്കറ്റ് സൈസ് കാണിക്കുമ്പോൾ ബോ്ട്ടം-അപ്പ് കണക്കുകൾ ഉപയോഗിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Show bottom-up market size to investors. Comment your questions below.',
 cap_mg='മാർക്കറ്റ് സൈസ് കാണിക്കുന്നതിൽ സംശയമുണ്ടോ? കമന്റ് ചെയ്യൂ.')

