# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd219', 'nil_filer', 'B', 'office', 'സെയിൽസ് ഇല്ലെങ്കിൽ പോലും\nGST റിട്ടേൺ നൽകണം', [('A', 'wide', 'രാഹുലേ, കച്ചവടം നടക്കാത്ത മാസങ്ങളിൽ റിട്ടേൺ നൽകേണ്ടതില്ല എന്ന് ചിലർ കരുതുന്നു.'), ('V', 'V', 'നേഹ, വിൽപന നടന്നില്ലെങ്കിലും ഈ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'വരുമാനം ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി സമർപ്പിക്കേണ്ടതാണ്.'), ('V', 'wide', 'കച്ചവടം ഇല്ലെങ്കിലും കണക്കുകൾ കൃത്യമായി നൽകുക.')],
 'സെയിൽസ് ഇല്ലെങ്കിലും\nറിട്ടേൺ നിർബന്ധം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കച്ചവടം നടക്കാത്ത മാസങ്ങളിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് സംബന്ധിച്ച് നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='GST returns must be filed even if there are no sales in a month. Drop your questions in the comments.',
 cap_mg='sales illengilum GST return kodukkanam. ningalude doubts comment cheyyu.')

duo('acd220', 'freelancer_itr', 'A', 'library', 'ഫ്രീലാൻസ് വരുമാനത്തിന്\nITR നൽകാൻ മറക്കരുത്', [('A', 'wide', 'അനൂപേ, ഫ്രീലാൻസ് ജോലികൾക്ക് കിട്ടുന്ന തുകയ്ക്ക് ടാക്സ് റിട്ടേൺ കൊടുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് സാധാരണ ജോലി പോലെ തന്നെയാണോ കണക്കാക്കുന്നത്?'), ('A', 'A', 'വരുമാനത്തിന്റെ തോതനുസരിച്ച് ഐ.ടി.ആർ നൽകേണ്ടി വരും.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ പിഴ ഒഴിവാക്കാം.')],
 'വരുമാനം ചെറുതായാലും\nറിട്ടേൺ നൽകുക', topics.CTAS['acc'][0], theme='crm',
 cap_ml='ഫ്രീലാൻസ് ജോലികളിലൂടെ കിട്ടുന്ന വരുമാനത്തിന് എങ്ങനെ ഐ.ടി.ആർ നൽകണം? നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='How to file ITR for freelance income. Ask your doubts in the comments.',
 cap_mg='freelance jolikaliloode kittunna varumanatthinu engane ITR nalkanam? ningalude doubts chodikku.')

duo('acd221', 'notice_holder', 'A', 'rooftop', 'പോർട്ടൽ ബ്ലോക്ക്\nആകുന്ന സാഹചര്യം', [('A', 'wide', 'ശ്യാമേ, മൂന്ന് വർഷം വരെ റിട്ടേൺ വൈകിയാൽ പോർട്ടൽ വഴി ഫയൽ ചെയ്യാൻ കഴിയാതെ വരും.'), ('V', 'V', 'ആര്യേ, ഇങ്ങനെ വന്നാൽ പിന്നീട് എന്ത് ചെയ്യും?'), ('A', 'A', 'പുതിയ നിയമപ്രകാരം വർഷങ്ങൾ കഴിഞ്ഞുള്ള ഫയലിംഗ് തടയപ്പെടാം.'), ('V', 'wide', 'കാലതാമസം ഒഴിവാക്കാൻ സമയത്ത് ഫയൽ ചെയ്യുക.')],
 'വൈകിയാൽ പോർട്ടൽ\nബ്ലോക്ക് ആകാം', topics.CTAS['acc'][1], theme='new',
 cap_ml='റിട്ടേൺ വൈകിയാൽ പോർട്ടൽ ബ്ലോക്ക് ആകുന്ന നിയമത്തെക്കുറിച്ച് അറിയാമോ? അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Did you know about portal blocking rules for delayed returns? Share your thoughts.',
 cap_mg='return vaikiyal portal block akunna niyamatthekkurichu ariyamo? abhiprayangal pankuvekku.')

duo('acd223', 'small_trader_acc', 'A', 'classroom', 'ജി.എസ്.ടി നിരക്ക്\nമാറിയപ്പോൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ആദർശേ, പഴയ നിരക്കിൽ ബില്ലുകൾ തയ്യാറാക്കിയാൽ പിന്നീട് പ്രശ്നങ്ങൾ ഉണ്ടാകാം.'), ('V', 'V', 'നിമ്മീ, ഇത് ബിസിനസിനെ എങ്ങനെ ബാധിക്കും?'), ('A', 'A', 'പുതിയ നിരക്കുകൾ അനുസരിച്ച് ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ മാറ്റേണ്ടതുണ്ട്.'), ('V', 'wide', 'നിയമ മാറ്റങ്ങൾ അറിഞ്ഞ് പ്രവർത്തിക്കുക.')],
 'പുതിയ നിരക്കുകൾ\nകൃത്യമായി പാലിക്കുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി നിരക്കുകൾ മാറുമ്പോൾ ബിസിനസിൽ വരുത്തേണ്ട മാറ്റങ്ങൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='Changes to make in your business when GST rates update. Comment below.',
 cap_mg='GST narakukal marumbol businessil varuththenda matrangal enthennanu? comment cheyyu.')
