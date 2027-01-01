# ud: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd162', 'trader_ud', 'B', 'home', 'കടയ്ക്ക് ഉദ്യം ഉണ്ടെങ്കിൽ\n45 ദിവസത്തെ സംരക്ഷണം കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, കടയ്ക്ക് ഉദ്യം എടുത്താൽ ബയർ 45 ദിവസത്തിനുള്ളിൽ പണം തരണമെന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, റീട്ടെയിൽ ഹോൾസെയിൽ വ്യാപാരികൾക്ക് ഈ ഒരു ആനുകൂല്യം ലഭിക്കില്ല.'), ('A', 'A', 'ലോൺ മുൻഗണനകൾക്ക് വേണ്ടിയാണ് വ്യാപാരികൾക്ക് ഉദ്യം നൽകുന്നത്.'), ('V', 'wide', 'സേവന യൂണിറ്റുകൾക്കും മാനുഫാക്ചറിംഗ് യൂണിറ്റുകൾക്കും മാത്രമാണ് ഈ സംരക്ഷണം.')],
 'വ്യാപാരികൾക്ക് പേയ്മെന്റ്\nസംരക്ഷണം ലഭിക്കില്ല', topics.CTAS['ud'][0], theme='new',
 cap_ml='വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാമെങ്കിലും പേയ്മെന്റ് സംരക്ഷണം ലഭിക്കില്ല. ഇത് ലോൺ ആവശ്യങ്ങൾക്കായി മാത്രമുള്ളതാണ്. സംശയങ്ങൾക്കായി UDYAM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Traders can register for Udyam but won't get payment protection. It is mainly for priority sector lending. Comment UDYAM for doubts.",
 cap_mg='Vyaparikalkku Udyam registration edukkamengilum payment protection labhikilla. Ithu loan avashyangalkkayi mathramullathannu. Samshyangalkkayi UDYAM ennu comment cheyyu.')

duo('yd163', 'loan_seeker', 'B', 'metro', 'ബാങ്ക് ലോണിന്\nഉദ്യം നിർബന്ധമാണോ?', [('A', 'wide', 'കിരണേ, ബിസിനസ് ലോണിന് അപേക്ഷിച്ചപ്പോൾ ബാങ്ക് മാനേജർ ഉദ്യം നമ്പർ ചോദിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, അതെ, ബാങ്ക് ലോൺ മുൻഗണന കിട്ടാൻ ഉദ്യം രജിസ്ട്രേഷൻ സഹായിക്കും.'), ('A', 'A', 'ഈട് ഇല്ലാത്ത CGTMSE ലോണുകൾക്കും ഉദ്യം നമ്പർ ആവശ്യമാണ്.'), ('V', 'wide', 'ആധാർ നമ്പറും പാൻ കാർഡും ഉണ്ടെങ്കിൽ ഇത് ഓൺലൈനായി ചെയ്യാം.')],
 'ബാങ്ക് ലോണിന്\nഉദ്യം സഹായിക്കും', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണുകൾ എളുപ്പമാക്കാൻ ഉദ്യം രജിസ്ട്രേഷൻ സഹായിക്കും. ഈട് ഇല്ലാത്ത ലോണുകൾക്കും ഇത് പ്രധാനമാണ്. വിവരങ്ങൾക്കായി MSME എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Udyam registration helps in getting business loans easier. It is essential for collateral-free loans. Comment MSME for details.',
 cap_mg='Bank loanukal eluppamakkan Udyam registration sahayikkum. Eedu illatha loanukalkkum ithu pradhanamanu. Vivarangalkkayi MSME ennu comment cheyyu.')

desk('yk013', 'trader_ud', 'A', 'വ്യാപാരികളുടെ ഉദ്യം രജിസ്ട്രേഷൻ\n45 ദിവസത്തെ സംരക്ഷണം തരുമോ?', [('W', 'wide', 'വ്യാപാരികളുടെ ഉദ്യം രജിസ്ട്രേഷൻ 45 ദിവസത്തെ പേയ്മെന്റ് സംരക്ഷണം തരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ തന്നെ കാര്യം മനസ്സിലാക്കണം.'), ('W', 'close', 'അതെയോ? റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഇത് ബാധകമല്ലേ?'), ('K', 'panel:shop', 'വിദ്യയുടെ കട റീട്ടെയിൽ വ്യാപാരമായതുകൊണ്ട് മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ് ഉദ്യം.'), ('K', 'panel:cross', 'വ്യാപാരികൾക്ക് നിർമ്മാണ യൂണിറ്റുകൾക്കുള്ള ആ 45 ദിവസത്തെ നിയമപരമായ സംരക്ഷണം കിട്ടില്ല.'), ('W', 'think:notice', 'അപ്പോൾ വ്യാപാരികൾക്ക് ഈ സംരക്ഷണം ലഭിക്കില്ലെന്നാണോ പറയുന്നത്?'), ('K', 'panel:bank', 'ഉദ്യം രജിസ്ട്രേഷൻ വഴി മുൻഗണനാ വായ്പകളും ജാമ്യമില്ലാ വായ്പകളും എളുപ്പം കിട്ടും.'), ('K', 'panel:tick', 'പക്ഷേ പേയ്മെന്റ് വൈകിയാൽ പരാതി നൽകാനുള്ള നിയമപരമായ പരിധി ഇതിൽ വരില്ല.'), ('W', 'gag:papers', 'ഇത് ഞാൻ ശ്രദ്ധിക്കാതെ പോയല്ലോ!'), ('K', 'react:laugh', 'വ്യാപാരികൾ ഉദ്യം എടുത്തോളൂ, പക്ഷെ പേയ്മെന്റ് നിയമങ്ങൾ അറിഞ്ഞു പ്രവർത്തിക്കൂ.'), ('W', 'close', 'തീർച്ചയായും, ഇനിമുതൽ ഞാൻ ഇത് ശ്രദ്ധിക്കാം.')],
 'വ്യാപാരികളുടെ ഉദ്യം;\nശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ', topics.CTAS['ud'][0], example='വിദ്യ', theme='faq', opener='phone',
 cap_ml='വ്യാപാരികളുടെ ഉദ്യം രജിസ്ട്രേഷൻ സംബന്ധിച്ച സംശയങ്ങൾ വ്യക്തമാക്കുന്നു. റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം എടുക്കാമെങ്കിലും പേയ്മെന്റ് സംരക്ഷണം ബാധകമല്ല.\n\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Clarifying Udyam registration rules for retail and wholesale traders regarding payment protection.',
 cap_mg='Udyam registration rules for traders.')

