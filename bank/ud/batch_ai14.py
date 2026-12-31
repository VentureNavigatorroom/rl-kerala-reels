# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yt112', 'service_unit', 'A', 'library', '3 കാര്യം:\nഉദ്യം റജിസ്ട്രേഷൻ പുതുക്കൽ വേണോ?', [('A', 'wide', 'അനൂപേ, പുതിയ സംരംഭങ്ങൾ തുടങ്ങുമ്പോൾ ഉദ്യം എടുക്കാറുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിന് പിന്നീട് പുതുക്കൽ ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഉദ്യമിന് പുതുക്കൽ ഇല്ല, എന്നാൽ വിവരങ്ങൾ മാറ്റങ്ങൾ വരുമ്പോൾ അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'കൃത്യമായ വിവരങ്ങൾ നൽകി പോർട്ടൽ അപ്ഡേറ്റ് ആയി സൂക്ഷിക്കുക.')],
 'പുതുക്കൽ ആവശ്യമില്ല\nവിവരങ്ങൾ മാറ്റാം', topics.CTAS['ud'][0], theme='tip',
 cap_ml='ഉദ്യം റജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമില്ല. എന്നാൽ ബിസിനസ് വിവരങ്ങളിൽ മാറ്റങ്ങൾ വരുമ്പോൾ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യേണ്ടതാണ്.',
 cap_en='Udyam registration does not require renewal, but you must keep your business details updated on the portal when changes occur.',
 cap_mg='Udyam registrationnu renewal thevayilla. Pakshe business details marumbol portalil update cheyyenda undu.')

duo('yd113', 'trader_ud', 'B', 'rooftop', 'വ്യാപാര സ്ഥാപനങ്ങൾക്ക് ഉദ്യം\nകിട്ടുമോ? അറിഞ്ഞിരിക്കേണ്ട കാര്യം!', [('A', 'wide', 'ശ്യാമേ, റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം എടുക്കാൻ പറ്റുമോ എന്ന് പലരും ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'ആര്യേ, വ്യാപാരികൾക്കും ഇപ്പോൾ റജിസ്ട്രേഷൻ ലഭിക്കുമോ?'), ('A', 'A', 'ഹോൾസെയിൽ, റീട്ടെയിൽ വ്യാപാരികൾക്ക് ഉദ്യം റജിസ്ട്രേഷൻ എടുക്കാം.'), ('V', 'wide', 'എന്നാൽ മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ് ഈ ആനുകൂല്യം.')],
 'വ്യാപാരികൾക്കും ഉദ്യം\nലഭ്യമാണ് ഇപ്പോൾ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='റീട്ടെയിൽ, ഹോൾസെയിൽ വ്യാപാരികൾക്കും ഇപ്പോൾ ഉദ്യം റജിസ്ട്രേഷൻ എടുക്കാവുന്നതാണ്. ഇത് മുൻഗണനാ വായ്പകൾക്ക് സഹായിക്കും.',
 cap_en='Retail and wholesale traders can also get Udyam registration now, which helps with priority sector lending.',
 cap_mg='Retail, wholesale tradersnum ippol Udyam registration edukkaam. Ithu priority sector lending nu sahayamakum.')

duo('yd114', 'loan_seeker', 'B', 'home', 'ബാങ്ക് ലോണിന് ഉദ്യം വേണം.\nഎങ്ങനെ ചെയ്യും?', [('A', 'wide', 'അരുണേ, സംരംഭത്തിന് ലോൺ ചോദിക്കുമ്പോൾ മാനേജർ ഉദ്യം സർട്ടിഫിക്കറ്റ് ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഇത് ഓൺ ലൈൻ വഴി എങ്ങനെയാണ് എടുക്കുന്നത്?'), ('A', 'A', 'ആധാറും പാനും ഉപയോഗിച്ച് സ്വയം സാക്ഷ്യപ്പെടുത്തി റജിസ്ട്രേഷൻ പൂർത്തിയാക്കാം.'), ('V', 'wide', 'ബാങ്ക് ആവശ്യപ്പെടുന്ന പ്രധാന രേഖയാണിത്.')],
 'ആധാർ വഴി ചെയ്യാം\nഉദ്യം റജിസ്ട്രേഷൻ', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും മറ്റ് ആവശ്യങ്ങൾക്കും ഉദ്യം റജിസ്ട്രേഷൻ വളരെ പ്രധാനപ്പെട്ട ഒരു രേഖയാണ്. ഇത് എങ്ങനെ എടുക്കാമെന്ന് നോക്കാം.',
 cap_en='Udyam registration is an important document for bank loans and other business needs. Learn how to get it easily.',
 cap_mg='Bank loanum matrum Udyam registration romba mukhyamanu. Ith engane edukkam enn nokku.')

duo('yd115', 'supplier_unpaid', 'B', 'metro', 'പണം തരാൻ വൈകിയാൽ\nബയർ കുടുങ്ങും!', [('A', 'wide', 'കിരണേ, ഉദ്യം റജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക് പണം നൽകാൻ വൈകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'അഞ്ജലീ, നിശ്ചിത ദിവസത്തിനകം പണം നൽകിയില്ലെങ്കിൽ എന്ത് നിയമമാണ് ഉള്ളത്?'), ('A', 'A', 'കരാർ പ്രകാരം പരമാവധി നാളുകൾക്കകം പണം നൽകിയില്ലെങ്കിൽ ഉയർന്ന പലിശ നൽകേണ്ടി വരും.'), ('V', 'wide', 'വൈകുന്ന പണത്തിന് ആർ ബി ഐ നിരക്കനുസരിച്ച് കൂട്ടുപലിശ ബാധകമാണ്.')],
 'വൈകിയാൽ പലിശ\nനൽകേണ്ടി വരും', topics.CTAS['ud'][1], theme='new',
 cap_ml='ഉദ്യം റജിസ്ട്രേഷൻ ഉള്ള യൂണിറ്റുകൾക്ക് പണം നൽകാൻ വൈകിയാൽ ഉയർന്ന പലിശ നൽകേണ്ടി വരും. ഇത് സംബന്ധിച്ച നിയമങ്ങൾ അറിയുക.',
 cap_en='Delayed payments to registered Udyam units attract high compound interest based on RBI rates. Know the rules.',
 cap_mg='Udyam registered unitnukku panam nalkaan vayakaayal uyarnna palisa nalkendi varum. Ithu sambandhicha niyamangal ariyu.')

duo('yt116', 'manufacturer', 'A', 'classroom', '3 കാര്യം:\nമൈക്രോ സ്മാൾ വ്യത്യാസം അറിയാമോ?', [('A', 'wide', 'ആദർശേ, സംരംഭങ്ങളുടെ വിറ്റുവരവും നിക്ഷേപവും അടിസ്ഥാനമാക്കി തരംതിരിച്ചിട്ടുണ്ട്.'), ('V', 'V', 'നിമ്മീ, എത്രയാണ് ഇതിന്റെ പരിധി എന്ന് അറിയാമോ?'), ('A', 'A', 'നിക്ഷേപവും ടേൺഓവറും കണക്കാക്കിയാണ് മൈക്രോ, സ്മാൾ വിഭാഗങ്ങൾ നിശ്ചയിക്കുന്നത്.'), ('V', 'wide', 'ഈ പരിധികൾ കൃത്യമായി മനസ്സിലാക്കി സംരംഭം മുന്നോട്ട് കൊണ്ടുപോകുക.')],
 'നിക്ഷേപവും ടേൺഓവറും\nശ്രദ്ധിക്കുക', topics.CTAS['ud'][1], theme='tip',
 cap_ml='സംരംഭങ്ങളുടെ നിക്ഷേപവും ടേൺഓവറും അടിസ്ഥാനമാക്കിയാണ് മൈക്രോ, സ്മാൾ, മീഡിയം വിഭാഗങ്ങൾ നിശ്ചയിക്കുന്നത്. ഇതിന്റെ പരിധികൾ അറിയുക.',
 cap_en='Micro, small and medium enterprises are classified based on investment and turnover limits. Know the criteria.',
 cap_mg='Micro, small, medium categories nishchikkunathu investmentum turnoverum adisthanamaakki aanu. Ithinte paridhikal ariyu.')

duo('yd117', 'loan_seeker', 'A', 'office', 'ബിസിനസ് ലോൺ എടുക്കാൻ\nആദ്യം ഇത് ചെയ്യൂ!', [('A', 'wide', 'രാഹുലേ, പുതിയ സംരംഭം തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് ഉപകാരപ്പെടും.'), ('V', 'V', 'നേഹ, ബാങ്ക് ലോണിന് ആവശ്യമായ പ്രധാന രേഖകളിൽ ഒന്നാണിത്.'), ('A', 'A', 'ഉദ്യം റജിസ്ട്രേഷൻ എടുത്താൽ സർക്കാർ ആനുകൂല്യങ്ങളും വായ്പകളും എളുപ്പമാകും.'), ('V', 'wide', 'ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന ആ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['ud'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഈ വിവരം പങ്കുവെക്കൂ. ഇത് അവർക്ക് ഏറെ ഉപകാരപ്പെടും.',
 cap_en='Share this important business registration info with your friend who is planning to start a new venture.',
 cap_mg='Puthiya business thudangaan aagrahikkunna ningalude kuttukaarkku ee vivaram share cheyyoo. Ithu avarkku orennam upakarappadum.')

