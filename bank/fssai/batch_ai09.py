# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fsd059', 'home_baker', 'A', 'home', 'വീട്ടു കേക്കിന് FSSAI നമ്പർ വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഒന്നര കോടി വരെ ടേൺഓവർ ഇല്ലല്ലോ.'), ('A', 'A', 'എങ്കിലും അടിസ്ഥാന രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'പതിനാലക്ക നമ്പർ ലേബലിൽ നിർബന്ധം.')],
 'വീട്ടു പലഹാരങ്ങൾക്കും\nരജിസ്ട്രേഷൻ വേണം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='വീട്ടിൽ ഉണ്ടാക്കുന്ന പലഹാരങ്ങൾ വിൽക്കുമ്പോൾ FSSAI അടിസ്ഥാന രജിസ്ട്രേഷൻ എടുക്കണം. നിങ്ങളുടെ കേക്ക് ബിസിനസിന് നമ്പർ എടുത്തോ?',
 cap_en='Home bakers need a basic FSSAI registration even if turnover is low. Have you got your number yet?',
 cap_mg='Veettil undakkunna palaharangal vilkkumbol FSSAI adisthana registration edukkanam. Ningalude cake businessinu number edutho?')

duo('fsd061', 'home_baker', 'A', 'home', 'ലൈസൻസ് കാറ്റഗറി മാറിയാൽ എന്ത് ചെയ്യണം?', [('A', 'wide', 'അരുണേ, ബിസിനസ് വളർന്ന് ടേൺഓവർ മാറി.'), ('V', 'V', 'സ്നേഹേ, പുതിയ ലൈസൻസിനായി വീണ്ടും പണം അടയ്ക്കണോ?'), ('A', 'A', 'സ്വയം പ്രഖ്യാപനം വഴി മാറാം.'), ('V', 'wide', 'മുമ്പ് അടച്ച തുക അഡ്ജസ്റ്റ് ചെയ്യും.')],
 'മാറ്റങ്ങൾ എളുപ്പത്തിൽ\nഫോസ്കോസ് വഴി ചെയ്യാം', topics.CTAS['fssai'][0], theme='new',
 cap_ml='ബിസിനസ് വളർച്ചയനുസരിച്ച് കാറ്റഗറി മാറുമ്പോൾ വലിയ ബുദ്ധിമുട്ടില്ലാതെ പോർട്ടൽ വഴി സെൽഫ് ഡിക്ലറേഷൻ നൽകി മാറ്റം വരുത്താം.',
 cap_en='As your business grows, you can easily shift categories on the portal through a simple self-declaration.',
 cap_mg='Business valarchayanusarichu category marumbol valiya budhimuttillathe portal vazhi self declaration nalki mattam varutham.')

