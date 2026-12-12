# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd044', 'ten_staff', 'A', 'library', 'പത്ത് പേരായി, ഇനി ESIC\nനോക്കണ്ടേ?', [('A', 'wide', 'അനൂപേ, സ്റ്റാഫ് പത്തായി, പലരും ചോദിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി ഇഎസ്ഐ വേണോ?'), ('A', 'A', 'പത്ത് ജീവനക്കാരുള്ള സ്ഥാപനങ്ങൾക്ക് ESIC ബാധകമാണ്.'), ('V', 'wide', 'ശമ്പള പരിധി കൃത്യമായി നോക്കുക.')],
 'പത്ത് പേരായാൽ ഉടൻ\nഇഎസ്ഐ നിയമം നോക്കുക', topics.CTAS['pay'][0], theme='crm',
 cap_ml='പത്തോ അതിൽ കൂടുതലോ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങൾക്ക് ESIC ബാധകമാണ്. ശമ്പള പരിധി അനുസരിച്ച് വിഹിതം അടയ്ക്കേണ്ടതുണ്ട്. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര ജീവനക്കാരുണ്ട്?',
 cap_en='Establishments with ten or more employees need to check ESIC applicability. Contributions depend on the wage ceiling. How many staff do you have?',
 cap_mg='പത്ത് സ്റ്റാഫായാൽ ESIC നോക്കേണ്ടി വരും. ശമ്പള പരിധി കൃത്യമായി പാലിക്കുക. നിങ്ങളുടെ സ്ഥാപനത്തിൽ എത്ര പേരുണ്ട്?')

duo('pyd047', 'new_hires_incentive', 'B', 'metro', 'പുതിയ ആളെ എടുത്താൽ\nസർക്കാർ സഹായം കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, പുതിയ കുറച്ചുപേരെ ജോലിക്കെടുത്തു.'), ('V', 'V', 'അഞ്ജലീ, ഇവർക്ക് സർക്കാർ സഹായം കിട്ടുമോ?'), ('A', 'A', 'PM-VBRY പദ്ധതി വഴി വ്യവസ്ഥകൾക്ക് വിധേയമായി ലഭിക്കാം.'), ('V', 'wide', 'ആറുമാസത്തിലധികം ജോലിയിൽ തുടരണം.')],
 'വ്യവസ്ഥകൾ അറിഞ്ഞു ചെയ്യുക\nസർക്കാർ പദ്ധതികൾ ഉപയോഗിക്കുക', topics.CTAS['pay'][1], theme='new',
 cap_ml='PM-VBRY പദ്ധതി വഴി പുതിയ ജീവനക്കാർക്കായി നിശ്ചിത ആനുകൂല്യങ്ങൾ ലഭിക്കാൻ വ്യവസ്ഥകളുണ്ട്. ആറു മാസത്തിൽ കൂടുതൽ ജീവനക്കാർ തുടരണം. ഇത് കുറിച്ച് അറിയാമോ?',
 cap_en='PM-VBRY offers support for additional employees subject to conditions like a six-month retention period. Did you know about this scheme?',
 cap_mg='പുതിയ ആളുകളെ എടുത്താൽ PM-VBRY പദ്ധതി നോക്കാം. നിബന്ധനകൾ പാലിച്ചാൽ സഹായം ലഭിക്കും. ഇത് ഉപയോഗപ്പെടുത്താറുണ്ടോ?')

duo('pyd048', 'first_hire', 'A', 'rooftop', 'ശമ്പളം കൊടുക്കും മുമ്പ്\nഈ തീയതി നോക്കൂ', [('A', 'wide', 'ശ്യാമേ, മാസം തോറും തുക അടയ്ക്കണം.'), ('V', 'V', 'ആര്യേ, എപ്പോഴാണ് അടച്ചു തീർക്കേണ്ടത്?'), ('A', 'A', 'അടുത്ത മാസം പതിനഞ്ച് ദിവസത്തിനകം അടയ്ക്കണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് അടച്ച് പിഴ ഒഴിവാക്കുക.')],
 'കൃത്യസമയത്ത് അടയ്ക്കുക\nനടപടികൾ പാലിക്കുക', topics.CTAS['pay'][0], theme='crm',
 cap_ml='ഓരോ മാസവും കഴിയുമ്പോൾ നിശ്ചിത ദിവസത്തിനകം തുക അടയ്ക്കാൻ ശ്രദ്ധിക്കുക. വൈകിയാൽ ബുദ്ധിമുട്ടുകൾ ഉണ്ടാകാം. ഈ തീയതികൾ ഓർമ്മിക്കാറുണ്ടോ?',
 cap_en='Deposits must be made within fifteen days of the end of the month. Avoid delays by tracking dates. Do you follow this timeline?',
 cap_mg='മാസം കഴിഞ്ഞ് പതിനഞ്ച് ദിവസത്തിനകം തുക അടയ്ക്കണം. വൈകാതെ നോക്കുക. കൃത്യമായി ചെയ്യാറുണ്ടോ?')

duo('pyd049', 'ten_staff', 'A', 'office', 'ശമ്പളത്തിൽ ചെറിയ കൂലിക്ക്\nഎന്ത് വരും?', [('A', 'wide', 'രാഹുലേ, ചിലരുടെ ദിവസക്കൂലി വളരെ കുറവാണ്.'), ('V', 'V', 'നേഹ, ഇവർക്ക് ഇഎസ്ഐ വിഹിതം ഉണ്ടോ?'), ('A', 'A', 'ശരാശരി ദിവസക്കൂലി കുറഞ്ഞവർക്ക് ജീവനക്കാരൻ വിഹിതം ഇല്ല.'), ('V', 'wide', 'സ്ഥാപനം അതിന്റെ വിഹിതം നൽകണം.')],
 'വിഹിതങ്ങൾ മനസ്സിലാക്കുക\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['pay'][0], theme='faq',
 cap_ml='ശരാശരി ദിവസക്കൂലി വളരെ കുറഞ്ഞ ജീവനക്കാർക്ക് ഇഎസ്ഐ ജീവനക്കാരൻ വിഹിതം നൽകേണ്ടതില്ല, എന്നാൽ സ്ഥാപനം അതിന്റെ വിഹിതം നൽകണം. ഇത് അറിയാമോ?',
 cap_en='Employees with very low daily wages do not pay the employee share, but the employer still pays its share. Did you know this?',
 cap_mg='ദിവസക്കൂലി കുറഞ്ഞവർക്ക് ജീവനക്കാരന്റെ വിഹിതം ഇല്ല, എന്നാൽ സ്ഥാപനം അടയ്ക്കണം. ഇത് ശ്രദ്ധിച്ചിട്ടുണ്ടോ?')

