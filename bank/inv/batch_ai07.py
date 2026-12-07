# inv: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd090', 'nri_investor', 'A', 'rooftop', 'ഗൾഫിൽ നിന്ന് പണം വന്നാൽ\nFC-GPR ഫയൽ ചെയ്യണോ?', [('A', 'wide', 'ശ്യാമേ, ദുബായിലെ അളിയൻ അയച്ച പണത്തിന് FC-GPR വേണം എന്ന് സിഎ പറഞ്ഞു.'), ('V', 'V', 'ആര്യേ, പണം ഏത് ബാങ്ക് അക്കൗണ്ട് വഴിയാണ് അയച്ചത്?'), ('A', 'A', 'ഇന്ത്യയിലെ ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് നോൺ റിപാട്രിയേഷൻ ബേസിസിലാണ് തന്നത്.'), ('V', 'wide', 'അങ്ങനെയാണെങ്കിൽ ഇത് ആഭ്യന്തര നിക്ഷേപമാണ്, FC-GPR ഫയൽ ചെയ്യേണ്ടതില്ല.')],
 'ബാങ്ക് അക്കൗണ്ട് തരം\nവ്യക്തമായി മനസ്സിലാക്കൂ', topics.CTAS['inv'][1], theme='faq',
 cap_ml='എൻആർഐ നിക്ഷേപങ്ങൾ സ്വീകരിക്കുമ്പോൾ റിപാട്രിയേഷൻ ബേസിസ് ആണോ എന്ന് പരിശോധിക്കണം. നോൺ റിപാട്രിയേഷൻ വഴി ഇന്ത്യയിലെ ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് വരുന്ന പണം ആഭ്യന്തര നിക്ഷേപമായി കണക്കാക്കും. സംശയമുണ്ടോ?',
 cap_en='Check if NRI investment is on a repatriation basis or not. Non-repatriation investments from Indian accounts are treated as domestic. Have questions about NRI funding?',
 cap_mg='NRI investment sweekarikkumbol repatriation basis aano enn nokkanam. Domestic investment aayi karutho ennariyano?')

duo('vd091', 'angel', 'B', 'metro', 'എൻജൽ ടാക്സ് നോട്ടീസ്\nഇനി പേടിക്കണോ?', [('A', 'wide', 'കിരണേ, നിക്ഷേപം സ്വീകരിച്ചാൽ എൻജൽ ടാക്സ് അടക്കേണ്ടി വരുമോ എന്ന് പേടിയാണ്.'), ('V', 'V', 'അഞ്ജലീ, ഏത് സാമ്പത്തിക വർഷത്തെ നിക്ഷേപത്തെക്കുറിച്ചാണ് സംസാരിക്കുന്നത്?'), ('A', 'A', '2024-25 സാമ്പത്തിക വർഷം മുതൽ എല്ലാ നിക്ഷേപകർക്കും എൻജൽ ടാക്സ് ഒഴിവാക്കി.'), ('V', 'wide', 'പുതിയ സാമ്പത്തിക വർഷം മുതൽ എൻജൽ ടാക്സിനെക്കുറിച്ച് പേടിക്കേണ്ടതില്ല.')],
 'പുതിയ നിയമങ്ങൾ\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['inv'][1], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പുകൾക്ക് ആശ്വാസമായി എൻജൽ ടാക്സ് പൂർണ്ണമായും ഒഴിവാക്കിയിട്ടുണ്ട്. 2024-25 സാമ്പത്തിക വർഷം മുതലുള്ള എല്ലാ നിക്ഷേപങ്ങൾക്കും ഇത് ബാധകമാണ്. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='Angel tax has been abolished for all investors starting from FY 2024-25. This brings huge relief to early stage startups. Want to know more about valuation rules?',
 cap_mg='FY 2024-25 thottu angel tax muzhuvanaayi ozhivakkiyittund. Ningalude startup-il investor money vangina karyam charcha cheyyaam?')

duo('vd092', 'family_money', 'B', 'home', 'കുടുംബത്തിൽ നിന്നുള്ള പണം\nഎഗ്രിമെന്റ് വേണ്ടേ?', [('A', 'wide', 'അരുണേ, സഹോദരൻ തന്ന പണം ആയതുകൊണ്ട് കമ്പനി ഫയലിങ് ഒന്നും വേണ്ടെന്ന് കരുതി.'), ('V', 'V', 'സ്നേഹേ, ഇത് കമ്പനിക്ക് കടമായിട്ടാണോ അതോ ഓഹരി വാങ്ങിയതാണോ?'), ('A', 'A', 'ഫ്രണ്ട്സിൽ നിന്നും ഫാമിലിയിൽ നിന്നും വാങ്ങുന്നതും ഔദ്യോഗിക നിക്ഷേപമാണ്.'), ('V', 'wide', 'ഓഹരി നൽകി കൃത്യമായ കരാറും ഫോം ഫയലിങ്ങും ഇതിനും നിർബന്ധമാണ്.')],
 'ബന്ധുക്കളിൽ നിന്നുള്ള പണത്തിനും\nനിയമം ഒന്ന് തന്നെ', topics.CTAS['inv'][0], theme='faq',
 cap_ml='കുടുംബത്തിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ വാങ്ങുന്ന തുകയും ഔദ്യോഗിക നിക്ഷേപമായി കണക്കാക്കണം. കൃത്യമായ ഓഹരി കൈമാറ്റവും ആർഒസി ഫയലിങ്ങുകളും ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Money raised from friends and family is still an official equity investment. Proper documentation and ROC filings are mandatory. Need help with compliance?',
 cap_mg='Friends and family tharunna money aano? Ithinum proper share allotment and ROC filing venam. Ningalkku ithu kurichu doubt undo?')

duo('vd093', 'cofounder_split', 'B', 'library', 'ഇൻവെസ്റ്റ്മെന്റ് കരാറുകളുടെ\nശരിയായ ക്രമം?', [('A', 'wide', 'അനൂപേ, ടേം ഷീറ്റ് ഒപ്പിട്ട ഉടൻ തന്നെ SHA ഒപ്പിടാൻ വക്കീൽ പറഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ടേം ഷീറ്റിന് ശേഷം SSA കരാർ ഒപ്പിട്ടിട്ടുണ്ടോ?'), ('A', 'A', 'ടേം ഷീറ്റിന് ശേഷം SSA, അതിന് ശേഷമാണ് SHA ഒപ്പിടേണ്ടത്.'), ('V', 'wide', 'ശരിയായ നിയമപരമായ ക്രമം പാലിക്കുന്നത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കും.')],
 'കരാറുകൾ കൃത്യമായ\nക്രമത്തിൽ ഒപ്പിടൂ', topics.CTAS['inv'][1], theme='crm',
 cap_ml='നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ കരാറുകൾ ഒപ്പിടാൻ നിശ്ചിത ക്രമമുണ്ട്. ടേം ഷീറ്റ് കഴിഞ്ഞാൽ SSA, അതിന് ശേഷം SHA എന്നതാണ് ശരിയായ വഴി. ഇതിനെക്കുറിച്ച് കൂടുതൽ വിവരങ്ങൾ വേണോ?',
 cap_en='There is a proper order for investment documents: Term Sheet -> SSA -> SHA. Following the legal process protects both founders and investors. Want to check your term sheet?',
 cap_mg='Investment documents correct order-il aano sign cheythathu? Term sheet kazhinju SSA pinne SHA. Clear aano?')

duo('vd094', 'founder_raising', 'A', 'gym', 'പണം ലഭിച്ച് 60 ദിവസം!\nഓഹരി നൽകിയില്ലെങ്കിൽ?', [('A', 'wide', 'ജസ്റ്റിനേ, പണം വാങ്ങിയിട്ട് 2 മാസം കഴിഞ്ഞു, ഇതുവരെ ഓഹരി നൽകിയിട്ടില്ല.'), ('V', 'V', 'റിയാ, പണം വാങ്ങി 60 ദിവസത്തിനകം അലോട്ട്മെന്റ് പൂർത്തിയാക്കിയോ?'), ('A', 'A', '60 ദിവസം കഴിഞ്ഞാൽ അടുത്ത 15 ദിവസത്തിനുള്ളിൽ പണം തിരിച്ചുകൊടുക്കണം.'), ('V', 'wide', 'വൈകിയാൽ 12 ശതമാനം പലിശ സഹിതം തുക തിരികെ നൽകേണ്ടി വരും.')],
 'സമയപരിധി കഴിഞ്ഞാൽ\nപലിശ നൽകണം', topics.CTAS['inv'][0], theme='faq',
 cap_ml='നിക്ഷേപകനിൽ നിന്ന് പണം ലഭിച്ചാൽ 60 ദിവസത്തിനുള്ളിൽ ഓഹരികൾ നൽകണം. ഇല്ലെങ്കിൽ 15 ദിവസത്തിനകം പണം തിരികെ നൽകണം, അല്ലെങ്കിൽ 12 ശതമാനം പലിശ നൽകേണ്ടിവരും. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Shares must be allotted within 60 days of receiving investment money. Delay in refunding within the next 15 days attracts 12% annual interest. Got questions on private placement?',
 cap_mg='Investment vangiyal 60 days-inakam share allot cheyyanam. Illenkil 12% interest kodukkandi varum. Clarification venamo?')

duo('vt095', 'founder_raising', 'B', 'office', '3 കാര്യം:\nഓഹരി നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്ററിൽ നിന്ന് പണം വാങ്ങുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'നേഹ, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഓഹരി നൽകി നിക്ഷേപം എടുക്കാനാകൂ.'), ('A', 'A', 'പണം ഇൻവെസ്റ്ററുടെ സ്വന്തം ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് തന്നെ വരണം.'), ('V', 'wide', 'പ്രത്യേകം ബാങ്ക് അക്കൗണ്ടിലേക്ക് മാത്രമേ ഈ പണം വാങ്ങാവൂ.')],
 'നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ\nനിയമങ്ങൾ കൃത്യമായി പാലിക്കൂ', topics.CTAS['inv'][1], theme='tip',
 cap_ml='ഓഹരി നൽകി നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആയിരിക്കണം. ഇൻവെസ്റ്ററുടെ ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് പുതിയ പ്രത്യേക അക്കൗണ്ടിലേക്ക് മാത്രം പണം സ്വീകരിക്കുക. നിക്ഷേപ നിബന്ധനകൾ അറിയണോ?',
 cap_en="3 rules for equity investment: Only Private Limited companies can issue equity, money must come directly from the investor's bank account, and into a separate account. Want details?",
 cap_mg='Equity investment edukkeenda 3 kaaryangal ithaanu. Private limited company mathram, investor bank account direct transfer, separate account. Chat cheyyaamo?')

