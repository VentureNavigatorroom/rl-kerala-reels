# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('md129', 'kerala_registered', 'B', 'office', 'കമ്പനി രജിസ്ട്രേഷൻ കഴിഞ്ഞു ഇനി\nഗ്രാന്റ്?', [('A', 'wide', 'രാഹുലേ, രജിസ്ട്രേഷൻ കഴിഞ്ഞ ഉടൻ ഗ്രാന്റിന് അപേക്ഷിക്കാൻ നോക്കുന്നു.'), ('V', 'V', 'നേഹ, അതിന് എന്തൊക്കെയാണ് പ്രധാനപ്പെട്ട കാര്യങ്ങൾ?'), ('A', 'A', 'MCA പോർട്ടലിൽ കമ്പനി ആക്ടീവ് സ്റ്റാറ്റസ് ആയിരിക്കണം.'), ('V', 'wide', 'ഡിപിഐഐടി അംഗീകാരവും ഇതിനായി നിർബന്ധമാണ്.')],
 'കൃത്യമായ സ്റ്റാറ്റസ്\nഗ്രാന്റുകൾ നേടാം', topics.CTAS['sk'][0], theme='crm',
 cap_ml='കമ്പനി രജിസ്ട്രേഷന് ശേഷം ഗ്രാന്റുകൾക്കായി അപേക്ഷിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട ചില പ്രധാന കാര്യങ്ങൾ.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Important things to check before applying for startup grants after company registration in Kerala.\nComment your questions below, and we will make a reel for the best ones.',
 cap_mg='Company registration kazhinju grantinu abhyarthikkumbol ariyendathu.\nNingalude samshayam comment cheyyoo.')

duo('md130', 'returnee', 'A', 'rooftop', 'നാട്ടിൽ വരുമ്പോൾ സ്റ്റാർട്ടപ്പ്\nതുടങ്ങാൻ', [('A', 'wide', 'ശ്യാമേ, ഗൾഫിൽ നിന്നും മടങ്ങി വന്ന് ഇവിടെ ബിസിനസ് തുടങ്ങണം.'), ('V', 'V', 'ആര്യേ, ഇതിനുള്ള സഹായങ്ങൾ എവിടെ നിന്ന് ലഭിക്കും?'), ('A', 'A', 'കേരള സ്റ്റാർട്ടപ്പ് മിഷന്റെ വിവിധ പദ്ധതികൾ നോക്കാം.'), ('V', 'wide', 'ആശയങ്ങൾക്കനുസരിച്ച് പലതരം ഗ്രാന്റുകൾ ലഭ്യമാണ്.')],
 'ശരിയായ വഴി തിരഞ്ഞെടുക്കുക\nനാട്ടിൽ സംരംഭം തുടങ്ങാം', topics.CTAS['sk'][0], theme='new',
 cap_ml='ഗൾഫിൽ നിന്നും മടങ്ങി വന്ന് കേരളത്തിൽ സ്റ്റാർട്ടപ്പ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്നവർ അറിഞ്ഞിരിക്കേണ്ട കാര്യങ്ങൾ.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Key steps for returnees planning to start a new venture in Kerala with startup support.\nComment your questions below, and we will make a reel for the best ones.',
 cap_mg='Gulf-il ninnu vanthu startup thudangubol ariyendathu.\nNingalude samshayam comment cheyyoo.')

duo('md131', 'idea_stage', 'B', 'metro', 'ഐഡിയ ഗ്രാന്റും അക്കൗണ്ടിലെ പണവും', [('A', 'wide', 'കിരണേ, ഗ്രാന്റ് അനുവദിച്ചു എന്ന് കത്ത് കിട്ടിയ ഉടൻ പണം കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇത് ഒറ്റയടിക്ക് അക്കൗണ്ടിൽ എത്തുമോ?'), ('A', 'A', 'ഇത് ഗഡുക്കളായാണ് അക്കൗണ്ടിലേക്ക് നൽകുന്നത്.'), ('V', 'wide', 'ഇന്റർമിഡേറ്റ് റിപ്പോർട്ട് നൽകിയ ശേഷം ബാക്കി തുക കിട്ടും.')],
 'രേഖകൾ കൃത്യമാക്കുക\nതുക ഘട്ടമായി നേടാം', topics.CTAS['sk'][0], theme='crm',
 cap_ml='ഐഡിയ ഗ്രാന്റ് തുക അക്കൗണ്ടിൽ എത്തുന്നതിന്റെ ഘട്ടങ്ങളെക്കുറിച്ചുള്ള വിശദാംശങ്ങൾ അറിയാം.\nഗ്രാന്റുകൾക്കായി ശ്രമിക്കുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ',
 cap_en='Understand how startup grant amounts are disbursed in tranches after approval.\nShare this video with a friend who is planning to apply for startup grants.',
 cap_mg='Idea grant thuka ethunna kramam.\nGrantinu sramikkunna koottukaranu ee reel ayachukodukku')

duo('md132', 'kerala_registered', 'B', 'hospital', 'പിഎംഇജിപി പുതിയ അപേക്ഷകൾ', [('A', 'wide', 'ജോസഫേ, ഇപ്പോൾ പിഎംഇജിപി വഴി പുതിയ അപേക്ഷ നൽകാൻ പറ്റുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, ഈ പോർട്ടൽ ഇപ്പോൾ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുകയാണ്.'), ('A', 'A', 'പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നതുവരെ കാത്തിരിക്കേണ്ടി വരും.'), ('V', 'wide', 'ഇക്കാലത്ത് പ്രൊജക്റ്റ് റിപ്പോർട്ട് തയ്യാറാക്കി വെക്കുക.')],
 'തയ്യാറെടുപ്പുകൾ നടത്തുക\nപദ്ധതികൾ തയ്യാറാക്കുക', topics.CTAS['sk'][0], theme='new',
 cap_ml='പിഎംഇജിപി പുതിയ അപേക്ഷകൾ നൽകുന്നതുമായി ബന്ധപ്പെട്ട നിലവിലെ ഔദ്യോഗിക വിവരങ്ങൾ അറിഞ്ഞിരിക്കുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും',
 cap_en='Current status of fresh applications under the PMEGP scheme and what applicants should do now.\nComment your questions below, and we will make a reel for the best ones.',
 cap_mg='PMEGP puthiya abhyarthanakalude nilavile sthiti.\nNingalude samshayam comment cheyyoo.')

