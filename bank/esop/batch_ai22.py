# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('est191', 'key_hire', 'A', 'library', '3 കാര്യം:\nഓപ്ഷൻ നൽകും മുൻപ്\nഇത് അറിയണം.', [('A', 'wide', 'അനൂപേ, നല്ല സ്റ്റാഫിനെ പിടിച്ചു നിർത്താൻ പദ്ധതി വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് നിയമപ്രകാരമുള്ള നടപടികൾ ഉണ്ടോ?'), ('A', 'A', 'സ്പെഷ്യൽ റെസല്യൂഷനും റൂൾ പന്ത്രണ്ടും പാലിക്കണം.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ ഇല്ലാതെ ഒന്നും നൽകരുത്.')],
 'നിയമപരമായ നടപടികൾ പാലിക്കുക;\nരേഖകൾ സൂക്ഷിക്കുക.', topics.CTAS['esop'][1], theme='tip',
 cap_ml='സ്റ്റാഫുകൾക്ക് ഓപ്ഷൻ നൽകും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Important things to know before granting options to key staff members.\nWhat are your thoughts on this?',
 cap_mg='സ്റ്റാഫുകൾക്ക് ഓപ്ഷൻ നൽകും മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?')

duo('esd192', 'esop_employee', 'B', 'rooftop', 'വാട്സാപ്പിൽ പറഞ്ഞ ഓഫർ\nഓപ്ഷൻ ആകുമെന്ന്\nകരുതിയോ?', [('A', 'wide', 'ശ്യാമേ, ബോസ് വാട്സാപ്പിൽ പറഞ്ഞ വാക്ക് വിശ്വസിച്ച് ഇരിക്കുകയാണ്.'), ('V', 'V', 'ആര്യേ, അതുകൊണ്ട് മാത്രം കാര്യം നടക്കുമോ?'), ('A', 'A', 'ഔദ്യോഗിക സ്കീമും എഴുതി നൽകിയ ഗ്രാന്റും വേണം.'), ('V', 'wide', 'വാക്കാലുള്ള വാഗ്ദാനങ്ങൾക്ക് നിയമപരമായ വിലയില്ല.')],
 'വാട്സാപ്പ് വാഗ്ദാനമല്ല;\nലിഖിത രേഖ വേണം.', topics.CTAS['esop'][0], theme='crm',
 cap_ml='ചാറ്റിൽ പറയുന്ന വാഗ്ദാനങ്ങൾക്ക് നിയമപരമായ പിന്തുണ ഉണ്ടാകണമെന്നില്ല. രേഖാമൂലം തന്നെ ലഭിക്കണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Verbal promises on chat do not count as formal grants. Always get things in writing.\nWhat are your thoughts on this?',
 cap_mg='ചാറ്റിൽ പറയുന്ന വാഗ്ദാനങ്ങൾക്ക് നിയമപരമായ പിന്തുണ ഉണ്ടാകണമെന്നില്ല. രേഖാമൂലം തന്നെ ലഭിക്കണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?')

duo('esd193', 'investor_pool', 'A', 'classroom', 'നിക്ഷേപകർ നോക്കുന്ന\nആ പ്രധാന ടേബിൾ\nശ്രദ്ധിച്ചോ?', [('A', 'wide', 'ആദർശേ, പുതിയ പൂൾ ഉണ്ടാക്കുമ്പോൾ ഓഹരി വിഹിതം കുറയാറുണ്ട്.'), ('V', 'V', 'നിമ്മീ, അത് എങ്ങനെ ബാധിക്കും?'), ('A', 'A', 'കമ്പനിയുടെ ക്യാപ് ടേബിളിൽ ഇത് വ്യക്തമായി കാണിക്കും.'), ('V', 'wide', 'നിക്ഷേപകർ ഇത് പരിശോധിച്ചാണ് മുന്നോട്ട് പോകുന്നത്.')],
 'ക്യാപ് ടേബിൾ പരിശോധന;\nശ്രദ്ധയോടെ കൈകാര്യം ചെയ്യുക.', topics.CTAS['esop'][1], theme='new',
 cap_ml='കമ്പനിയിലെ ഓഹരി വിഹിതവും പൂളും നിക്ഷേപകർ പരിശോധിക്കുന്നത് എങ്ങനെയാണെന്ന് അറിയാമോ?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Investors carefully check the cap table and dilution before moving forward.\nWhat are your thoughts on this?',
 cap_mg='കമ്പനിയിലെ ഓഹരി വിഹിതവും പൂളും നിക്ഷേപകർ പരിശോധിക്കുന്നത് എങ്ങനെയാണെന്ന് അറിയാമോ?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?')

duo('esd195', 'key_hire', 'A', 'metro', 'ജോലി മാറി പോയാൽ\nഓപ്ഷൻ കിട്ടുമെന്ന്\nകരുതിയോ?', [('A', 'wide', 'കിരണേ, ഒരു വർഷം തികയും മുൻപ് ജോലി വിട്ടുപോയി.'), ('V', 'V', 'അഞ്ജലീ, ഗ്രാന്റ് ചെയ്ത ഉടനെ കിട്ടുമോ?'), ('A', 'A', 'ഗ്രാന്റും വെസ്റ്റിംഗും തമ്മിൽ കുറഞ്ഞത് ഒരു വർഷമെങ്കിലും വേണം.'), ('V', 'wide', 'കാലപരിധി പൂർത്തിയാകാതെ ഒന്നും ലഭിക്കില്ല.')],
 'കാലയളവ് പൂർത്തിയാവുക;\nനിയമം അറിഞ്ഞിരിക്കുക.', topics.CTAS['esop'][1], theme='crm',
 cap_ml='വെസ്റ്റിംഗ് കാലാവധി പൂർത്തിയാകും മുൻപ് ജോലി വിട്ടുപോയാൽ എന്ത് സംഭവിക്കും?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='What happens to your options if you leave the company before the vesting period ends.\nWhat are your thoughts on this?',
 cap_mg='വെസ്റ്റിംഗ് കാലാവധി പൂർത്തിയാകും മുൻപ് ജോലി വിട്ടുപോയാൽ എന്ത് സംഭവിക്കും?\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?')

toon('esx12', 'esop_employee', 'B', {'A': 'ഫർഹാന', 'B': 'ഉമ്മൂമ്മ'}, 'ESOP നൽകുമ്പോൾ\nവരുത്തുന്ന തെറ്റുകൾ', [('A', 'ഉമ്മൂമ്മേ, ഓപ്ഷനെ ഷെയർ ആയി കരുതിയാൽ പ്രശ്നമുണ്ടോ?'), ('B', 'അനഘേ, ഓപ്ഷൻ എന്നത് വാങ്ങാനുള്ള അവകാശമാണ്, ഷെയർ അല്ല.'), ('A', 'മറ്റെന്തൊക്കെ തെറ്റുകൾ വരാം?'), ('B', 'ഐ.എം.ബി സർട്ടിഫിക്കറ്റ് ഇല്ലാതെ നികുതി നീട്ടാമെന്ന് കരുതുന്നതും തെറ്റാണ്.')],
 {'title': 'ശ്രദ്ധിക്കേണ്ട തെറ്റുകൾ', 'rows': [('ഓപ്ഷൻ', 'ഷെയർ അല്ല'), ('നികുതി ഇളവ്', 'ഐ.എം.ബി സർട്ടിഫിക്കറ്റ് വേണം'), ('പൂൾ', 'ക്യാപ് ടേബിൾ പരിശോധിക്കുക')], 'total': ('തെറ്റുകൾ', 'ഒഴിവാക്കുക')},
 ['ഓപ്ഷനെ ഷെയർ ആയി തെറ്റിദ്ധരിക്കരുത്.', 'DPIIT മാത്രം പോരാ, നികുതി നീട്ടാൻ IMB സർട്ടിഫിക്കറ്റ് വേണം.'],
 'തെറ്റുകൾ ഒഴിവാക്കി മുന്നോട്ട്\nപോവുക. നിയമങ്ങൾ കൃത്യമായി\nമനസ്സിലാക്കുക.', topics.CTAS['esop'][1], mentor='B', series='ഫർഹാനയുടെ ESOP കഥ', ep=12, next='അടുത്ത അറിവുകളുമായി നമ്മൾ വീണ്ടും വരും.', scene='home', theme='faq',
 cap_ml='ഫർഹാനയുടെ ESOP കഥ, എപ്പിസോഡ് 12: ESOP നൽകുമ്പോൾ സാധാരണ വരുത്തുന്ന തെറ്റുകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ഓപ്ഷനെ ഷെയർ ആയി കാണരുത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Farhana's ESOP story, episode 12: Let's see the common mistakes made while giving ESOPs. Don't treat options as shares. What is your doubt on this? Comment below, and we will reel for good questions. Follow so you don't miss the next episode.",
 cap_mg='Farhanayude ESOP katha, episode 12: ESOP nalkumbol varuthunna thettukal enthennu nokkam. Optionne share ayi kanaruthu. Ningalkku ithil enthu samshayamanu? Comment cheyoo, nalla chodyangalkku njangal reel cheyyum. Adutha episode nashtappedadirikkan follow cheyoo.')

