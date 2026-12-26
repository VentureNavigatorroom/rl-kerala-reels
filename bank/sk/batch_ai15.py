# sk: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('md130', 'kerala_registered', 'B', 'office', 'KSUM യൂണിക്ക് ഐഡി\nഎന്തിനാണ്?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സ്റ്റാർട്ടപ്പിന് KSUM യൂണിക്ക് ഐഡി എന്തിനാണ് എടുക്കുന്നത്?'), ('V', 'V', 'നേഹ, കേരള സ്റ്റാർട്ടപ്പ് മിഷന്റെ സ്കീമുകളും ഗ്രാന്റുകളും കിട്ടാൻ ഇത് വേണം.'), ('A', 'A', 'ഇത് എവിടെ നിന്നാണ് കിട്ടുക?'), ('V', 'wide', 'KSUM സ്റ്റാർട്ടപ്പ് പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്താൽ ഈ ഐഡി കിട്ടും.')],
 'സർക്കാർ ആനുകൂല്യങ്ങൾക്ക്\nഈ ഐഡി വേണം', topics.CTAS['sk'][0], theme='crm',
 cap_ml='കേരളത്തിലെ സ്റ്റാർട്ടപ്പുകൾക്ക് സർക്കാർ നൽകുന്ന ഗ്രാന്റുകളും ഇൻക്യുബേഷൻ സൗകര്യങ്ങളും ലഭിക്കാൻ യൂണിക്ക് ഐഡി നിർബന്ധമാണ്. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ? KSUM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='The KSUM Unique ID is the primary identity for startups in Kerala to access government schemes and grants. Want to know more about it? Comment KSUM.',
 cap_mg='Keralathile startupukalkku sarkkar nalkunna grantukalum incubation saukaryangalum labhikkan Unique ID nirbandham aanu. Ithinekkurichu kooduthal ariyano? KSUM ennu comment cheyyoo.')

duo('md131', 'returnee', 'A', 'home', 'PMEGP ലോൺ\nഇപ്പോൾ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ PMEGP വഴി ഇപ്പോൾ അപേക്ഷിക്കാമോ?'), ('V', 'V', 'സ്നേഹേ, ഇല്ല, പുതിയ അപേക്ഷകൾ സ്വീകരിക്കുന്നത് ഇപ്പോൾ നിർത്തി വെച്ചിരിക്കുകയാണ്.'), ('A', 'A', 'അയ്യോ, അപ്പോൾ ഇനി എന്താണ് ചെയ്യുക?'), ('V', 'wide', 'പദ്ധതി പുതുക്കുന്നത് വരെ കാത്തിരിക്കണം, അതുവരെ പ്രോജക്ട് റിപ്പോർട്ട് തയ്യാറാക്കാം.')],
 'പദ്ധതി നിർത്തിയിട്ടില്ല\nതാൽക്കാലികമായി മാറ്റി വെച്ചു', topics.CTAS['sk'][1], theme='new',
 cap_ml='പുതിയ PMEGP അപേക്ഷകൾ ഇപ്പോൾ സ്വീകരിക്കുന്നില്ല. പദ്ധതിയുടെ പുതിയ മാർഗ്ഗനിർദ്ദേശങ്ങൾ വരുന്നത് വരെ കാത്തിരിക്കണം. അതുവരെ മുദ്ര ലോണുകളെക്കുറിച്ച് ബാങ്കിൽ ചോദിക്കാവുന്നതാണ്. ഗൾഫിൽ നിന്ന് വരുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Fresh applications for PMEGP are currently paused while waiting for revised guidelines. In the meantime, you can inquire about Mudra loans. Send this to your friend coming back from the Gulf.',
 cap_mg='Puthiya PMEGP apekshakal ippol sweekarikkunnilla. Padthathiyude puthiya guidelines varunnathu vare kathirikkanam. Athuvare Mudra loanukale kurichu bankil chodikkavunnathaanu. Gulf-il ninnu varunna ningalude koottukaranu ithu ayachu kodukkoo.')

duo('md132', 'kerala_registered', 'A', 'rooftop', 'KSUM ഗ്രാന്റിന്\nDPIIT നിർബന്ധമാണോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ LLP-ക്ക് ഗ്രാന്റ് കിട്ടാൻ DPIIT സർട്ടിഫിക്കറ്റ് വേണോ?'), ('V', 'V', 'ആര്യേ, അതെ, മിക്കവാറും ഗ്രാന്റുകൾക്ക് DPIIT അംഗീകാരം നിർബന്ധമാണ്.'), ('A', 'A', 'പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്ക് മാത്രമേ ഇത് കിട്ടൂ എന്നുണ്ടോ?'), ('V', 'wide', 'ഇല്ല, LLP കൾക്കും DPIIT അംഗീകാരം എടുക്കാൻ സാധിക്കും.')],
 'DPIIT സർട്ടിഫിക്കറ്റ്\nനിർബന്ധമാണ്', topics.CTAS['sk'][1], theme='faq',
 cap_ml='KSUM ഗ്രാന്റുകൾക്കും സീഡ് ഫണ്ടിനും അപേക്ഷിക്കാൻ നിങ്ങളുടെ സ്ഥാപനത്തിന് DPIIT അംഗീകാരം ഉണ്ടായിരിക്കണം. ഇത് പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനികൾക്കും LLP കൾക്കും ലഭിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='DPIIT recognition is mandatory for most KSUM grants and seed funds. Both Private Limited companies and LLPs can apply for it. What doubts do you have about this? Comment below.',
 cap_mg='KSUM grantukalkkum seed fundinum apekshikkan ningalude sthapanathinu DPIIT angeekaram undayirikkanam. Ithu Private Limited companykalkkum LLPkalkkum labhikkum. Ningalkku ithil enthu samshayam aanu? Comment cheyyoo.')

duo('md133', 'campus', 'A', 'classroom', 'സീഡ് ഫണ്ട്\nതിരിച്ചു കൊടുക്കണോ?', [('A', 'wide', 'ആദർശേ, KSUM സീഡ് ഫണ്ട് കിട്ടിയാൽ അത് ഗ്രാന്റ് പോലെയാണോ?'), ('V', 'V', 'നിമ്മീ, അല്ല, സീഡ് ഫണ്ട് ഒരു ലോൺ ആണ്, അത് തിരിച്ചു നൽകണം.'), ('A', 'A', 'അപ്പോൾ ഗ്രാന്റും സീഡ് ഫണ്ടും തമ്മിലുള്ള വ്യത്യാസം ഇതാണോ?'), ('V', 'wide', 'അതെ, ഗ്രാന്റ് തിരിച്ചു നൽകേണ്ടതില്ല, പക്ഷേ സീഡ് ഫണ്ട് ഒരു ലോൺ ആണ്.')],
 'സീഡ് ഫണ്ട്\nഒരു ലോൺ ആണ്', topics.CTAS['sk'][0], theme='new',
 cap_ml='KSUM നൽകുന്ന സീഡ് ഫണ്ട് ഒരു സോഫ്റ്റ് ലോൺ ആണ്, അത് ഗ്രാന്റ് അല്ല. അത് നിശ്ചിത കാലയളവിനുള്ളിൽ തിരിച്ചു നൽകേണ്ടതാണ്. പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='KSUM Seed Fund is a soft loan, not a grant, and it must be repaid. Send this to your friend who is starting a new business.',
 cap_mg='KSUM nalkunna Seed Fund oru soft loan aanu, athu grant alla. Athu nishchitha kalayalavinullil thirichu nalkendathaanu. Puthiya business thudangunna ningalude koottukaranu ithu ayachu kodukkoo.')

duo('mt134', 'idea_stage', 'B', 'beach', '3 കാര്യം:\nഗ്രാന്റിന് മുൻപ് അറിയാൻ', [('A', 'wide', 'നിഖിലേ, KSUM ഗ്രാന്റിന് അപേക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ദിവ്യേ, ആദ്യം യൂണിക്ക് ഐഡി വേണം, പിന്നെ ഫൗണ്ടറുടെ വിഹിതം കയ്യിൽ കരുതണം.'), ('A', 'A', 'മറ്റെന്തെങ്കിലും പ്രത്യേകത ഉണ്ടോ?'), ('V', 'wide', 'പണം ഗഡുക്കളായി മാത്രമേ ലഭിക്കൂ എന്ന് ഓർക്കണം.')],
 'വിഹിതം കയ്യിൽ\nകരുതണം', topics.CTAS['sk'][1], theme='tip',
 cap_ml='KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾക്ക് അപേക്ഷിക്കുമ്പോൾ 10% മുതൽ 50% വരെ ഫൗണ്ടറുടെ വിഹിതം ആവശ്യമാണ്. ഇത് മുഴുവനായി ഒരുമിച്ച് കിട്ടില്ല. ഗ്രാന്റിനെക്കുറിച്ച് കൂടുതൽ അറിയാൻ GRANT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="When applying for KSUM innovation grants, a founder's margin of 10% to 50% is required. The funds are released in tranches. Comment GRANT to learn more.",
 cap_mg='KSUM innovation grantukalkku apekshikkumpol 10% muthal 50% vare founder-ude vihitham aavashyam aanu. Ithu muzhuvanayi orumichu kittilla. Grantinekurichu kooduthal ariyan GRANT ennu comment cheyyoo.')

toon('mx19', 'idea_stage', 'B', {'A': 'അഞ്ജലി', 'B': 'അപ്പൂപ്പൻ', 'C': 'കിരൺ'}, 'ഗ്രാന്റ് കിട്ടിയാൽ\nസ്വന്തം പണം കൂടി\nചെലവാക്കണോ?', [('C', 'അപ്പൂപ്പൻ പറഞ്ഞത് പോലെ ഗ്രാന്റ് കിട്ടിയാൽ പിന്നെ ബിസിനസ് നടത്താൻ നമ്മുടെ പണം ഒട്ടും വേണ്ടല്ലോ?'), ('B', 'അല്ല കിരണേ, KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾക്ക് ഫൗണ്ടറുടെ മാർജിൻ മണി കൂടി ചെലവാക്കേണ്ടി വരും.'), ('A', 'അതെങ്ങനെയാണ് അപ്പൂപ്പൻ? ഗ്രാന്റ് കിട്ടിയാലും നമ്മൾ പണം മുടക്കണമെന്നോ?'), ('B', 'അതെ, ഐഡിയ ഗ്രാന്റിന് പത്ത് ശതമാനം മുതൽ സ്കെയിൽ-അപ്പ് ഗ്രാന്റിന് അമ്പത് ശതമാനം വരെ മാർജിൻ മണി വേണം.')],
 {'title': 'ഗ്രാന്റ് മാർജിൻ മണി', 'rows': [('ഐഡിയ ഗ്രാന്റ്', 'പത്ത് ശതമാനം മാർജിൻ'), ('സ്കെയിൽ-അപ്പ്', 'അമ്പത് ശതമാനം വരെ'), ('വിതരണം', 'ഗഡുക്കളായി മാത്രം')], 'total': ('ആവശ്യം', 'സ്വന്തം വിഹിതം')},
 ['KSUM ഇന്നൊവേഷൻ ഗ്രാന്റുകൾക്ക് ഫൗണ്ടറുടെ മാർജിൻ മണി ആവശ്യമാണ്.', 'ഗ്രാന്റ് തുക ഗഡുക്കളായാണ് അനുവദിക്കുന്നത്.'],
 'ഗ്രാന്റ് ലഭിച്ചാലും മാർജിൻ മണി\nആവശ്യമാണ്. കൃത്യമായ പ്ലാനിംഗ്\nഇതിന് അത്യാവശ്യമാണ്.', topics.CTAS['sk'][1], mentor='B', series='അഞ്ജലിയുടെ ഐഡിയ', ep=19, next='ഗ്രാന്റ് തുക ഉപയോഗിച്ച് ശമ്പളം കൊടുക്കാൻ പറ്റുമോ?', scene='office', theme='new',
 cap_ml='അഞ്ജലിയുടെ ഐഡിയ, എപ്പിസോഡ് 19: ഗ്രാന്റ് കിട്ടിയാൽ ബാക്കി പണം സ്വന്തം കൈയിൽ നിന്നും കണ്ടെത്തേണ്ടി വരും. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. കൂടുതൽ ടിപ്സിനായി ഫോളോ ചെയ്യൂ!',
 cap_en='Anjaliude Idea, episode 19: Even if you get a grant, you need to provide the margin money. What doubts do you have about this? Comment below, we will make reels for good questions. Follow for more tips!',
 cap_mg='Anjaliude Idea, episode 19: Grant kittiyealum margin money swantham kayyil ninnum kandethendi varum. Ningalk ithil enthu samshayam aanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum. Follow for more!')

