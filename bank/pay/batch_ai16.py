# pay: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pyd081', 'first_hire', 'B', 'office', 'നിയമന കത്ത് നൽകാതെ ആളുകളെ\nഎടുക്കുന്നുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ആളെ എടുത്തു, എന്നാൽ നിയമന കത്ത് നൽകിയില്ല.'), ('V', 'V', 'നേഹ, അതൊരു പ്രശ്നമാണോ? എല്ലാവർക്കും ഇത് കൊടുക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'ലേബർ കോഡുകൾ പ്രകാരം നിയമന കത്ത് നിർബന്ധമാണ്.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുന്നത് സ്ഥാപനത്തിന് സുരക്ഷിതത്വമാണ്.')],
 'നിയമന കത്ത് നൽകുക\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['pay'][1], theme='faq',
 cap_ml='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ നിയമന കത്ത് നൽകേണ്ടത് അത്യാവശ്യമാണ്. ലേബർ കോഡ് നിയമങ്ങൾ അനുസരിച്ച് ഇത് നിർബന്ധമാണ്. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Giving appointment letters to new employees is mandatory under labour codes. Share this with your business friends.',
 cap_mg='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ നിയമന കത്ത് നൽകേണ്ടത് അത്യാവശ്യമാണ്. Share this reel with your business friends.')

duo('pyd082', 'ten_staff', 'A', 'rooftop', 'പത്ത് ജീവനക്കാരായാൽ ESIC\nനിർബന്ധമാണോ?', [('A', 'wide', 'ശ്യാമേ, സ്ഥാപനത്തിൽ പത്ത് പേരായി, ഇനി എന്തൊക്കെ ചെയ്യണം?'), ('V', 'V', 'ആര്യേ, ഇഎസ്ഐ രജിസ്ട്രേഷൻ എടുക്കേണ്ടത് എപ്പോഴാണ്?'), ('A', 'A', 'പത്തോ അതിലധികമോ ജീവനക്കാർ ഉള്ള സ്ഥാപനങ്ങൾക്ക് ഇഎസ്ഐ ബാധകമാണ്.'), ('V', 'wide', 'ശമ്പള പരിധി നോക്കി കൃത്യമായി വിഹിതം അടയ്ക്കുക.')],
 'പത്ത് സ്റ്റാഫായാൽ\nഇഎസ്ഐ നോക്കുക', topics.CTAS['pay'][0], theme='faq',
 cap_ml='സ്ഥാപനത്തിൽ പത്ത് ജീവനക്കാർ തികയുമ്പോൾ ഇഎസ്ഐ ബാധകമാകും. ഇതിന്റെ ശമ്പള പരിധിയും നിയമങ്ങളും അറിഞ്ഞിരിക്കുക. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='ESIC becomes applicable when a establishment reaches ten employees. Share this with your business network.',
 cap_mg='സ്ഥാപനത്തിൽ പത്ത് ജീവനക്കാർ തികയുമ്പോൾ ഇഎസ്ഐ ബാധകമാകും. Share this reel with your business friends.')

duo('pyd083', 'twenty_staff', 'B', 'library', 'ഇരുപത് ജീവനക്കാരായാൽ EPF പരിധി\nമാറിയോ?', [('A', 'wide', 'അനൂപേ, സ്ഥാപനത്തിൽ ആളുകൾ കൂടുന്നു, പിഎഫ് എപ്പോൾ ബാധകമാകും?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇരുപത് സ്റ്റാഫായാൽ പ്രൊവിഡന്റ് ഫണ്ട് എടുക്കേണ്ടി വരുമോ?'), ('A', 'A', 'ഇരുപതോ അതിലധികമോ ജീവനക്കാർ ഉള്ളിടത്ത് ഇപിഎഫ് നിർബന്ധമാണ്.'), ('V', 'wide', 'പുതിയ ശമ്പള പരിധി കൂടി കണക്കിലെടുത്ത് പ്രവർത്തിക്കുക.')],
 'ഇരുപത് സ്റ്റാഫായാൽ\nപിഎഫ് ഉറപ്പാക്കുക', topics.CTAS['pay'][1], theme='new',
 cap_ml='ഇരുപത് ജീവനക്കാർ തികയുമ്പോൾ പ്രൊവിഡന്റ് ഫണ്ട് നിയമങ്ങൾ ബാധകമാകും. ശമ്പള പരിധി മാറ്റങ്ങളും ശ്രദ്ധിക്കുക. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='EPF rules apply when you reach twenty employees. Share this important compliance update with your network.',
 cap_mg='ഇരുപത് ജീവനക്കാർ തികയുമ്പോൾ പ്രൊവിഡന്റ് ഫണ്ട് നിയമങ്ങൾ ബാധകമാകും. Share this reel with your business friends.')

duo('pyd085', 'new_hires_incentive', 'A', 'home', 'പുതിയ സ്റ്റാഫിനെ എടുത്താൽ PM-VBRY\nകിട്ടുമോ?', [('A', 'wide', 'അരുണേ, പുതിയ ആളുകളെ ജോലിക്ക് എടുത്താൽ സർക്കാർ സഹായം കിട്ടുമോ?'), ('V', 'V', 'സ്നേഹേ, പിഎഫ് രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക് ഇതിനുള്ള വഴി ഉണ്ടോ?'), ('A', 'A', 'ചില വ്യവസ്ഥകൾക്ക് വിധേയമായി പുതിയ ജീവനക്കാർക്ക് സഹായം ലഭിക്കും.'), ('V', 'wide', 'ആറ് മാസത്തിൽ കൂടുതൽ നിലനിർത്തുന്നവർക്കാണ് ഇത് ബാധകം.')],
 'വ്യവസ്ഥകൾ അറിഞ്ഞ്\nനടപടി എടുക്കുക', topics.CTAS['pay'][1], theme='faq',
 cap_ml='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ നിബന്ധനകൾക്ക് വിധേയമായി തൊഴിലുടമകൾക്ക് സഹായം ലഭിക്കാറുണ്ട്. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Eligible employers registered with EPFO can get support for additional employees under conditions. Share this.',
 cap_mg='പുതിയ ജീവനക്കാരെ എടുക്കുമ്പോൾ നിബന്ധനകൾക്ക് വിധേയമായി സഹായം ലഭിക്കാറുണ്ട്. Share this reel with your business friends.')
