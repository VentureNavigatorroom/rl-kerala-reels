# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd124', 'manufacturer', 'A', 'office', 'ഉദ്യമിൽ റീ രജിസ്ട്രേഷൻ\nവേണമെന്നുണ്ടോ? ഇല്ല, അത് അറിയാമോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ഉദ്യം രജിസ്ട്രേഷൻ എടുത്തു കഴിഞ്ഞു.'), ('V', 'V', 'നേഹ, ഇത് പിന്നീട് എപ്പോഴെങ്കിലും പുതുക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഇതിന് പുതുക്കൽ ആവശ്യമില്ല, കാലാവധി ഇല്ല.'), ('V', 'wide', 'എന്നാൽ വിവരങ്ങൾ കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം.')],
 'കാലാവധി ഇല്ലെങ്കിലും\nവിവരങ്ങൾ മാറ്റരുത് മറന്ന്', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമില്ല. എന്നാൽ ബിസിനസ്സ് വിവരങ്ങളിൽ മാറ്റം വന്നാൽ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Udyam registration does not require renewal, but details must be kept updated regularly. Drop your questions in comments.',
 cap_mg='Udyam registration-ന് renewal ആവശ്യമില്ല. പക്ഷെ details update ചെയ്യണം. നിങ്ങളുടെ doubts comment ചെയ്യൂ.')

duo('yt125', 'service_unit', 'A', 'library', '3 കാര്യം: ഉദ്യമിൽ ശ്രദ്ധിക്കേണ്ട\nപ്രധാന നിയമങ്ങൾ', [('A', 'wide', 'അനൂപേ, സർക്കാർ ആനുകൂല്യങ്ങൾ കിട്ടാൻ ഇത് വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് എടുക്കാൻ ആധാറും പാനും മതിയാകും.'), ('A', 'A', 'വലിയ സ്ഥാപനങ്ങൾക്ക് കൃത്യം പരിധിയുണ്ട്.'), ('V', 'wide', 'സ്വയം സാക്ഷ്യപ്പെടുത്തിയാണ് ഇത് എടുക്കുന്നത്.')],
 'ഉദ്യം രജിസ്ട്രേഷൻ\nഎളുപ്പത്തിൽ ഓൺലൈൻ വഴി ചെയ്യാം', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരങ്ങൾ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Key points to know about Udyam registration and MSME benefits for businesses. Share this with your business friends.',
 cap_mg='Udyam registration எடுக்கும்போது അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. ഇത് നിങ്ങളുടെ business friends-ന് send ചെയ്യൂ.')

duo('yd126', 'trader_ud', 'B', 'rooftop', 'ചില്ലറ വ്യാപാര കടയ്ക്ക്\nഉദ്യം എടുക്കാമോ?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ കടയ്ക്ക് ഉദ്യം എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ആര്യേ, വ്യാപാര സ്ഥാപനങ്ങൾക്കും ഇപ്പോൾ ഉദ്യം കിട്ടും.'), ('A', 'A', 'എന്നാൽ ഇതിന് പ്രത്യേക പരിധികളുണ്ട്.'), ('V', 'wide', 'പ്രാബ്ല്യ സെക്ടർ ലോണുകൾക്ക് ഇത് ഉപകാരപ്പെടും.')],
 'വ്യാപാര സ്ഥാപനങ്ങൾക്കും\nഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാം', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ചില്ലറ, മൊത്ത വ്യാപാര സ്ഥാപനങ്ങൾക്കും ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാം. ബാങ്ക് വായ്പകൾക്ക് ഇത് സഹായകരമാകും.',
 cap_en='Retail and wholesale traders can also get Udyam registration for priority sector lending benefits.',
 cap_mg='Retail traders-നും Udyam registration എടുക്കാം. Loans-ന് ഇത് helpful ആണ്.')

duo('yd127', 'loan_seeker', 'B', 'classroom', 'ടേൺഓവർ കൂടിയാൽ\nമൈക്രോ കാറ്റഗറി മാറുമോ?', [('A', 'wide', 'ആദർശേ, കമ്പനിയുടെ ടേൺഓവർ ഇപ്പോൾ പത്ത് കോടി.'), ('V', 'V', 'നിമ്മീ, ഇനി മൈക്രോ വിഭാഗത്തിൽ തുടരുമോ?'), ('A', 'A', 'ടേൺഓവർ കൂടിയാൽ വിഭാഗം മാറും.'), ('V', 'wide', 'രണ്ട് പരിധികളും ഒരേപോലെ പാലിക്കണം.')],
 'പരിധികൾ മാറുമ്പോൾ\nവിഭാഗവും മാറും ശ്രദ്ധിക്കുക', topics.CTAS['ud'][1], theme='new',
 cap_ml='ബിസിനസ്സിന്റെ നിക്ഷേപവും ടേൺഓവറും കൂടുമ്പോൾ MSME വിഭാഗം മാറും. പുതിയ പരിധികൾ എന്തെല്ലാമെന്ന് അറിയുക.',
 cap_en='Check how investment and turnover limits affect your MSME classification category changes.',
 cap_mg='Turnover കൂടும்போது MSME category മാറും. പുതിയ limits എന്താണെന്ന് നോക്കൂ.')

duo('yd128', 'manufacturer', 'B', 'home', 'ഉദ്യമിൽ ജിഎസ്ടി നമ്പർ\nനിർബന്ധമാണോ?', [('A', 'wide', 'അരുണേ, എന്റെ ഫാക്ടറിക്ക് ജിഎസ്ടി എടുത്തിട്ടുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഉദ്യം എടുക്കാൻ ജിഎസ്ടി വേണോ?'), ('A', 'A', 'ബിസിനസിന് ജിഎസ്ടി ഉണ്ടെങ്കിൽ നൽകണം.'), ('V', 'wide', 'സ്വയം സാക്ഷ്യപ്പെടുത്തിയാണ് രജിസ്ട്രേഷൻ.')],
 'ഉദ്യം രജിസ്ട്രേഷന്\nആധാറും പാനും മാത്രം മതി', topics.CTAS['ud'][1], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഓൺലൈനായി എവ്വിധം എടുക്കാം? ജിഎസ്ടി വിവരങ്ങൾ എവിടെ നൽകണം എന്നറിയൂ.',
 cap_en='Learn how to register for Udyam online using Aadhaar, PAN and business details.',
 cap_mg='Udyam registration online-ൽ എങ്ങനെ ചെയ്യാം? Details നോക്കൂ.')
