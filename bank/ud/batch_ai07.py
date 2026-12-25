# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd081', 'manufacturer', 'B', 'office', '10 കോടി ടേൺഓവർ.\nഉദ്യം രജിസ്ട്രേഷൻ\nഇല്ലേ?', [('A', 'wide', 'രാഹുലേ, പുതിയ നിയമം വന്നത് അറിഞ്ഞോ?'), ('V', 'V', 'നേഹ, ഇതാണോ ആ ഉദ്യോഗസ്ഥൻ പറഞ്ഞത്?'), ('A', 'A', 'രണ്ട് ലിമിറ്റും നോക്കണം ഇപ്പോൾ.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കൂ.')],
 'നിയമങ്ങൾ അറിയുക\nസുരക്ഷിതരാവുക', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷനിൽ പുതിയ പരിധികൾ ബാധകമാണ്. ടേൺഓവറും നിക്ഷേപവും പരിശോധിക്കുക. നിങ്ങളുടെ ബിസിനസിൽ ഈ മാറ്റങ്ങൾ ബാധകമാണോ?',
 cap_en='New turnover and investment limits apply to Udyam registration. Are these changes applicable to your business?',
 cap_mg='Udyam registrationil puthiya paridhikal badhakamanu. Turnverum nikshepavum parisholikkuka.')

duo('yd082', 'trader_ud', 'A', 'library', 'വ്യാപാര സ്ഥാപനത്തിന്\nഉദ്യം എടുത്തു.\n45 ദിവസത്തെ പരിരക്ഷ കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, ചില്ലറ വ്യാപാരത്തിന് എടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, പണം വൈകിയാൽ കേസ് കൊടുക്കാമോ?'), ('A', 'A', 'റീട്ടെയിൽ വ്യാപാരികൾക്ക് ആനുകൂല്യം ഇല്ല.'), ('V', 'wide', 'മുൻഗണനാ വായ്പയ്ക്ക് മാത്രം ഉപയോഗിക്കാം.')],
 'വ്യാപാര നിയമങ്ങൾ\nമനസ്സിലാക്കുക', topics.CTAS['ud'][0], theme='crm',
 cap_ml='ചില്ലറ വ്യാപാരികൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ കൊണ്ട് എന്തൊക്കെ പ്രയോജനങ്ങൾ ഉണ്ട്? നിങ്ങളുടെ അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='What are the benefits of Udyam registration for retail traders? Share your thoughts.',
 cap_mg='Chillar vyaparikalukku Udyam registration kondu enthokke prayojanangal undu?')

duo('yd083', 'service_unit', 'A', 'metro', 'സേവന മേഖലയിലെ സ്ഥാപനം.\nഉദ്യം രജിസ്ട്രേഷൻ\nആവശ്യമുണ്ടോ?', [('A', 'wide', 'കിരണേ, സേവന യൂണിറ്റിന് ഉദ്യം എടുക്കണം.'), ('V', 'V', 'അഞ്ജലീ, ഇതിന് എന്തൊക്കെ രേഖകൾ വേണം?'), ('A', 'A', 'ആധാറും പാനും മാത്രം മതിയാകും.'), ('V', 'wide', 'ഓൺലൈനായി സൗജന്യമായി ചെയ്യാം.')],
 'എളുപ്പത്തിൽ ചെയ്യാം\nരജിസ്ട്രേഷൻ', topics.CTAS['ud'][1], theme='new',
 cap_ml='സേവന മേഖലയിലെ സംരംഭങ്ങൾക്ക് ഉദ്യം രജിസ്ട്രേഷൻ എങ്ങനെ സഹായിക്കും? ഈ വിവരം ആർക്കൊക്കെ ഉപകാരപ്പെടും?',
 cap_en='How does Udyam registration help service sector enterprises? Who will find this useful?',
 cap_mg='Sevana mekhalayile sambarambhangalkku Udyam registration engane sahayikkum?')

duo('yd086', 'manufacturer', 'A', 'classroom', 'ചെറുകിട യൂണിറ്റ്.\nഉദ്യം പുതുക്കൽ\nഎപ്പോഴാണ്?', [('A', 'wide', 'ആദർശേ, രജിസ്ട്രേഷൻ പുതുക്കേണ്ടതുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ഇതുവരെ അറിയിപ്പ് വന്നില്ലല്ലോ.'), ('A', 'A', 'പുതുക്കൽ ആവശ്യമില്ല.'), ('V', 'wide', 'വിവരങ്ങൾ അപ്ഡേറ്റ് ചെയ്യണം.')],
 'കൃത്യമായ വിവരങ്ങൾ\nനൽകുക', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ കാലാവധി കഴിഞ്ഞാൽ പുതുക്കേണ്ടതുണ്ടോ? ഇതുപോലെ സംശയങ്ങളുള്ള സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you need to renew Udyam registration after expiry? Send this reel to friends with similar doubts.',
 cap_mg='Udyam registration kalavadhi kazhinjal puthukkatheundundo?')

duo('yt087', 'manufacturer', 'A', 'home', '3 കാര്യം:\nഉദ്യം രജിസ്ട്രേഷനിൽ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'അരുണേ, ആധാർ ലിങ്ക് ചെയ്യണം.'), ('V', 'V', 'സ്നേഹേ, വിവരങ്ങൾ കൃത്യമായി നൽകുക.'), ('A', 'A', 'വർഷം തോറും റിട്ടേൺ നോക്കണം.'), ('V', 'wide', 'മാറ്റങ്ങൾ വരുത്താൻ മറക്കരുത്.')],
 'ശരിയായ രീതികൾ\nപാലിക്കുക', topics.CTAS['ud'][1], theme='tip',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ചെയ്യുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='What are the key points to remember while doing Udyam registration? Comment your questions, we will make a reel for good questions.',
 cap_mg='Udyam registration cheyyumbol arinjirikkenda pradhana karyangal enthokke yan?')

toon('yx11', 'manufacturer', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സുരേഷ്'}, 'ഉദ്യം രജിസ്ട്രേഷൻ വിവരങ്ങൾ\nപുതുക്കാൻ മറക്കരുത്', [('A', 'അപ്പൂപ്പേ, ഉദ്യം രജിസ്ട്രേഷൻ എടുത്തതിനുശേഷം പിന്നെ പുതുക്കേണ്ടി വരുമോ?'), ('B', 'ബിനുവേ, ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ഇല്ല. എങ്കിലും വിവരങ്ങൾ എപ്പോഴും കാലികമായി സൂക്ഷിക്കണം.'), ('A', 'അത് എന്തുകൊണ്ടാണ് അങ്ങനെ പറയുന്നത്?'), ('B', 'സ്ഥാപനത്തിന്റെ ടേൺഓവർ അല്ലെങ്കിൽ നിക്ഷേപം മാറുമ്പോൾ പോർട്ടലിൽ കൃത്യമായി തിരുത്തി നൽകണം.')],
 {'title': 'ഉദ്യം വിവരങ്ങൾ', 'rows': [('പുതുക്കൽ', 'ഇല്ല'), ('വിവരങ്ങൾ', 'മാറ്റങ്ങൾ ചേർക്കുക'), ('പോർട്ടൽ', 'ഓൺലൈൻ വഴി')], 'total': ('ശ്രദ്ധിക്കുക', 'കൃത്യത')},
 ['ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ആവശ്യമില്ല.', 'വിവരങ്ങളിൽ മാറ്റം വന്നാൽ ഉടൻ പോർട്ടലിൽ അപ്ഡേറ്റ് ചെയ്യണം.'],
 'ഉദ്യം വിവരങ്ങൾ കൃത്യമായി\nസൂക്ഷിക്കുക ബിസിനസ്\nവളർച്ചയ്ക്ക് ഇത് അത്യാവശ്യമാണ്', topics.CTAS['ud'][0], mentor='B', series='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്', ep=11, next='മൈക്രോ സ്ഥാപനങ്ങളുടെ പരിധി എങ്ങനെ അറിയാം?', scene='shop', theme='faq',
 cap_ml='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്, എപ്പിസോഡ് 11: ഉദ്യം രജിസ്ട്രേഷന് പുതുക്കൽ ഇല്ലെങ്കിലും വിവരങ്ങൾ എപ്പോഴും അപ്ഡേറ്റ് ചെയ്യേണ്ടത് എങ്ങനെയെന്ന് അപ്പൂപ്പൻ ബിനുവിന് പറഞ്ഞ് കൊടുക്കുന്നു. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Binu's Workshop, episode 11: Binu learns from grandfather about updating Udyam registration details. Comment your doubts below, and follow for the next episode!",
 cap_mg="Binu's Workshop, episode 11: Udyam registration update details. Follow cheyyoo!")

toon('yx12', 'service_unit', 'B', {'A': 'ബിനു', 'B': 'അപ്പൂപ്പൻ', 'C': 'സുരേഷ്'}, 'മൈക്രോ സ്ഥാപനങ്ങളുടെ പരിധി\nമാറ്റങ്ങൾ അറിയാമോ', [('A', 'അപ്പൂപ്പേ, ഞങ്ങളുടെ സർവീസ് യൂണിറ്റിന്റെ ടേൺഓവറും നിക്ഷേപവും കണക്കാക്കുന്നത് എങ്ങനെയാണ്?'), ('B', 'ബിനുവേ, മൈക്രോ സ്ഥാപനമാകാൻ നിക്ഷേപം നിശ്ചിത പരിധിക്കുള്ളിലും ടേൺഓവർ നിശ്ചിത പരിധിക്കുള്ളിലും ആയിരിക്കണം.'), ('A', 'രണ്ടും കൂടി നോക്കുമോ അതോ ഏതെങ്കിലും ഒന്ന് മതിയോ?'), ('B', 'രണ്ട് പരിധികളും ഒരേസമയം പാലിക്കണം. ഏതെങ്കിലും ഒന്ന് കൂടിയാൽ അടുത്ത വിഭാഗത്തിലേക്ക് മാറും.')],
 {'title': 'മൈക്രോ പരിധി', 'rows': [('നിക്ഷേപം', 'പരിധി പാലിക്കണം'), ('ടേൺഓവർ', 'പരിധി പാലിക്കണം'), ('തരം', 'രണ്ടും നോക്കണം')], 'total': ('വ്യാപ്തി', 'രണ്ട് നിബന്ധന')},
 ['മൈക്രോ വിഭാഗത്തിൽ വരാൻ നിക്ഷേപവും ടേൺഓവറും ഒരുപോലെ ബാധകമാണ്.', 'ഏതെങ്കിലും പരിധി മറികടന്നാൽ ഉയർന്ന വിഭാഗത്തിലേക്ക് മാറേണ്ടി വരും.'],
 'സ്ഥാപനത്തിന്റെ അളവുകോലുകൾ\nഅറിഞ്ഞിരിക്കുക നിയമങ്ങൾ\nകൃത്യമായി പാലിക്കുക', topics.CTAS['ud'][1], mentor='B', series='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്', ep=12, next='ബയർ പണം തരാൻ വൈകിയാൽ എന്ത് ചെയ്യും?', scene='shop', theme='faq',
 cap_ml='ബിനുവിന്റെ വർക്ക്ഷോപ്പ്, എപ്പിസോഡ് 12: മൈക്രോ സ്ഥാപനങ്ങളുടെ നിക്ഷേപവും ടേൺഓവർ പരിധികളും എങ്ങനെ ബാധകമാകുന്നു എന്ന് അപ്പൂപ്പൻ വിശദീകരിക്കുന്നു. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Binu's Workshop, episode 12: Understanding micro enterprise limits and turnover rules with grandfather. Comment your questions, and follow for the next episode!",
 cap_mg="Binu's Workshop, episode 12: Micro limits and rules. Follow cheyyoo!")

