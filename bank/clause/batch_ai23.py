# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld130', 'about_to_sign', 'A', 'office', 'കമ്പനി കരാറിൽ വിചിത്രമായ ഉപാധികൾ\nഒപ്പിടുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, കരാറിൽ പണമിടപാടുകളുടെ കൃത്യമായ തീയതി ഇല്ലെങ്കിൽ പ്രയാസമാണ്'), ('V', 'V', 'നേഹ, തീയതി വെച്ചില്ലെങ്കിൽ പിന്നീട് തുക വൈകിയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'വ്യവസ്ഥകൾ എഴുതിവെച്ചാൽ മാത്രമേ നിയമപരമായ പരിഹാരം ലഭിക്കൂ'), ('V', 'wide', 'കരാർ ഒപ്പിടും മുൻപ് എല്ലാ വരികളും ശ്രദ്ധിച്ച് വായിക്കുക')],
 'കൃത്യമായ വ്യവസ്ഥകൾ\nകരാറിൽ വേണം', topics.CTAS['clause'][1], theme='crm',
 cap_ml='ബിസിനസ് കരാറുകളിൽ പ്രധാനപ്പെട്ട വ്യവസ്ഥകൾ പരിശോധിക്കാതെ ഒപ്പിടരുത്. പണമിടപാടുകൾക്കും സമയപരിധിക്കും വ്യക്തത വേണം. ഈ അറിവ് കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ',
 cap_en='Never sign business agreements without checking key clauses carefully. Clear timelines and terms are essential for every contract. Send this to a friend',
 cap_mg='Business agreements sign cheyyum munp terms check cheyyuka. Send this to someone who needs to see this')

duo('cld131', 'dev_contract', 'B', 'library', 'സോഫ്റ്റ്വെയർ കരാറിൽ സോഴ്സ് കോഡ്\nആരുടെ?', [('A', 'wide', 'അനൂപേ, ആപ്പ് പണിഞ്ഞ് കൊടുത്താലും കോഡ് ഡെവലപ്പർക്ക് തന്നെയായാലോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പണം മുഴുവൻ നൽകിയാൽ കോഡ് നമ്മുടേതാകില്ലേ?'), ('A', 'A', 'കരാറിൽ സോഴ്സ് കോഡ് കൈമാറുന്ന കാര്യം എഴുതി ചേർക്കണം'), ('V', 'wide', 'അില്ലെങ്കിൽ പണി കിട്ടും')],
 'സോഴ്സ് കോഡ് ഉടമസ്ഥത\nകരാറിൽ ഉറപ്പാക്കുക', topics.CTAS['clause'][0], theme='faq',
 cap_ml='ആപ്പുകളും സോഫ്റ്റ്വെയറും നിർമ്മിക്കുമ്പോൾ സോഴ്സ് കോഡ് കമ്പനിക്ക് ലഭിക്കുമെന്ന് കരാറിൽ വ്യക്തമായി എഴുതിയിരിക്കണം. ഇത് ശ്രദ്ധിച്ചില്ലെങ്കിൽ വലിയ പ്രശ്നമാകും.',
 cap_en='Always ensure the source code transfer is clearly mentioned in your tech development contracts to avoid future disputes.',
 cap_mg='Tech development contractil source code transfer clear aayi ezhuthanam.')

duo('cld135', 'dev_contract', 'A', 'classroom', 'ഡിജിറ്റൽ കരാറുകൾക്ക് നിയമസാധുത\nഉണ്ടോ?', [('A', 'wide', 'ആദർശേ, ആധാർ ഇ-സൈൻ ഉപയോഗിച്ച് ഒപ്പിടുന്ന കരാറുകൾ നിയമപരമായി നിലനിൽക്കുമോ?'), ('V', 'V', 'നിമ്മീ, ഐടി നിയമപ്രകാരം ഇവ പൂർണ്ണമായും സാധുവാണ്'), ('A', 'A', 'ചില പ്രത്യേക രേഖകൾ ഒഴികെ മറ്റെല്ലാം ഡിജിറ്റലായി ഒപ്പിടാം'), ('V', 'wide', 'ഇന്ന് വ്യാപകമായി ഈ രീതി ഉപയോഗിക്കുന്നുണ്ട്')],
 'ഡിജിറ്റൽ ഒപ്പുകൾ\nസുരക്ഷിതമാണ്', topics.CTAS['clause'][0], theme='new',
 cap_ml='ഇലക്ട്രോണിക് കരാറുകളും ആധാർ ഇ-സൈനും ഐടി നിയമപ്രകാരം പൂർണ്ണ നിയമസാധുതയുള്ളവയാണ്. ഇത് ബിസിനസ് വേഗത്തിലാക്കാൻ സഹായിക്കും.',
 cap_en='Electronic contracts and Aadhaar eSign are legally valid under the IT Act with a few exceptions.',
 cap_mg='Electronic contracts and Aadhaar eSign IT Act prakaram valid aanu.')

desk('clk014', 'late_payment', 'A', 'കരാറിലെ വൈകിയ പണത്തിന്\nകൂടുതൽ തുക ചോദിക്കാമോ?', [('W', 'wide', 'ഷബ്നയ്ക്ക് പണം മാസങ്ങൾ വൈകിയാണ് കിട്ടിയത്. അധിക തുക ചോദിക്കാമോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. എംഎസ്എംഇ നിയമപ്രകാരം പണം വൈകിയാൽ ഉയർന്ന പലിശ ലഭിക്കും.'), ('W', 'close', 'കരാറിൽ വൈകിയാൽ പിഴ ഇല്ലെങ്കിലും ഇത് കിട്ടുമോ?'), ('K', 'panel:docs', 'രജിസ്റ്റർ ചെയ്ത മൈക്രോ സപ്ലയർമാർക്ക് പറഞ്ഞ സമയത്തിനുള്ളിൽ പണം നൽകണം.'), ('K', 'panel:clock', 'കരാർ ഇല്ലെങ്കിൽ പതിനഞ്ച് ദിവസത്തിനകം പണം നൽകേണ്ടതാണ്.'), ('W', 'think:notice', 'പരമാവധി എത്ര ദിവസം വരെ ഇത് നീണ്ടുപോകാം?'), ('K', 'panel:scale', 'കരാർ ഉണ്ടെങ്കിൽ പോലും നാൽപ്പത്തഞ്ച് ദിവസത്തിൽ കൂടുതൽ വൈകരുത്.'), ('K', 'panel:warning', 'വൈകുന്ന ഓരോ ദിവസത്തിനും ആർബിഐ നിരക്കിന്റെ മൂന്നിരട്ടി കൂട്ടുപലിശ കിട്ടും.'), ('W', 'gag:shake', 'അയ്യോ, ഇത് പലർക്കും അറിയാത്ത കാര്യമാണല്ലോ!'), ('K', 'wide', 'അതുകൊണ്ട് ബിസിനസ് ഇടപാടുകളിൽ പേയ്മെന്റ് തീയതികൾ ശ്രദ്ധിക്കുക.'), ('W', 'close', 'തീർച്ചയായും, ഇനി പണമിടപാടുകളിൽ കൂടുതൽ ശ്രദ്ധിക്കാം.')],
 'വൈകിയുള്ള പണത്തിന്\nഎംഎസ്എംഇ പലിശ.', topics.CTAS['clause'][1], example='ഷബ്ന', theme='faq', opener='calendar',
 cap_ml='രജിസ്റ്റർ ചെയ്ത ചെറുകിട സപ്ലയർമാരുടെ പണം കൃത്യസമയത്ത് നൽകിയില്ലെങ്കിൽ എംഎസ്എംഇ നിയമപ്രകാരം ഉയർന്ന കൂട്ടുപലിശ ലഭിക്കും.',
 cap_en='Delayed payments to registered micro and small suppliers attract compound interest under the MSMED Act.',
 cap_mg='എംഎസ്എംഇ സ്ഥാപനങ്ങൾക്ക് വൈകി ലഭിക്കുന്ന പണത്തിന് പലിശ എങ്ങനെ ബാധകമാകുന്നു എന്ന് നോക്കാം.')

