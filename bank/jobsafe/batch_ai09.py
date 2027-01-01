# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd054', 'job_seeker', 'A', 'library', 'ബേസിക് ശമ്പളവും അലവൻസും\nശരിയായി നൽകുന്നത് എങ്ങനെ?', [('A', 'wide', 'അനൂപേ, ശമ്പള ഘടനയിൽ എന്തൊക്കെ വേണം?'), ('V', 'V', 'ഗ്രീഷ്മേ, ബേസിക് ശമ്പളം നിർബന്ധമാണോ?'), ('A', 'A', 'ശരിയായ രീതിയിൽ തുക വിഭജിക്കണം.'), ('V', 'wide', 'ഓഫർ ലെറ്ററിൽ വ്യക്തത ഉണ്ടാകണം.')],
 'ശമ്പള ഘടന അറിയുക\nവ്യക്തത ഉറപ്പാക്കുക', topics.CTAS['jobsafe'][0], theme='faq',
 cap_ml='ശമ്പള ഘടനയിൽ ബേസിക് ശമ്പളത്തിന്റെ പ്രാധാന്യം എന്താണ്. ഈ വീഡിയോ കാണുക.',
 cap_en='What is the importance of basic salary in salary structure. Watch this video.',
 cap_mg='Salary structure-il basic salary-ude pradhanyam enthanu. ee video kaanuka.')

duo('jsd055', 'pf_missing', 'B', 'rooftop', 'പിഎഫ് തുക പിടിച്ചിട്ടും\nപാസ്ബുക്കിൽ വന്നില്ലേ?', [('A', 'wide', 'ശ്യാമേ, ശമ്പളത്തിൽ നിന്ന് പിഎഫ് പിടിച്ചു.'), ('V', 'V', 'ആര്യേ, പക്ഷേ പാസ്ബുക്കിൽ കാണുന്നില്ലേ?'), ('A', 'A', 'ഇപിഎഫ്ഒ പോർട്ടലിൽ പരിശോധിക്കുക.'), ('V', 'wide', 'യൂണിവേഴ്സൽ അക്കൗണ്ട് നൈബർ നോക്കുക.')],
 'പാസ്ബുക്ക് കൃത്യമായി\nപരിശോധിക്കുക വിവരങ്ങൾ\nഅപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['jobsafe'][1], theme='new',
 cap_ml='പിഎഫ് തുക അക്കൗണ്ടിൽ വന്നില്ലെങ്കിൽ എന്തുചെയ്യണം. ഈ വിവരം പങ്കുവെക്കൂ.',
 cap_en='What to do if PF amount is not credited. Share this information.',
 cap_mg='PF thuka account-il vannillenkil enthu cheyyanam. ee vivaram pankuvekku.')

duo('jsd056', 'bond_clause', 'A', 'home', 'ജോലി വിടുമ്പോൾ ട്രെയിനിങ്\nബോണ്ട് തുക മുഴുവൻ നൽകണോ?', [('A', 'wide', 'അരുണേ, ബോണ്ട് കാലാവധി തീരും മുമ്പ് പോയാൽ?'), ('V', 'V', 'സ്നേഹേ, മുഴുകൻ തുകയും നൽകേണ്ടി വരുമോ?'), ('A', 'A', 'യഥാർത്ഥ പരിശീലന ചെലവ് മാത്രം നോക്കുക.'), ('V', 'wide', 'അത് പിഴയായി കണക്കാക്കാൻ കഴിയില്ല.')],
 'യഥാർത്ഥ ചെലവ് പരിശോധിക്കുക\nനിയമപരമായ വശം മനസ്സിലാക്കുക', topics.CTAS['jobsafe'][0], theme='crm',
 cap_ml='ട്രെയിനിങ് ബോണ്ട് സംബന്ധിച്ച നിയമങ്ങൾ അറിയുക. ഈ വിഷയം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Know the rules regarding training bonds. Share this topic with others.',
 cap_mg='Training bond sambanthicha niyamangal ariyu. ee vishayam mattullavarakku ethikkook.')

duo('jsd057', 'employer_fix', 'B', 'metro', 'പ്രൊബേഷൻ കാലയളവിൽ ജീവനക്കാരെ\nപിരിച്ചുവിടുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്?', [('A', 'wide', 'കിരണേ, പ്രൊബേഷൻ സമയത്ത് ജോലി മാറ്റം പെട്ടെന്നായാൽ?'), ('V', 'V', 'അഞ്ജലീ, നോട്ടീസ് കാലയളവ് ബാധകമാണോ?'), ('A', 'A', 'വ്യക്തമായ കാരണങ്ങൾ ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'കരാറിലെ വ്യവസ്ഥകൾ പാലിക്കുക.')],
 'കരാർ വ്യവസ്ഥകൾ പാലിക്കുക\nകൃത്യമായ നോട്ടീസ് നൽകുക', topics.CTAS['jobsafe'][1], theme='faq',
 cap_ml='പ്രൊബേഷൻ കാലയളവിലെ നിയമങ്ങൾ എന്തൊക്കെയാണ്. നിങ്ങളുടെ അഭിപ്രായങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='What are the rules during probation period. Share your opinions.',
 cap_mg='Probation kalayalavile niyamangal enthokkeyanu. ningalude abhiprayangal pankuvekku.')

duo('jst058', 'job_seeker', 'A', 'classroom', '3 കാര്യം: ജോലിക്ക് കയറുമ്പോൾ\nഅപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ\nനോക്കേണ്ടത്', [('A', 'wide', 'ആദർശേ, തസ്തികയും ശമ്പളവും വ്യക്തമായിട്ടുണ്ടോ?'), ('V', 'V', 'നിമ്മീ, ജോലി സമയവും പ്രൊബേഷനും നോക്കുക.'), ('A', 'A', 'നോട്ടീസ് കാലാവധിയും ബോണ്ടും പരിശോധിക്കുക.'), ('V', 'wide', 'എല്ലാ വിവരങ്ങളും എഴുതി വാങ്ങി സൂക്ഷിക്കുക.')],
 'ഓഫർ ലെറ്റർ പരിശോധിക്കുക\nകൃത്യമായ രേഖകൾ സൂക്ഷിക്കുക', topics.CTAS['jobsafe'][0], theme='tip',
 cap_ml='ജോലിക്ക് കയറുമ്പോൾ അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഈ വിവരം മറ്റുള്ളവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Things to check in the appointment letter when joining a job. Send this to others.',
 cap_mg='Jolikku kayarumbol appointment letter-il shraddhenda karyangal. ee vivaram mattullavarkku ayachu kodukku.')

desk('jsk002', 'pf_missing', 'A', 'ശമ്പളത്തിൽ പിടിച്ച,\nപിഎഫ് എത്തിയില്ലേ?', [('W', 'wide', 'ശമ്പളത്തിൽ പിടിച്ച പിഎഫ് തുക പാസ്ബുക്കിൽ വന്നില്ലെങ്കിൽ എന്താകും?'), ('K', 'react:mouth', 'ഉണ്ട്. പക്ഷേ ആദ്യം സ്ഥാപനത്തോട് തന്നെ നേരിട്ട് ചോദിക്കണം.'), ('W', 'close', 'ഉമ തന്റെ ആദ്യ ശമ്പള സ്ലൈഡ് നോക്കി ഈ ആശങ്കയിലാണ്.'), ('K', 'panel:docs', 'യൂണിവേഴ്സൽ അക്കൗണ്ട് നമ്പർ ഉപയോഗിച്ച് ഇപിഎഫ്ഒ പോർട്ടലിൽ പരിശോധിക്കാം.'), ('K', 'panel:phone', 'ഉമാംഗ് ആപ്പ് വഴിയും പിഎഫ് നിക്ഷേപം കൃത്യമായി നടക്കുന്നുണ്ടോ എന്ന് നോക്കാം.'), ('W', 'think:search', 'പണം കൃത്യ സമയത്ത് അടച്ചില്ലെങ്കിൽ എന്ത് സംഭവിക്കുമെന്ന് അവൾ ചിന്തിക്കുന്നു.'), ('K', 'panel:warning', 'സ്ഥാപനം പിഴയും പലിശയും നൽകേണ്ടി വരും.'), ('K', 'panel:notice', 'പരിഹാരം കിട്ടിയില്ലെങ്കിൽ ഇപിഎഫ്ഒയുടെ ഗ്രീവൻസ് പോർട്ടലിൽ പരാതി നൽകാം.'), ('W', 'gag:papers', 'കണക്കുകൾ കണ്ട് അവൾ ആശയക്കുഴപ്പത്തിലാകുന്നു.'), ('K', 'wide', 'കൃത്യമായ രേഖകൾ പരിശോധിച്ചാൽ ഇത്തരം പ്രശ്നങ്ങൾ എളുപ്പത്തിൽ തീർക്കാം.')],
 'പാസ്ബുക്ക് കൃത്യമായി\nപരിശോധിക്കുക.', topics.CTAS['jobsafe'][1], example='ഉമ', theme='faq', opener='bank',
 cap_ml='ശമ്പളത്തിൽ പിടിക്കുന്ന പിഎഫ് തുക എവിടെ എത്തുന്നു എന്ന് പരിശോധിക്കുന്നതിനുള്ള വഴികൾ. ജീവനക്കാരും സ്ഥാപനങ്ങളും അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='How to check PF deductions and deposits using the UAN and EPF portal.',
 cap_mg='Steps to verify employee PF deposits and handle missing contributions.')

