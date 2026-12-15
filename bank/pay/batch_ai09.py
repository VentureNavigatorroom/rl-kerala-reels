# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd061', 'twenty_staff', 'A', 'rooftop', 'ഇരുപത് ജീവനക്കാരായാൽ പിഎഫ് മാറും', [('A', 'wide', 'ശ്യാമേ, കമ്പനി വളർന്നു, സ്റ്റാഫുകളുടെ എണ്ണം ഇരുപതായി.'), ('V', 'V', 'ആര്യേ, ഇതുവരെയുള്ള ശമ്പള കണക്കുകൾ മതിയോ?'), ('A', 'A', 'ഇരുപത് പേരായാൽ പുതിയ പിഎഫ് നിയമങ്ങൾ ബാധകമാകും.'), ('V', 'wide', 'ശമ്പള പരിധി മാറിയത് കൃത്യമായി അറിയുക.')],
 'സ്റ്റാഫുകൾ ഇരുപതായാൽ\nശ്രദ്ധയോടെ മുന്നോട്ട് പോവുക', topics.CTAS['pay'][1], theme='new',
 cap_ml='കമ്പനിയിൽ ഇരുപത് ജീവനക്കാർ തികയുമ്പോൾ പിഎഫ് കാര്യങ്ങളിൽ മാറ്റങ്ങൾ വരും. പുതിയ ശമ്പള പരിധി എന്താണെന്ന് അറിയാമോ?',
 cap_en='When your team hits 20 staff, PF rules change. Do you know the updated wage ceiling for your business?',
 cap_mg='സ്റ്റാഫുകൾ ഇരുപതായിക്കഴിഞ്ഞാൽ പിഎഫ് കാര്യങ്ങൾ മാറും. പുതിയ കണക്കുകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.')

duo('pyd063', 'first_hire', 'B', 'metro', 'ശമ്പളം കൊടുക്കും മുൻപ് ഇത് നോക്കൂ', [('A', 'wide', 'കിരണേ, മാസാമാസം ശമ്പളം കൊടുക്കുമ്പോൾ ചെറിയ അശ്രദ്ധ വരാം.'), ('V', 'V', 'അഞ്ജലീ, ഇത് പിന്നീട് വലിയ പിഴയിലേക്ക് നയിക്കുമോ?'), ('A', 'A', 'തീയതികൾ തെറ്റാതെ ഇഎസ്ഐ തുക അടയ്ക്കണം.'), ('V', 'wide', 'മാസാവസാനം കൃത്യമായ കണക്കുകൾ സൂക്ഷിക്കുക.')],
 'ശമ്പളം നൽകും മുൻപ്\nഈ തീയതികൾ ഓർക്കുക', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ശമ്പളം കൊടുക്കുന്നതിനൊപ്പം ഇഎസ്ഐ അടയ്ക്കേണ്ട തീയതിയും ഓർക്കണം. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Along with salary, remember the ESIC payment deadlines. Send this helpful reminder to your business partner or friend.',
 cap_mg='ശമ്പളം കൊടുക്കും മുൻപ് ഈ തീയതികൾ നോക്കണം. ഈ വിവരം ബിസിനസ് ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')
