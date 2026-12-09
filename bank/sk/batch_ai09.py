# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('md099', 'kerala_registered', 'B', 'library', 'രണ്ട് വർഷമായി കമ്പനി.\nഗ്രാന്റിന് പോയാലോ?', [('A', 'wide', 'അനൂപേ, രണ്ട് വർഷമായ കമ്പനിക്ക് ഗ്രാന്റ് ചോദിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ ഗ്രാന്റും കിട്ടുമോ?'), ('A', 'A', 'ഡി.പി.ഐ.ഐ.ടി അംഗീകാരം നിർബന്ധമാണ്.'), ('V', 'wide', 'എം.സി.എ ആക്ടീവ് സ്റ്റാറ്റസും വേണം.')],
 'ശരിയായ സ്റ്റാറ്റസ്\nവളരെ പ്രധാനം.', topics.CTAS['sk'][1], theme='crm',
 cap_ml='രണ്ട് വർഷം കഴിഞ്ഞ കമ്പനിയാണെങ്കിലും ഗ്രാന്റുകൾ ലഭിക്കാൻ ഡി.പി.ഐ.ഐ.ടി അംഗീകാരവും എം.സി.എ പോർട്ടലിൽ ആക്ടീവ് സ്റ്റാറ്റസും ആവശ്യമാണ്. നിങ്ങളുടെ കമ്പനിയുടെ രേഖകൾ നിലവിൽ എങ്ങനെയാണ്?',
 cap_en='Even for a two-year-old company, DPIIT recognition and MCA active status are needed for grants. Are your company documents up to date?',
 cap_mg='Randu varsham kazhinja company anenkilum grantukal labhikkan DPIIT angikaravum MCA portalil active statusum avashyamanu. Ningalude companyude rekhakal nilavil enganeyanu?')

duo('md100', 'returnee', 'B', 'rooftop', 'ഗൾഫിൽ നിന്ന് വന്നു.\nഗ്രാന്റല്ല ലോൺ?', [('A', 'wide', 'ശ്യാമേ, ഗൾഫ് പണം കൊണ്ട് സ്റ്റാർട്ടപ്പ്.'), ('V', 'V', 'ആര്യേ, ഗവൺമെന്റ് ഗ്രാന്റ് കിട്ടുമോ?'), ('A', 'A', 'സീഡ് ഫണ്ട് ഗ്രാന്റ് അല്ല ലോൺ ആണ്.'), ('V', 'wide', 'അത് തിരിച്ചടക്കേണ്ടതാണ്.')],
 'ലോൺ തിരിച്ചടവ്\nഓർക്കുക.', topics.CTAS['sk'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് മിഷന്റെ സീഡ് ഫണ്ട് ഗ്രാന്റ് അല്ല, മറിച്ച് തിരിച്ചടക്കേണ്ട സോഫ്റ്റ് ലോൺ ആണ്. ഗൾഫിൽ നിന്ന് മടങ്ങി വന്നവർ ഇത് കൃത്യമായി മനസ്സിലാക്കണം. ഇതുപോലുള്ള ധനസഹായങ്ങളെക്കുറിച്ച് നിങ്ങൾ അന്വേഷിച്ചിട്ടുണ്ടോ?',
 cap_en='The seed fund from the startup mission is a soft loan, not a grant. Returnees need to keep this in mind. Have you explored such funding options yet?',
 cap_mg='Startup missionte seed fund grant alla, marichu thirichadakenda soft loan anu. Gulfil ninnu madangi vannavar ithu kruthyamayi manasilakkanam. Ithupolaula dhanasahayangaleക്കുറിച്ച് ningal anveshichittundo?')

duo('md101', 'women_founder', 'B', 'home', 'വീട്ടിലിരുന്ന് സംരംഭം.\nആനുകൂല്യങ്ങൾ കിട്ടുമോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്നൊരു ഫുഡ് ബ്രാൻഡ്.'), ('V', 'V', 'സ്നേഹേ, ഇൻക്യുബേഷൻ കിട്ടുമോ?'), ('A', 'A', 'പോർട്ടലിൽ രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'എങ്കിൽ പദ്ധതികളിൽ ചേരാം.')],
 'രജിസ്ട്രേഷൻ\nആദ്യം.', topics.CTAS['sk'][0], theme='crm',
 cap_ml='വീട്ടിൽ നിന്ന് സംരംഭം നടത്തുന്ന സ്ത്രീകൾക്കും ഇൻക്യുബേഷനും മറ്റ് സഹായങ്ങൾക്കും അപേക്ഷിക്കാം. അതിനായി ആദ്യം ഔദ്യോഗിക പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്യണം. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാരിൽ ആർക്കെങ്കിലും അയച്ചു കൊടുക്കാമോ?',
 cap_en='Women starting ventures from home can also apply for incubation and support. You need to register on the portal first. Send this to a friend who is starting a home business.',
 cap_mg='Veetil ninnu rambham nadathunna streekalkum incubationum matta sahayangalkum abeshikkam. Athinayi adhyam audyogika portalil register cheyyam. Ee vivaram ningalude kootukaril arkengilum ayachu kodukkamo?')

duo('mt102', 'idea_stage', 'A', 'metro', '3 കാര്യം: ഗ്രാന്റിന്\nശ്രദ്ധിക്കേണ്ടത്.', [('A', 'wide', 'കിരണേ, ഗ്രാന്റ് തുക മുഴുവൻ കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, പകുതി തുക മാത്രമാണോ തരുന്നത്?'), ('A', 'A', 'തുക ഗഡുക്കളായാണ് ലഭിക്കുന്നത്.'), ('V', 'wide', 'മാർജിൻ തുകയും കയ്യിൽ വേണം.')],
 'മാർജിൻ തുക\nകയ്യിൽ കരുതുക.', topics.CTAS['sk'][1], theme='tip',
 cap_ml='ഗ്രാന്റ് തുക ഒറ്റയടിക്ക് ലഭിക്കില്ല, ഗഡുക്കളായാണ് നൽകുക. കൂടാതെ സ്ഥാപകന്റെ സ്വന്തം മാർജിൻ തുകയും ഇതിനായി ആവശ്യമാണ്. ഈ വിവരം ആർക്കെങ്കിലും ഉപകാരപ്പെടുമോ?',
 cap_en='Grant money is paid in tranches, not all at once. Founders also need their own margin money. Send this to a friend who is planning to apply for a grant.',
 cap_mg='Grant thuka ottayadiku labhikkakilla, gadukkalahayan nalkuka. Koodathe sthapanakante swantham margin thukayum ithinayi avashyamanu. Ee vivaram arkengilum upakarappudo?')

duo('md103', 'kerala_registered', 'A', 'gym', 'ലാഭം മാത്രമാണോ?\nസാലറി എടുക്കാമോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ഗ്രാന്റ് പണത്തിൽ നിന്ന് ശമ്പളം?'), ('V', 'V', 'റിയാ, തുകയിൽ നിന്ന് സാലറി എടുക്കാമോ?'), ('A', 'A', 'ഗ്രാന്റ് തുകയിൽ നിന്ന് ശമ്പളം നൽകാൻ പറ്റില്ല.'), ('V', 'wide', 'വാടകയും അതുപോലെ നൽകാനാവില്ല.')],
 'ഫണ്ട് ഉപയോഗം\nശ്രദ്ധിക്കുക.', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കിട്ടുന്ന ഗ്രാന്റ് തുകയിൽ നിന്ന് സ്ഥാപകൻ സ്വന്തം ശമ്പളമോ വാടകയോ നൽകാൻ പാടില്ല. ഫണ്ട് ഉപയോഗിക്കുന്നതിൽ കർശനമായ നിയമങ്ങളുണ്ട്. ഈ പ്രധാന വിവരം നിങ്ങളുടെ സംരംഭകരായ കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='You cannot pay founder salaries or rent using the grant money. There are strict rules on fund usage. Send this to a friend who is starting a business.',
 cap_mg='Kittunna grant thukayil ninnu sthapanakan swantham salarymo vaadakayo nalkuvan padilla. Fund upayogikkunnil karsanamaya niyamangaluundu. Ee pradhana vivaram ningalude rambhakaraya kootukarkku ayachu kodukku.')

toon('mx15', 'idea_stage', 'B', {'A': 'അഞ്ജലി', 'B': 'അപ്പൂപ്പൻ', 'C': 'കിരൺ'}, 'ഗ്രാന്റിനായി സ്വന്തം പണവും\nകൈവശം വേണോ?', [('A', 'അപ്പൂപ്പേ, ഗ്രാന്റ് കിട്ടിയാൽ പിന്നെ സ്വന്തം പണം മുടക്കേണ്ടി വരുമോ?'), ('B', 'അനഘേ, KSUM ഗ്രാന്റുകൾക്ക് ഫൗണ്ടറുടെ സ്വന്തം മാർജിൻ പണം ആവശ്യമാണ്.'), ('A', 'അതെത്ര ശതമാനം വരെയാണ് വരുന്നത്?'), ('B', 'ഐഡിയ ഗ്രാന്റിന് കുറഞ്ഞത് പത്ത് ശതമാനവും സ്കെയിൽ-അപ്പിന് അമ്പതു ശതമാനവും വേണം.')],
 {'title': 'മാർജിൻ തുക', 'rows': [('ഐഡിയ ഗ്രാന്റ്', 'പത്തു ശതമാനം സ്വന്തം പണം'), ('സ്കെയിൽ-അപ്പ്', 'അമ്പതു ശതമാനം വരെ'), ('ഉദ്ദേശ്യം', 'സ്വന്തം ഫണ്ട് ഉറപ്പാക്കാൻ')], 'total': ('ആവശ്യം', 'മാർജിൻ മണി')},
 ['KSUM ഗ്രാന്റുകൾക്ക് ഫൗണ്ടറുടെ സ്വന്തം മാർജിൻ പണം വേണം.', 'ഐഡിയ ഗ്രാന്റിന് പത്തു ശതമാനവും സ്കെയിൽ-അപ്പിന് അമ്പതു ശതമാനവുമാണ്.'],
 'സ്വന്തം മാർജിൻ ഫണ്ട് കരുതിയാൽ\nഗ്രാന്റ് നടപടികൾ എളുപ്പമാകും.', topics.CTAS['sk'][0], mentor='B', series='അഞ്ജലിയുടെ ഐഡിയ', ep=15, next='ഗ്രാന്റ് തുക ഉപയോഗിച്ച് ശമ്പളം നൽകാമോ', scene='office', theme='faq',
 cap_ml='അഞ്ജലിയുടെ ഐഡിയ, എപ്പിസോഡ് 15: KSUM ഗ്രാന്റുകൾക്ക് സ്വന്തം മാർജിൻ പണം എത്ര വേണം എന്ന് നോക്കാം. ഫൗണ്ടർമാർ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന വിവരങ്ങൾ. KSUM എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Anjali's Idea, episode 15: Learn about the founder's own margin money requirement for KSUM grants. Essential knowledge for startup founders. Comment KSUM.",
 cap_mg='Anjaliyude Idea, episode 15: KSUM grantsinu swantham margin panam ethra venam ennu nokkam. Founders ariyirikkenda vivarangal. Comment KSUM.')

