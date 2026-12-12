# fssai: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd103', 'cloud_kitchen', 'B', 'metro', 'രണ്ട് കിച്ചൺ\nഒരു ലൈസൻസ് മതിയോ?', [('A', 'wide', 'കിരണേ, എന്റെ ക്ലൗഡ് കിച്ചണിന് ഒരു ലൈസൻസ് ഉണ്ട്, പുതിയ ബ്രാഞ്ചിന് അത് മതിയോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, ഓരോ ലൊക്കേഷനും പ്രത്യേകം ലൈസൻസ് അല്ലെങ്കിൽ രജിസ്ട്രേഷൻ വേണം.'), ('A', 'A', 'അപ്പോൾ രണ്ട് സ്ഥലത്തും ഒരേ നമ്പർ ഉപയോഗിക്കാൻ പറ്റില്ലേ?'), ('V', 'wide', 'പറ്റില്ല, ഓരോ അഡ്രസ്സിലും പ്രത്യേകം നമ്പർ ഡിസ്പ്ലേ ചെയ്തിരിക്കണം.')],
 'ഓരോ യൂണിറ്റിനും\nപ്രത്യേകം FSSAI', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ക്ലൗഡ് കിച്ചൺ തുടങ്ങുന്നവർ ശ്രദ്ധിക്കാൻ. ഓരോ ബ്രാഞ്ചിനും പ്രത്യേകം FSSAI നമ്പർ നിർബന്ധമാണ്. നിങ്ങളുടെ രണ്ടാമത്തെ യൂണിറ്റിന് ലൈസൻസ് ഉണ്ടോ?',
 cap_en='Cloud kitchen owners take note. A separate FSSAI number is mandatory for every branch. Does your second unit have a license?',
 cap_mg='Cloud kitchen thudangunnavar sradhikkan. Oro branchnum prathyekam FSSAI number nirbandhamanu. Ningalude randamathe unitinu licence undo?')

duo('fsd105', 'cafe_owner', 'A', 'rooftop', 'ഹോട്ടലിലെ വെള്ളം\nടെസ്റ്റ് ചെയ്യണോ?', [('A', 'wide', 'ശ്യാമേ, കഫേയിലെ വെള്ളം എല്ലാ വർഷവും ലാബിൽ ടെസ്റ്റ് ചെയ്യേണ്ടതുണ്ടോ?'), ('V', 'V', 'ആര്യേ, സ്വകാര്യ സ്രോതസ്സിൽ നിന്നുള്ള വെള്ളമാണെങ്കിൽ ഒരു വർഷത്തിനുള്ളിലെ റിപ്പോർട്ട് വേണം.'), ('A', 'A', 'മുനിസിപ്പൽ കണക്ഷൻ ആണെങ്കിലും ഈ റിപ്പോർട്ട് വേണോ?'), ('V', 'wide', 'വേണ്ട, മുനിസിപ്പൽ വാട്ടർ ബില്ലുകൾ കൃത്യമായി സൂക്ഷിച്ചാൽ മതിയാകും.')],
 'വെള്ളത്തിന്റെ ഗുണനിലവാരം\nരേഖകൾ കൃത്യമാക്കൂ', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഭക്ഷണം പാകം ചെയ്യാൻ ഉപയോഗിക്കുന്ന വെള്ളത്തിന് കൃത്യമായ പരിശോധന ആവശ്യമാണ്. സ്വകാര്യ സപ്ലൈ ആണെങ്കിൽ റിപ്പോർട്ട് കയ്യിലുണ്ടോ?',
 cap_en='Water used for cooking needs proper testing. Do you have the report if it is a private supply?',
 cap_mg='Bakshanam paakam cheyyaan upayogikkunna vellathinu krithyamaaya parishodhana avashyamanu. Private supply aanengil report kayyilundo?')

toon('fsy20', 'home_baker', 'B', {'A': 'സുമ', 'B': 'അമ്മൂമ്മ', 'C': 'ജിഷ'}, 'അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ\nഎങ്ങനെ ലേബലിൽ കാണിക്കും?', [('A', 'അമ്മൂമ്മേ, എന്റെ കേക്കിലെ നട്\u200cസ് അലർജി ഉള്ളവർക്ക് എങ്ങനെ മനസ്സിലാകും?'), ('B', 'സുമേ, ഇത്തരം ചേരുവകൾ കണ്ടെയ്ൻസ് എന്ന് പ്രത്യേകം ലേബലിൽ എഴുതണം.'), ('C', 'അമ്മൂമ്മേ, ചേരുവകളുടെ കൂടെ മാത്രം അത് കാണിച്ചാൽ പോരേ?'), ('B', 'പോരാ, അലർജി ഉണ്ടാക്കുന്നവ പ്രത്യേകം തിരിച്ചറിയാൻ പാകത്തിൽ തന്നെ നൽകണം.')],
 {'title': 'ഭക്ഷണ ലേബലിലെ അലർജി വിവരങ്ങൾ', 'rows': [('പ്രത്യേക സൂചന', 'കണ്ടെയ്ൻസ് (Contains) എന്ന് നൽകണം'), ('ക്രമം', 'ഭാരത്തിന് അനുസരിച്ച് കുറഞ്ഞ ക്രമത്തിൽ'), ('മറ്റ് വിവരങ്ങൾ', 'വെജ് അല്ലെങ്കിൽ നോൺ വെജ് ചിഹ്നം')], 'total': ('നിബന്ധന', 'ലേബലിൽ കൃത്യമായി കാണിക്കണം')},
 ["അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ 'Contains' എന്ന വാക്കിന് ശേഷം ലേബലിൽ പ്രത്യേകം നൽകണം.", 'ചേരുവകൾ അവയുടെ ഭാരത്തിന് അനുസരിച്ച് കുറഞ്ഞുവരുന്ന ക്രമത്തിൽ ലേബലിൽ രേഖപ്പെടുത്തണം.'],
 'അലർജി വിവരങ്ങൾ നൽകുന്നത് ഉപഭോക്താക്കളുടെ സുരക്ഷയ്ക്ക് അത്യാവശ്യമാണ്.\nശരിയായ ലേബലിംഗ് ബിസിനസ്സ് വിശ്വാസ്യത വർദ്ധിപ്പിക്കും.', topics.CTAS['fssai'][1], mentor='B', series='സുമയുടെ ഹോം ബേക്കറി', ep=20, next='പാക്കറ്റിലെ തീയതികൾ രേഖപ്പെടുത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?', scene='shop', theme='new',
 cap_ml='സുമയുടെ ഹോം ബേക്കറി, എപ്പിസോഡ് 20: ഭക്ഷണ പാക്കറ്റുകളിൽ അലർജി ഉണ്ടാക്കുന്ന ചേരുവകൾ എങ്ങനെ രേഖപ്പെടുത്തണം എന്ന് നോക്കാം. ഉപഭോക്താക്കളുടെ ആരോഗ്യം സംരക്ഷിക്കാൻ ഇത് വളരെ പ്രധാനമാണ്. നിങ്ങളുടെ ലേബലുകൾ നിയമപ്രകാരമാണോ? അടുത്ത എപ്പിസോഡിനായി പിന്തുടരുക.',
 cap_en='Sumas Home Bakery, episode 20: Learn how to declare allergens on your food labels correctly. This is a vital step for consumer safety and compliance. Are your labels updated? Follow us for the next episode.',
 cap_mg='Sumayaude Home Bakery, episode 20: Bhakshana packetukalil allergy undakkunna cheruvakal engane rkhappeduthanam? Ithu upabhokthakkalude surakshakku mikachathaanu. Ningalude labels legal aano? Next episodinu vendi follow cheyyu.')

desk('fsk002', 'home_baker', 'A', 'വീട്ടിൽ കേക്ക് വിൽപ്പന\nപെട്ടെന്ന് ലൈസൻസ് വേണോ?', [('W', 'wide', 'അന്ന വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നു. ടേൺഓവർ ഒന്നര കോടിക്ക് താഴെയാ.'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ ഫോസ്കോസ് പോർട്ടൽ വഴി ബേസിക് രജിസ്ട്രേഷൻ എടുക്കണം.'), ('W', 'close', 'വീട്ടിൽ കേക്ക് ഉണ്ടാക്കുന്നവർക്കും ഫുഡ് സേഫ്റ്റി രജിസ്ട്രേഷൻ വേണോ?'), ('K', 'panel:docs', 'അന്ന സ്വന്തം പേരിൽ 14 അക്ക രജിസ്ട്രേഷൻ നമ്പർ എടുത്തു, ലേബലിൽ അത് അടിച്ചു.'), ('K', 'panel:tick', 'ആദ്യം 12 ലക്ഷം പരിധി ഉണ്ടായിരുന്നു. ഇപ്പോൾ ഒന്നര കോടി വരെ രജിസ്ട്രേഷൻ മതി.'), ('W', 'think:shop', 'ഡെലിവറി ആപ്പിൽ കൊടുക്കാൻ ഈ നമ്പർ മതിയോ?'), ('K', 'panel:phone', 'ഡെലിവറി ആപ്പുകൾ ലിസ്റ്റ് ചെയ്യും മുൻപ് ഫുഡ് സേഫ്റ്റി നമ്പർ ചോദിക്കും.'), ('K', 'panel:calendar', 'ഈ വർഷം മുതൽ പുതിയ രജിസ്ട്രേഷനുകൾക്ക് പുതുക്കൽ വേണ്ട, സ്ഥിരമായി തുടരാം.'), ('W', 'gag:papers', 'രജിസ്ട്രേഷൻ എടുത്താൽ പിന്നെ പുതുക്കേണ്ടി വരില്ലേ?'), ('K', 'react:laugh', 'അതെ, വാർഷിക തുക അടച്ചാൽ മതി, പുതുക്കലിന്റെ ടെൻഷൻ ഇല്ല.')],
 'വീട്ടുപണികൾക്കും വേണം\nഫുഡ് സേഫ്റ്റി രജിസ്ട്രേഷൻ', topics.CTAS['fssai'][1], example='അന്ന', theme='faq', opener='bakery',
 cap_ml='വീട്ടിൽ കേക്ക് ഉണ്ടാക്കി വിൽക്കുന്നവർക്കും ഫുഡ് സേഫ്റ്റി രജിസ്ട്രേഷൻ വേണം. പുതിയ നിയമപ്രകാരം ഒന്നര കോടി രൂപ ടേൺഓവർ വരെ ബേസിക് രജിസ്ട്രേഷൻ മതി.',
 cap_en='Home bakers need food safety registration. Under current rules, basic registration covers up to one point five crore turnover.',
 cap_mg='വീട്ടിൽ കേക്ക് വിൽക്കുന്നവർ രജിസ്ട്രേഷൻ എടുക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാം.')
