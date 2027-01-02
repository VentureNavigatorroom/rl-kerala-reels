# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('jsd078', 'employer_fix', 'B', 'office', 'ഇന്റേൺസിനു ശമ്പളം കൊടുക്കണമോ?', [('A', 'wide', 'രാഹുലേ, സൗജന്യമായി ജോലി ചെയ്യാൻ ആളുകൾ വരുന്നുണ്ട്.'), ('V', 'V', 'നേഹ, ഇന്റേൺസിനു സ്റ്റൈപ്പൻഡ് നിർബന്ധമാണോ?'), ('A', 'A', 'നിയമപ്രകാരം ജോലി ചെയ്യുന്ന ആർക്കും പ്രതിഫലം വേണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഇന്റേൺ നിയമങ്ങൾ\nശ്രദ്ധിക്കുക', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ഇന്റേൺസിനെ എടുക്കുമ്പോൾ ശമ്പളം കൊടുക്കേണ്ട നിയമങ്ങൾ അറിയാമോ? സംശയങ്ങൾക്ക് ബന്ധപ്പെടൂ.',
 cap_en='Do you need to pay interns? Know the rules before hiring.',
 cap_mg='Interns-നു stipends കൊടുക്കേണ്ട നിയമങ്ങൾ അറിയാമോ? Call cheyyoo.')

duo('jsd081', 'fresher_offer', 'A', 'metro', 'അപ്പോയിന്റ്മെന്റ് ലെറ്റർ തന്നില്ലേ?', [('A', 'wide', 'കിരണേ, ജോലിയിൽ കയറി മാസങ്ങൾ കഴിഞ്ഞു, കത്തു തന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, കത്ത് ഇല്ലാതെ ജോലി ചെയ്യുന്നത് സുരക്ഷിതമാണോ?'), ('A', 'A', 'ഓരോ ജീവനക്കാരനും നിയമപ്രകാരം അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'നിയമപരമായ കത്ത്\nഉറപ്പാക്കുക', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകാത്ത സ്ഥാപനങ്ങളിൽ ജോലി ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en="Send this to a friend who hasn't received an appointment letter yet.",
 cap_mg='Appointment letter kittatha friend-nu ithu send cheyyoo.')

duo('jsd082', 'employer_fix', 'B', 'home', 'പ്രൊബേഷൻ കാലയളവിലെ പിരിച്ചുവിടൽ', [('A', 'wide', 'അരുണേ, പെട്ടെന്ന് ഒരു ദിവസം ജോലിയിൽ നിന്ന് മാറ്റി.'), ('V', 'V', 'സ്നേഹേ, പ്രൊബേഷൻ സമയത്ത് നോട്ടീസ് വേണോ?'), ('A', 'A', 'വ്യവസ്ഥകൾ കൃത്യമായി കരാറിൽ പറഞ്ഞിരിക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വ്യവസ്ഥകൾ\nപാലിക്കുക', topics.CTAS['jobsafe'][0], theme='new',
 cap_ml='പ്രൊബേഷൻ പിരിച്ചുവിടൽ നിയമങ്ങൾ എന്തൊക്കെയാണ്? സംശയങ്ങൾക്ക് ബന്ധപ്പെടൂ.',
 cap_en='Know the rules for termination during the probation period.',
 cap_mg='Probation period termination rules enthaanu? Call cheyyoo.')

desk('jsk004', 'fresher_offer', 'A', 'ഇന്റേൺസിനെ എടുക്കുമ്പോൾ\nശമ്പളം കൊടുക്കണോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ ഇന്റേൺസിനെ എടുക്കുമ്പോൾ ശമ്പളം കൊടുക്കണമെന്ന് നിർബന്ധമുണ്ടോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ നീ നിശ്ചയിക്കുന്ന സ്റ്റൈപെൻഡ് കൃത്യമായി കരാറിൽ പറയണം.'), ('W', 'close', 'അപ്പോൾ വെറുതെ പണി ചെയ്യിപ്പിക്കാൻ കഴിയില്ലേ?'), ('K', 'panel:docs', 'റിയ തന്റെ സ്ഥാപനത്തിൽ ഇന്റേൺഷിപ്പ് കരാർ വെച്ച് കൃത്യമായി സ്റ്റൈപെൻഡ് നൽകി.'), ('K', 'panel:tick', 'തൊഴിൽ നിയമങ്ങൾ അനുസരിച്ച് ഓരോരുത്തർക്കും അപ്പോയിന്റ്മെന്റ് ലെറ്റർ നൽകണം.'), ('W', 'think:laptop', 'ഇത് ചെയ്യാതിരുന്നാൽ ഭാവിയിൽ കേസ് വരുമോ?'), ('K', 'panel:warning', 'ശരിയായ കരാർ ഇല്ലാതിരുന്നാൽ തൊഴിൽ തർക്കങ്ങളും പിഴയും നേരിടേണ്ടി വരാം.'), ('K', 'panel:shield', 'അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ജോലി, സമയം, ശമ്പളം എന്നിവ വ്യക്തമായിരിക്കണം.'), ('W', 'gag:shake', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കേണ്ടതുണ്ടല്ലേ!'), ('K', 'react:laugh', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്, വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.'), ('W', 'close', 'തീർച്ചയായും ഞാൻ ഉടൻ വിളിക്കാം.')],
 'ഇന്റേൺഷിപ്പ് കരാറുകൾ\nകൃത്യമാക്കാം', topics.CTAS['jobsafe'][1], example='റിയ', theme='faq', opener='students',
 cap_ml='ഇന്റേൺസിനെ എടുക്കുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്ററും സ്റ്റൈപെൻഡ് വ്യവസ്ഥകളും നിർബന്ധമാണ്. നിയമങ്ങൾ പാലിച്ചു കൊണ്ട് തർക്കങ്ങൾ ഒഴിവാക്കാം. ഇതിനെപ്പറ്റി കൂടുതൽ അറിയാൻ ബന്ധപ്പെടുക.',
 cap_en='Learn the rules for hiring interns and providing appointment letters to avoid legal disputes. Stay compliant with labor codes.',
 cap_mg='നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.')

