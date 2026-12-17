# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd076', 'manufacturer', 'B', 'office', 'ബയർ പണം തരാൻ 45 ദിവസം കഴിഞ്ഞു', [('A', 'wide', 'രാഹുലേ, മെഷീൻ കൊടുത്തു 60 ദിവസം കഴിഞ്ഞു.'), ('V', 'V', 'നേഹ, ബയർ പണം തരാൻ വൈകുന്നു.'), ('A', 'A', 'ഉദ്യം ഉണ്ടെങ്കിൽ പലിശ ചോദിക്കാം.'), ('V', 'wide', 'സമധാന പോർട്ടലിൽ പരാതി നൽകാം.')],
 'വൈകുന്ന പണത്തിന്\nനിയമപരമായ പരിഹാരം', topics.CTAS['ud'][1], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള മാനുഫാക്ചറിങ് യൂണിറ്റുകൾക്ക് ബയർമാർ പണം വൈകിച്ചാൽ നിയമപരമായ പരിഹാരമുണ്ട്. MSME Samadhaan പോർട്ടലിൽ പരാതി നൽകാം. നിങ്ങളുടെ ബിസിനസിന് ഇതിനെക്കുറിച്ച് അറിയാമോ?',
 cap_en='Manufacturing and service units registered under Udyam can seek legal recourse for delayed payments from buyers. You can raise complaints on the MSME Samadhaan portal. Did you know about this protection?',
 cap_mg='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള യൂണിറ്റുകൾക്ക് ബയർമാർ പണം വൈകിച്ചാൽ സമധാന പോർട്ടലിൽ പരാതി നൽകാം. ഇത് നിങ്ങളുടെ ബിസിനസിന് അറിയാമോ?')

duo('yd078', 'trader_ud', 'B', 'rooftop', 'വ്യാപാരികൾക്ക് ഉദ്യം എടുക്കാമോ', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങൾ ചില്ലറ വ്യാപാരം നടത്തുന്നു.'), ('V', 'V', 'ആര്യേ, ഞങ്ങൾക്ക് ഉദ്യം എടുക്കാൻ പറ്റുമോ?'), ('A', 'A', 'റീട്ടെയിൽ വ്യാപാരികൾക്കും ഉദ്യം ലഭിക്കും.'), ('V', 'wide', 'എന്നാൽ 45 ദിവസത്തെ പരിരക്ഷ കിട്ടില്ല.')],
 'വ്യാപാരികൾക്കും ഉദ്യം\nമുൻഗണനാ വായ്പയ്ക്ക്', topics.CTAS['ud'][1], theme='new',
 cap_ml='ചില്ലറ, മൊത്തവ്യാപാര സ്ഥാപനങ്ങൾക്കും ഇപ്പോൾ ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാം. എന്നാൽ മുൻഗണനാ വായ്പകൾക്ക് മാത്രമാണ് ഈ സൗകര്യം, പണം വൈകിയുള്ള നിയമപരമായ പരിരക്ഷ ഇതിൽ ലഭ്യമല്ല.',
 cap_en='Retail and wholesale traders can register for Udyam, mainly for priority sector lending benefits. However, the 45-day payment protection does not apply to traders. Are you aware of this rule?',
 cap_mg='ചില്ലറ വ്യാപാരികൾക്കും ഉദ്യം എടുക്കാം, പക്ഷെ 45 ദിവസത്തെ പണ പരിരക്ഷ കിട്ടില്ല. ഇത് ശ്രദ്ധിച്ചിരുന്നോ?')

duo('yd079', 'supplier_unpaid', 'B', 'metro', 'ബയർ പണം തരാതെ വൈകിപ്പിക്കുന്നു', [('A', 'wide', 'കിരണേ, സാധനങ്ങൾ നൽകി മാസങ്ങൾ കഴിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, ബയർ ഫോൺ എടുക്കുന്നില്ല.'), ('A', 'A', 'ഉദ്യം ഉണ്ടെങ്കിൽ പലിശ സഹിതം ചോദിക്കാം.'), ('V', 'wide', 'ആദായ നികുതി നിയമവും ബാധകമാണ്.')],
 'വൈകുന്ന പണത്തിന്\nആദായ നികുതി തടസ്സം', topics.CTAS['ud'][1], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള സ്ഥാപനങ്ങൾക്ക് പണം വൈകിച്ചാൽ ബയർമാർക്ക് ആദായ നികുതി കിഴിവ് ലഭിക്കില്ല. കൂടാതെ ആർബിഐ നിരക്കിന്റെ മൂന്നിരട്ടി പലിശയും ലഭിക്കാൻ നിയമമുണ്ട്.',
 cap_en='Buyers delaying payments to registered MSMEs lose income tax deductions until payment is cleared. This section protects suppliers from delayed dues. Have you faced this issue?',
 cap_mg='ഉദ്യം ഉള്ള സ്ഥാപനങ്ങൾക്ക് പണം വൈകിയാൽ ബയർമാർക്ക് ടാക്സ് ഇളവ് നഷ്ടപ്പെടും. ഈ നിയമം ശ്രദ്ധിച്ചിട്ടുണ്ടോ?')

