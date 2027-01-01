# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd155', 'manufacturer', 'B', 'office', 'ഉദ്യമിൽ മൈക്രോ യൂണിറ്റിന്റെ പരിധി\nഎത്ര?', [('A', 'wide', 'രാഹുലേ, നിക്ഷേപവും ടേൺഓവറും നോക്കണം.'), ('V', 'V', 'നേഹ, രണ്ടും കൂടി നോക്കണമോ?'), ('A', 'A', 'നിക്ഷേപം இரண்டര കോടിയും ടേൺഓവർ പത്ത് കോടിയും.'), ('V', 'wide', 'രണ്ട് പരിധികളും പാലിക്കണം.')],
 'പരിധി മാറാം\nശ്രദ്ധിക്കുക', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യമിൽ മൈക്രോ യൂണിറ്റ് ആധാർ നമ്പറും പാൻ കാർഡും ഉപയോഗിച്ച് രജിസ്റ്റർ ചെയ്യാം. നിക്ഷേപവും ടേൺഓവറും കൃത്യമായി പരിശോധിക്കുക. നിങ്ങൾക്ക് എന്താണ് സംശയമുള്ളത്?',
 cap_en='Check the investment and turnover limits for micro manufacturing units on Udyam. What are your thoughts?',
 cap_mg='Udyamil micro unit limit ethra aanu? Investmentyum turnoverum nookkanam. Ningalude abhiprayam enthu?')

duo('yt156', 'service_unit', 'B', 'library', '3 കാര്യം: സർവീസ് യൂണിറ്റിന്റെ ഉദ്യം\nപരിധി.', [('A', 'wide', 'അനൂപേ, സർവീസ് യൂണിറ്റുകൾക്കും ഉദ്യം എടുക്കാം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിന് എന്തൊക്കെയാണ് നോക്കേണ്ടത്?'), ('A', 'A', 'മൈക്രോ യൂണിറ്റിന് രണ്ടര കോടി നിക്ഷേപ പരിധിയാണ്.'), ('V', 'wide', 'ടേൺഓവർ പത്ത് കോടി വരെയാകാം.')],
 'നിയമങ്ങൾ അറിയുക\nസുരക്ഷിതരാവുക', topics.CTAS['ud'][1], theme='tip',
 cap_ml='സർവീസ് യൂണിറ്റുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Check these three points for service unit Udyam registration limits. Comment your questions below.',
 cap_mg='Service unit Udyam limits enthaannu nokku. Itha reendu karyangal shraddhikkuka. Comment your doubts.')

duo('yd158', 'loan_seeker', 'A', 'home', 'കൊളാറ്ററൽ ഇല്ലാത്ത ലോണിന് എന്ത്\nവേണം?', [('A', 'wide', 'അരുണേ, ഈട് ഇല്ലാതെ എങ്ങനെ ലോൺ കിട്ടും?'), ('V', 'V', 'സ്നേഹേ, ബാങ്ക് പല രേഖകളും ചോദിക്കുന്നുണ്ട്.'), ('A', 'A', 'ഉദ്യം രജിസ്ട്രേഷൻ ഉണ്ടെങ്കിൽ പ്രയോജനപ്പെടും.'), ('V', 'wide', 'സിജിടിഎംഎസ്ഇ വഴി ലോൺ ലഭിക്കാൻ സഹായിക്കും.')],
 'രേഖകൾ തയ്യാറാക്കുക\nബാങ്കുമായി സംസാരിക്കുക', topics.CTAS['ud'][1], theme='crm',
 cap_ml='കൊളാറ്ററൽ ഇല്ലാത്ത ലോണുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എങ്ങനെ സഹായിക്കുന്നു എന്ന് അറിയാമോ? സുഹൃത്തുക്കളുമായി ഇത് പങ്കുവെക്കൂ.',
 cap_en='Know how Udyam registration helps in getting collateral-free loans. Send this to a friend starting a business.',
 cap_mg='Collateral illaatha loaninu Udyam engane sahayamakkum? Send this to your friend starting a shop.')

duo('yd161', 'service_unit', 'A', 'hospital', 'ഉദ്യം പോർട്ടലിൽ എന്തൊക്കെ വിവരങ്ങൾ\nവേണം?', [('A', 'wide', 'ജോസഫേ, രജിസ്ട്രേഷൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ നൽകണം?'), ('V', 'V', 'ലക്ഷ്മീ, ആധാർ നമ്പറും പാനും മതിയോ?'), ('A', 'A', 'ആധാറും പാനും ജിഎസ്ടി നമ്പറും വേണം.'), ('V', 'wide', 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ മതിയാകും.')],
 'ശരിയായ വിവരങ്ങൾ നൽകുക\nരജിസ്ട്രേഷൻ പൂർത്തിയാക്കുക', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഓൺലൈനായി ആധാർ, പാൻ എന്നിവ ഉപയോഗിച്ച് എങ്ങനെ ചെയ്യാമെന്ന് അറിയാമോ? നിങ്ങളുടെ അഭിപ്രായങ്ങൾ അറിയിക്കൂ.',
 cap_en='Know what details are needed for online Udyam registration using Aadhaar and PAN. Comment below.',
 cap_mg='Udyam registration online cheyyan entokke venam? Comment your doubts below.')

desk('yk012', 'trader_ud', 'A', 'വ്യാപാരികളുടെ ഉദ്യം രജിസ്ട്രേഷൻ\n45 ദിവസത്തെ പേയ്മെന്റ് തരുമോ?', [('W', 'wide', 'വ്യാപാരികളുടെ ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് ബിൽ തുക വേഗത്തിൽ കിട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. വ്യാപാരികൾക്ക് ലോൺ മുൻഗണന മാത്രം, പേയ്മെന്റ് സംരക്ഷണം ഇല്ല.'), ('W', 'close', 'അപ്പോൾ കച്ചവടക്കാർക്ക് ഈ രജിസ്ട്രേഷൻ കൊണ്ട് എന്താണ് ഗുണം?'), ('K', 'panel:shop', 'കാവ്യ തന്റെ ട്രേഡിംഗ് ബിസിനസിന് ഉദ്യം രജിസ്ട്രേഷൻ എടുത്തു.'), ('K', 'panel:bank', 'ബാങ്ക് വായ്പയിൽ മുൻഗണന നേടാൻ മാത്രമാണ് അവൾക്ക് അത് സഹായിച്ചത്.'), ('W', 'think:notice', 'കസ്റ്റമർ പണം വൈകിച്ചാൽ കാവ്യക്ക് പരാതി കൊടുക്കാൻ കഴിയില്ലേ?'), ('K', 'panel:warning', 'റീട്ടെയിൽ വ്യാപാരികൾക്ക് 45 ദിവസത്തെ പേയ്മെന്റ് നിയമം ബാധകമല്ല.'), ('K', 'panel:shield', 'ഉൽപ്പാദന സർവീസ് സ്ഥാപനങ്ങൾക്കാണ് പേയ്മെന്റ് സംരക്ഷണം ഉള്ളത്.'), ('W', 'gag:shake', 'കച്ചവടക്കാർക്ക് പേയ്മെന്റ് ഗ്യാരണ്ടി ഇല്ലെന്ന് ഞാൻ ഇപ്പോഴാണ് അറിഞ്ഞത്!'), ('K', 'wide', 'വായ്പ ആവശ്യങ്ങൾക്ക് മാത്രം വ്യാപാരികൾ ഉദ്യം ഉപയോഗിക്കുക.')],
 'വ്യാപാരികൾക്ക് വായ്പാ മുൻഗണന\nപേയ്മെന്റ് സംരക്ഷണം ലഭിക്കില്ല', topics.CTAS['ud'][0], example='കാവ്യ', theme='faq', opener='shop',
 cap_ml='റീട്ടെയിൽ Wholesale വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ ബാങ്ക് വായ്പയിലെ മുൻഗണനയ്ക്ക് മാത്രമാണ് ഉപകരിക്കുന്നത്. 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണ നിയമം വ്യാപാരികൾക്ക് ബാധകമല്ല. കൂടുതൽ അറിയാൻ UDYAM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Udyam registration for retail and wholesale traders provides access to priority sector lending only. The 45-day buyer payment protection is not applicable to traders. Comment UDYAM to learn more.',
 cap_mg='Reettayil Wholesale vyaapaarikkalkku Udyam registration bank vaaypayile mungananaykku maathramaanu upakarikkunnathu. 45 divasathe payment samrakshana niyamam vyaapaarikkalkku baadhakamalla. Kooduthal ariyaan UDYAM ennu comment cheyyoo.')
