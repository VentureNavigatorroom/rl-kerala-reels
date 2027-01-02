# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd185', 'service_unit', 'B', 'library', 'സർവീസ് യൂണിറ്റിന് ഉദ്യം ഉണ്ടോ?', [('A', 'wide', 'അനൂപേ, സർവീസ് യൂണിറ്റിന് ഉദ്യം ഉണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ബയർ പണം തരാൻ വീണ്ടും വൈകുന്നു.'), ('A', 'A', 'നാല്പത്തിയഞ്ച് ദിവസത്തിൽ കൂടുതൽ സമയം നൽകരുത്.'), ('V', 'wide', 'നിയമപരമായ പരിഹാരം തേടാൻ സാധിക്കും.')],
 'കൃത്യസമയത്ത് പണം\nവാങ്ങാൻ ശ്രദ്ധിക്കുക', topics.CTAS['ud'][0], theme='crm',
 cap_ml='സർവീസ് യൂണിറ്റുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='How Udyam registration helps service units. Comment your doubts below.',
 cap_mg='സർവീസ് യൂണിറ്റുകൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ. Comment your doubts.')

duo('yd187', 'supplier_unpaid', 'B', 'beach', 'ബിൽ തുക നൽകാൻ ബയർ വൈകുന്നു?', [('A', 'wide', 'നിഖിലേ, ബിൽ തുക നൽകാൻ ബയർ വൈകുന്നു?'), ('V', 'V', 'ദിവ്യേ, തുക ലഭിക്കാൻ പല വഴി നോക്കി.'), ('A', 'A', 'എംഎസ്എംഇ പോർട്ടലിൽ പരാതി നൽകാം.'), ('V', 'wide', 'നിയമപരമായ നടപടികൾ എളുപ്പമാണ്.')],
 'പണം വൈകിയാൽ\nഉടൻ നടപടി എടുക്കുക', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ബിൽ തുക ലഭിക്കാതെ വിഷമിക്കുന്നവർക്ക് ചെയ്യാനാകുന്ന കാര്യങ്ങൾ. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What to do if payment is delayed. Comment your questions.',
 cap_mg='ബിൽ തുക ലഭിക്കാതെ വിഷമിക്കുന്നവർക്ക് ചെയ്യാനാകുന്ന കാര്യങ്ങൾ. Comment your questions.')

duo('yd188', 'manufacturer', 'A', 'classroom', 'മൈക്രോ യൂണിറ്റ് പരിധി എത്ര?', [('A', 'wide', 'ആദർശേ, മൈക്രോ യൂണിറ്റ് പരിധി എത്ര?'), ('V', 'V', 'നിമ്മീ, നിക്ഷേപവും വിറ്റുവരവും നോക്കണം.'), ('A', 'A', 'രണ്ട് പരിധികളും കൃത്യമായി പാലിക്കണം.'), ('V', 'wide', 'പരിധി കഴിഞ്ഞാൽ അടുത്ത വിഭാഗത്തിലേക്ക് മാറും.')],
 'സ്ഥാപനത്തിന്റെ തരം\nശ്രദ്ധയോടെ തിരഞ്ഞെടുക്കുക', topics.CTAS['ud'][1], theme='faq',
 cap_ml='മൈക്രോ, സ്മോൾ യൂണിറ്റുകളുടെ പുതിയ പരിധികളെക്കുറിച്ച് അറിയാമോ? വിവരങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know the new limits for micro and small units? Comment below.',
 cap_mg='മൈക്രോ, സ്മോൾ യൂണിറ്റുകളുടെ പുതിയ പരിധികളെക്കുറിച്ച് അറിയാമോ? Comment below.')

desk('yk016', 'supplier_unpaid', 'A', 'ബിൽ കൊടുത്തിട്ട് 90 ദിവസം.\nബയർ പണം തരുന്നില്ലേ?', [('W', 'wide', 'സത്യം പറ, നൗഫൽ ബിൽ കൊടുത്തിട്ട് 90 ദിവസം കഴിഞ്ഞിട്ടും ബയർ പണം തന്നില്ലെങ്കിൽ ഞാൻ എന്ത് ചെയ്യും?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ അവൻ കൃത്യമായ നിയമപരമായ വഴിയിലൂടെയാണ് നീങ്ങിയത്.'), ('W', 'close', 'എന്താ നിർമ്മാണ യൂണിറ്റിന് ഇതിൽ എന്താണ് പ്രത്യേകത?'), ('K', 'wide', 'ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള നിർമ്മാണ യൂണിറ്റുകൾക്ക് കൃത്യമായ സംരക്ഷണമുണ്ട്.'), ('K', 'panel:clock', 'മൈക്രോ, സ്മോൾ യൂണിറ്റുകൾക്ക് ബയർമാർ 15 ദിവസത്തിനകം പണം നൽകണം.'), ('W', 'think:calendar', 'അതു കഴിഞ്ഞാൽ പിന്നെ എന്താണ് സംഭവിക്കുക?'), ('K', 'panel:bank', 'പരമാവധി 45 ദിവസത്തിനകം നൽകണം, അല്ലെങ്കിൽ ആർബിഐ നിരക്കിന്റെ മൂന്നിരട്ടി പലിശ നൽകണം.'), ('K', 'panel:notice', 'കൂടാതെ എസ്എംഎസ് സമാധാൻ പോർട്ടലിൽ പരാതി നൽകാനും സാധിക്കും.'), ('W', 'gag:shake', 'ഇതുപോലെ വൈകിപ്പിച്ചാൽ ബയർക്ക് എന്ത് സംഭവിക്കും?'), ('K', 'react:laugh', 'വൈകിപ്പിക്കുന്ന ബയർക്ക് ആ തുകയുടെ ഇൻകം ടാക്സ് ഡിഡക്ഷൻ നഷ്ടപ്പെടും.'), ('W', 'wide', 'ഇത് വലിയൊരു കാര്യമാണല്ലോ.')],
 'വൈകുന്ന പേയ്മെന്റിന്\nനിയപരമായ പരിഹാരം', topics.CTAS['ud'][0], example='നൗഫൽ', theme='faq', opener='notice',
 cap_ml='ബിൽ കൊടുത്തിട്ട് മാസങ്ങൾ കഴിഞ്ഞിട്ടും പണം കിട്ടുന്നില്ലേ? നൗഫൽ ചെയ്തതുപോലെ എങ്ങനെ നിയമപരമായ പരിഹാരം കാണാം?',
 cap_en='Buyer delayed payment for 90 days? Know the payment protection rules for registered manufacturing and service units.',
 cap_mg='നിങ്ങളുടെ ബിസിനസ്സ് പേയ്മെന്റുകൾ വൈകാറുണ്ടോ? കമന്റ് ചെയ്യൂ.')

