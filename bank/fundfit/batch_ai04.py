# fundfit: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ffd040', 'profitable_shop', 'B', 'office', '15% ഷെയർ ഇൻവെസ്റ്റർക്ക് നൽകിയപ്പോൾ', [('A', 'wide', 'രാഹുലേ, ആദ്യം തന്ന പണം വലുതായിരുന്നു.'), ('V', 'V', 'നേഹ, പക്ഷേ എല്ലാ മാസത്തെ ലാഭവും കൊടുക്കേണ്ടി വരുന്നു.'), ('A', 'A', 'ഇനി എന്നും ഈ പങ്കാളിത്തം തുടരുമോ?'), ('V', 'wide', 'ഇൻവെസ്റ്റർക്ക് ഇക്വിറ്റി കൊടുത്താൽ ലാഭവും പങ്കിടണം.')],
 'ഇക്വിറ്റി കൊടുക്കും മുൻപ്\nഇത് ആലോചിക്കൂ', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='സ്ഥിരമായി ലാഭമുള്ള ബിസിനസിന് ലോണാണോ അതോ ഇക്വിറ്റിയാണോ നല്ലത് എന്ന് നോക്കാം.',
 cap_en='Understand the difference between giving equity and taking a loan for your business.',
 cap_mg='Bussinesil equity kodukum munp ith aalochikoo.')

duo('ffd041', 'stock_credit', 'B', 'library', 'കടമായി സ്റ്റോക്ക് എടുത്തപ്പോൾ', [('A', 'wide', 'അനൂപേ, സപ്ലയർ തന്ന കാലാവധി കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പക്ഷേ വിലക്കുറവ് കിട്ടിയതുമില്ല.'), ('A', 'A', 'ഇത് യഥാർത്ഥത്തിൽ ലാഭമാണോ നഷ്ടമാണോ?'), ('V', 'wide', 'കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ നഷ്ടം കൂടാം.')],
 'ക്യാഷ് ഡിസ്കൗണ്ട്\nനഷ്ടപ്പെടുന്നത് വലിയ ചെലവാണ്', topics.CTAS['fundfit'][0], theme='faq',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ഉള്ള ഒളിഞ്ഞിരിക്കുന്ന ചെലവുകൾ എന്തൊക്കെയാണ്?',
 cap_en='Check the hidden costs of taking stock on credit instead of cash discounts.',
 cap_mg='Kadamayi stock edukumpol ulla cheriya silvukal manasilaakku.')

duo('ffd042', 'partnership_raise', 'B', 'library', 'പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിൽ പണം വേണം', [('A', 'wide', 'അനൂപേ, പുതിയ പങ്കാളി പണവുമായി വരാൻ തയ്യാറാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, പക്ഷേ കമ്പനിക്ക് ഷെയറുകൾ ഇല്ലല്ലോ?'), ('A', 'A', 'ഇനി ഇൻവെസ്റ്ററെ എങ്ങനെ ചേർക്കും?'), ('V', 'wide', 'പാർട്ണർഷിപ്പിൽ പുതിയ ആൾ വരുമ്പോൾ ബാധ്യത കൂടും.')],
 'പാർട്ണർഷിപ്പ് ഫേമിന്\nഷെയറുകൾ ഇല്ല', topics.CTAS['fundfit'][1], theme='new',
 cap_ml='പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിൽ ഇൻവെസ്റ്ററെ എങ്ങനെ ചേർക്കണം എന്ന് നോക്കാം.',
 cap_en='How investors join a partnership firm since there are no shares.',
 cap_mg='Partnership firmil investor varubol ulla karyangal.')

duo('ffd043', 'direct_import', 'A', 'home', 'ചൈനയിൽ നിന്ന് നേരിട്ട് ഇറക്കുമതി', [('A', 'wide', 'അരുണേ, ആദ്യമായി കപ്പൽ മാർഗ്ഗം സ്റ്റോക്ക് എത്തി.'), ('V', 'V', 'സ്നേഹേ, കസ്റ്റംസ് ഓഫീസിൽ രേഖകൾ ചോദിക്കുന്നു.'), ('A', 'A', 'ഏത് നമ്പറാണ് ആദ്യം എടുക്കേണ്ടത്?'), ('V', 'wide', 'ഇറക്കുമതിക്ക് IEC തീർച്ചയായും വേണം.')],
 'IEC ഇല്ലാതെ സാധനം\nകസ്റ്റംസിൽ കിടക്കും', topics.CTAS['fundfit'][1], theme='faq',
 cap_ml='നേരിട്ട് ഇറക്കുമതി ചെയ്യുമ്പോൾ ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണ്?',
 cap_en='Documents needed when importing goods directly from abroad.',
 cap_mg='Direct import cheyyumbol venda document enthanu.')

duo('ffd044', 'partnership_raise', 'B', 'metro', 'ഈടില്ലാത്ത ലോൺ ചോദിക്കുമ്പോൾ', [('A', 'wide', 'കിരണേ, സി.ജി.ടി.എം.എസ്.ഇ വഴി ലോൺ കിട്ടുമെന്ന് കേട്ടു.'), ('V', 'V', 'അഞ്ജലീ, പക്ഷേ ജാമ്യമില്ലാതെ ബാങ്ക് തരുമോ?'), ('A', 'A', 'പത്ത് കോടി വരെ പരിധി ഉയർത്തിയിട്ടുണ്ട്.'), ('V', 'wide', 'എന്നാൽ അനുമതി നൽകുന്നത് ബാങ്കാണ്.')],
 'അന്തിമ തീരുമാനം\nബാങ്കിന്റേതാണ്', topics.CTAS['fundfit'][0], theme='crm',
 cap_ml='ഈടില്ലാത്ത ലോണുകൾക്കായി CGTMSE പദ്ധതി എങ്ങനെ പ്രയോജനപ്പെടുത്താം?',
 cap_en='Understanding collateral-free loans under the CGTMSE scheme.',
 cap_mg='Collateral free loan patti manasilaakku.')

duo('ffd045', 'profitable_shop', 'A', 'office', 'ഒരു പ്രൊജക്റ്റ് റിപ്പോർട്ട് പലർക്ക്', [('A', 'wide', 'രാഹുലേ, ബാങ്കിൽ ലോണിന് കൊടുത്തതേ നൽകിയുള്ളൂ.'), ('V', 'V', 'നേഹ, അത് തന്നെ സർക്കാർ പദ്ധതിക്കും നൽകി.'), ('A', 'A', 'ഇൻവെസ്റ്റർക്കും ഈ റിപ്പോർട്ട് മതിയോ?'), ('V', 'wide', 'കൃത്യമായ പ്രൊജക്റ്റ് റിപ്പോർട്ട് എവിടെയും ഉപയോഗിക്കാം.')],
 'ഒരു പ്രൊജക്റ്റ് റിപ്പോർട്ട്\nപല ആവശ്യങ്ങൾക്ക്', topics.CTAS['fundfit'][1], theme='new',
 cap_ml='വ്യക്തമായ പ്രൊജക്റ്റ് റിപ്പോർട്ട് എങ്ങനെ ബാങ്കുകൾക്കും പദ്ധതികൾക്കും ഉപയോഗിക്കാം.',
 cap_en='Reusing a single project report for banks and schemes.',
 cap_mg='Project report bankinum investorum engane upayogikkam.')

desk('ffk001', 'stock_credit', 'A', 'കടമായി സ്റ്റോക്ക് എടുത്താൽ\nനഷ്ടം വരുമോ?', [('W', 'wide', 'സത്യം പറ, ധന്യ കടമായി സ്റ്റോക്ക് എടുത്തപ്പോൾ ലോൺ എടുക്കാത്തത് പ്രശ്നമായോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ സപ്ലയറുടെ ക്രെഡിറ്റ് വിലയും ക്യാഷ് ഡിസ്കൗണ്ടും നീ നോക്കണം.'), ('W', 'close', 'കടമായി സാധനങ്ങൾ വാങ്ങുമ്പോൾ അതിൽ വലിയ തുക നഷ്ടമാകുമോ?'), ('K', 'panel:shop', 'ധന്യ സപ്ലയറുടെ കയ്യിൽ നിന്ന് കടമായി സ്റ്റോക്ക് വാങ്ങിയപ്പോൾ കിഴിവ് നഷ്ടമായി.'), ('K', 'panel:scale', 'സപ്ലയറുടെ കൂടിയ വിലയും നഷ്ടപ്പെട്ട ഡിസ്കൗണ്ടും കൂട്ടി നോക്കണം.'), ('W', 'think:scale', 'ഇത് ചെറിയ തുകയാണെന്ന് കരുതി പലരും ഇത് വിട്ടു കളയാറില്ലേ?'), ('K', 'panel:notice', 'കണക്ക് കൂട്ടിയാൽ ഇതിന്റെ ചെലവ് ബാങ്ക് ലോണിന്റെ പലിശയേക്കാൾ കൂടുതലാണ്.'), ('K', 'panel:scale', 'സ്റ്റോക്ക് കടമായി വാങ്ങുന്നതിന് പകരം വർക്കിംഗ് ക്യാപിറ്റൽ ലോൺ നല്ലതാണ്.'), ('W', 'gag:papers', 'ഈ ചെറിയ കണക്കുകൾ നോക്കിയില്ലെങ്കിൽ വലിയ നഷ്ടമാകുമല്ലോ!'), ('K', 'react:smile', 'അതുകൊണ്ട് കടം വാങ്ങുന്നതിന് മുൻപ് കൃത്യമായ കണക്കുകൾ പരിശോധിക്കുക.'), ('W', 'close', 'ഇനി മുതൽ ഈ അബദ്ധം ഞാൻ ആവർത്തിക്കില്ല.')],
 'സ്റ്റോക്ക് എടുക്കും മുൻപ്,\nയഥാർത്ഥ ചെലവ് കണക്കാക്കൂ.', topics.CTAS['fundfit'][1], example='ധന്യ', theme='faq', opener='docs',
 cap_ml='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ നഷ്ടം വരുന്നത് എങ്ങനെയെന്ന് ധന്യയുടെ അനുഭവം നോക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='See how taking stock on credit has a hidden cost for Dhanya. Drop your questions below for our next reel.',
 cap_mg='കടമായി സ്റ്റോക്ക് എടുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ')

