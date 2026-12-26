# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd086', 'nil_filer', 'A', 'office', 'കച്ചവടം ഇല്ലെങ്കിലും\nജി.എസ്.ടി റിട്ടേൺ\nകൊടുക്കണം', [('A', 'wide', 'രാഹുലേ, ഈ മാസം കടയിൽ കച്ചവടം ഒന്നും ഉണ്ടായിരുന്നില്ല.'), ('V', 'V', 'നേഹ, വിൽപന ഇല്ലെങ്കിൽ പിന്നെ എന്തിനാണ് റിട്ടേൺ?'), ('A', 'A', 'വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ കൃത്യമായി നൽകണം.'), ('V', 'wide', 'മറന്നാൽ പിന്നീട് വലിയ ബുദ്ധിമുട്ടുകൾ വരും.')],
 'കച്ചവടം ഇല്ലെങ്കിലും\nറിട്ടേൺ മുടക്കരുത്', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കച്ചവടം ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. ഇത് മറക്കരുത്. നിങ്ങൾക്ക് ഇതിൽ എന്തെങ്കിലും സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='GST returns must be filed even when there are no sales. Do you have any doubts about this?',
 cap_mg='Kachavadam illelum GST return nalkendathundu. Ningalkku ithil enthengillum samshyangal undo?')

duo('acd087', 'small_trader_acc', 'B', 'home', 'മൂന്ന് വർഷം കഴിഞ്ഞു\nപോർട്ടൽ ഇപ്പോൾ\nതുറക്കില്ല', [('A', 'wide', 'അരുണേ, പഴയ റിട്ടേൺ ഫയൽ ചെയ്യാൻ നോക്കുമ്പോൾ പോർട്ടൽ എടുക്കുന്നില്ല.'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് വർഷം കഴിഞ്ഞതല്ലേ, ഇനി ശരിയാകില്ലേ?'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'wide', 'കാലതാമസം വരുത്താതെ ഓരോ മാസവും ഫയൽ ചെയ്യുക.')],
 'കാലം തെറ്റിയാൽ\nപോർട്ടൽ പൂട്ടും', topics.CTAS['acc'][1], theme='faq',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ പഴയ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും. ഈ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='After three years, the GST portal blocks old returns. Send this to that friend.',
 cap_mg='Moonnu varsham kazhinjal GST portal pazhaya return block cheyyum. Ee kuttukaranaranu ithu ayachu kodukku.')

duo('acd088', 'new_company_acc', 'B', 'rooftop', 'ജി.എസ്.ടി-യിൽ വന്ന\nപുതിയ മാറ്റങ്ങൾ\nഅറിഞ്ഞോ?', [('A', 'wide', 'ശ്യാമേ, ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ പലർക്കും കണക്കുകൾ തെറ്റുന്നു.'), ('V', 'V', 'ആര്യേ, ഇപ്പോൾ സെയിൽസ് കണക്കുകൾ എവിടെ നിന്നാണ് വരുന്നത്?'), ('A', 'A', 'ജി.എസ്.ടി-യിൽ സെയിൽസ് ഫിഗറുകൾ ലോക്ക് ചെയ്യപ്പെടും.'), ('V', 'wide', 'തെറ്റുകൾ ഉണ്ടെങ്കിൽ മുൻകൂട്ടി തിരുത്തുക.')],
 'കണക്കുകൾ കൃത്യമായാൽ\nപിഴ ഒഴിവാക്കാം', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ കണക്കുകൾ ലോക്ക് ആകുന്ന പുതിയ രീതി അറിഞ്ഞോ? നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Did you know about the new system where GST sales figures are locked? Comment your thoughts.',
 cap_mg='GST return cheyymbol kanakkukal lock akunna puthiya reethi arinjo? Ningalude abhiprayam comment cheyyu.')

duo('acd089', 'notice_holder', 'B', 'library', 'നികുതി നിയമം മാറി\nപുതിയ രീതികൾ', [('A', 'wide', 'അനൂപേ, വരുമാന കണക്കുകൾ ഒക്കെ കൃത്യമായി സൂക്ഷിക്കുന്നുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പുതിയ നിയമപ്രകാരം സെക്ഷനുകൾ ഒക്കെ മാറിയില്ലേ?'), ('A', 'A', 'പുതിയ ഇൻകം ടാക്സ് ആക്ട് അനുസരിച്ചാണ് ഇനി കണക്കുകൾ.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞ് പ്രവർത്തിക്കുക.')],
 'നിയമം അറിഞ്ഞാൽ\nനഷ്ടം ഒഴിവാക്കാം', topics.CTAS['acc'][0], theme='crm',
 cap_ml='പുതിയ ഇൻകം ടാക്സ് നിയമങ്ങളും ടാക്സ് വർഷവും നിലവിൽ വന്നു. ഇത് ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണികിട്ടും. ഈ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='New income tax laws and tax year are now in effect. Send this to that friend.',
 cap_mg='Puthiya income tax niyamangalum tax varshavum nilavil vannu. Ithu shraddhichilllelum pani kittum. Ee kuttukaranaranu ithu ayachu kodukku.')

duo('acd090', 'freelancer_itr', 'B', 'home', 'ഐ.ടി.ആർ വൈകിയാൽ\nവലിയ ലേറ്റ് ഫീ', [('A', 'wide', 'അരുണേ, കണക്കുകൾ സമർപ്പിക്കാൻ വൈകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'സ്നേഹേ, വൈകിയാൽ പിഴ അടക്കേണ്ടി വരുമോ?'), ('A', 'A', 'വരുമാനത്തിന് അനുസരിച്ച് ആയിരം രൂപയോ അതിൽ കൂടുതലോ പിഴ വരാം.'), ('V', 'wide', 'സമയത്തിന് മുൻപ് തന്നെ ഫയൽ ചെയ്യുക.')],
 'വൈകിയാൽ ഫിടയും\nപിഴയും ഉറപ്പ്', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഐ.ടി.ആർ വൈകിയാൽ വലിയ ലേറ്റ് ഫീ നൽകേണ്ടി വരും. ഇത് ഒഴിവാക്കാൻ സമയത്തിന് ഫയൽ ചെയ്യുക.',
 cap_en='Delaying ITR will lead to heavy late fees. File on time to avoid this.',
 cap_mg='ITR vaikiyaal valiya late fee nalkendi varum. Ithu ozhivakkan samayathinu file cheyyu.')

duo('act091', 'small_trader_acc', 'B', 'metro', '3 കാര്യം:\nഅക്കൗണ്ട് നോട്ടീസ്\nഒഴിവാക്കാൻ', [('A', 'wide', 'കിരണേ, ബില്ലുകളും രേഖകളും കൃത്യമായി സൂക്ഷിക്കാത്തത് വലിയ പ്രശ്നമാണ്.'), ('V', 'V', 'അഞ്ജലീ, എല്ലാ മാസവും ചെയ്യേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'രേഖകൾ സൂക്ഷിക്കുക, റിട്ടേണുകൾ സമയത്തിന് നൽകുക.'), ('V', 'wide', 'കണക്കുകളിൽ കൃത്യത ഉണ്ടെങ്കിൽ നോട്ടീസ് വരാതെ നോക്കാം.')],
 'കണക്കുകൾ സൂക്ഷിച്ചാൽ\nസമാധാനത്തോടെ പോകാം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='അക്കൗണ്ട് നോട്ടീസുകൾ ഒഴിവാക്കാൻ ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Keep these three things in mind to avoid account notices. What is your doubt on this?',
 cap_mg='Account notices ozhivakkan ee moonu karyangal shraddhikkuka. Ningalkku ithil enthu samshayamanu?')

duo('acd092', 'new_company_acc', 'B', 'classroom', 'കമ്പനി തുടങ്ങി\nകണക്കുകൾ ഇല്ലെങ്കിൽ', [('A', 'wide', 'ആദർശേ, ബിസിനസ് രജിസ്റ്റർ ചെയ്തു, പക്ഷേ ഇതുവരെ കച്ചവടം ഒന്നും തുടങ്ങിയില്ല.'), ('V', 'V', 'നിമ്മീ, കച്ചവടം ഇല്ലെങ്കിലും കണക്കുകൾ സൂക്ഷിക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഓരോ മാസവും വേണ്ട പാലനങ്ങൾ കൃത്യമായി ചെയ്യണം.'), ('V', 'wide', 'തുടക്കം മുതലേ കണക്കുകൾ കൃത്യമായി വെയ്ക്കുക.')],
 'തുടക്കം മുതൽ\nകണക്കുകൾ വേണം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ബിസിനസ് തുടങ്ങി കച്ചവടം ഇല്ലെങ്കിലും ചെയ്യേണ്ട പാലനങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിവരം സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='What compliances are needed even without sales? Share this with friends.',
 cap_mg='Business thudangi kachavadam illelum cheyenda palanangal enthenkilum undoo? Ee vivaram suhruthukalkku share cheyyu.')

