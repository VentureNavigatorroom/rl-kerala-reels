# esop: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd171', 'esop_employee', 'A', 'metro', 'ESOP കിട്ടിയാൽ\nഉടൻ തന്നെ\nനികുതി അടക്കണോ?', [('A', 'wide', 'കിരണേ, ഓഫർ ലെറ്ററിൽ ESOP ഉണ്ട്, ഇത് കിട്ടുമ്പോൾ വലിയ ടാക്സ് വരുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഓപ്ഷൻ എക്സർസൈസ് ചെയ്യുമ്പോൾ അത് ശമ്പളമായി കണക്കാക്കി ടാക്സ് വരും.'), ('A', 'A', 'IMB സർട്ടിഫിക്കറ്റ് ഉള്ള സ്റ്റാർട്ടപ്പാണെങ്കിൽ ഈ ടാക്സ് പിന്നീട് അടച്ചാൽ മതി.'), ('V', 'wide', 'DPIIT മാത്രം പോരാ, സെക്ഷൻ 140 പ്രകാരമുള്ള സർട്ടിഫിക്കറ്റും വേണം.')],
 'ടാക്സ് മാറ്റിവെക്കാൻ\nIMB സർട്ടിഫിക്കറ്റ് വേണം', topics.CTAS['esop'][1], theme='faq',
 cap_ml='ESOP എക്സർസൈസ് ചെയ്യുമ്പോൾ വരുന്ന ടാക്സ് എങ്ങനെ മാറ്റിവെക്കാം എന്ന് നോക്കാം. ഇതിനായി വെറും DPIIT രജിസ്\u200cട്രേഷൻ മാത്രം പോരാ. സംശയങ്ങൾ ഉണ്ടെങ്കിൽ ചോദിക്കൂ.',
 cap_en='Learn how to defer tax when exercising ESOPs. Just DPIIT recognition is not enough for this benefit. Let us know if you have any doubts.',
 cap_mg='ESOP exercise cheyyumpol varunna tax engane mattivekkam ennu nokkam. Ithinaayi verum DPIIT registration mathira. Samshayamundenkil chodikkoo.')

duo('esd172', 'first_hires', 'A', 'rooftop', 'വാട്സ്ആപ്പിൽ കൊടുത്ത\nESOP വാഗ്ദാനത്തിന്\nനിയമസാധുത ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, നമ്മുടെ ആദ്യത്തെ സ്റ്റാഫിന് വാട്സ്ആപ്പിൽ 2% ESOP നൽകാമെന്ന് പറഞ്ഞു.'), ('V', 'V', 'ആര്യേ, വെറും മെസ്സേജ് കൊണ്ട് കാര്യമില്ല, പ്രോപ്പർ സ്കീമും ഗ്രാന്റ് ലെറ്ററും വേണം.'), ('A', 'A', 'ഷെയർ ഹോൾഡേഴ്സ് സ്പെഷ്യൽ റെസല്യൂഷൻ വഴി ഇത് പാസാക്കുകയും വേണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമല്ലെങ്കിൽ നാളെ അവർക്ക് ഷെയർ ചോദിക്കാൻ കഴിയില്ല.')],
 'വാഗ്ദാനം പോരാ\nരേഖകൾ നിർബന്ധം', topics.CTAS['esop'][0], theme='new',
 cap_ml='വാട്സ്ആപ്പ് സന്ദേശം കൊണ്ട് മാത്രം ESOP നൽകാൻ കഴിയില്ല. കമ്പനി നിയമം അനുസരിച്ചുള്ള നടപടികൾ പൂർത്തിയാക്കണം. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ് ഗ്രൂപ്പുകളിലേക്ക് അയക്കൂ.',
 cap_en='A WhatsApp promise is not enough to grant ESOPs. You must follow the procedures under the Companies Act. Send this to your business groups.',
 cap_mg='WhatsApp message kondu mathram ESOP nalkan kazhiyilla. Company niyamam anusarichulla nadapadikal poorthiyakkanam. Ee vivaram ningalude business group-ukalilekku ayakkū.')

duo('esd173', 'esop_employee', 'A', 'home', 'ജോലിയിൽ ചേർന്ന്\n6 മാസത്തിൽ ഷെയർ\nവാങ്ങാൻ പറ്റുമോ?', [('A', 'wide', 'അരുണേ, ഞാൻ ജോയിൻ ചെയ്തിട്ട് ആറ് മാസമായി, ഇപ്പോൾ ESOP എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, നിയമപ്രകാരം ഗ്രാന്റ് കഴിഞ്ഞ് ഒരു വർഷമെങ്കിലും വെസ്റ്റിംഗ് പിരീഡ് വേണം.'), ('A', 'A', 'അതായത് ഒരു വർഷം തികയാതെ ആ ഓപ്ഷൻ ഷെയറായി മാറ്റാൻ പറ്റില്ല.'), ('V', 'wide', 'കമ്പനിയുടെ സ്കീമിൽ ഇതിനെക്കുറിച്ച് കൃത്യമായി എഴുതിയിട്ടുണ്ടാകും.')],
 'ഒരു വർഷം കാത്തിരിക്കണം\nഅതാണ് നിയമം', topics.CTAS['esop'][0], theme='crm',
 cap_ml='ESOP ലഭിക്കാൻ നിയമപരമായ കാത്തിരിപ്പ് കാലാവധിയുണ്ട്. ഒരു വർഷം തികയാതെ വെസ്റ്റിംഗ് നടക്കില്ല. ഇത് നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിൽ ജോലി ചെയ്യുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='There is a legal waiting period for ESOPs. Vesting cannot happen before one year. Send this to your friend working in a startup.',
 cap_mg='ESOP labhikkan niyamaparamaya kaathirippu kaalavadhi undu. Oru varsham thikayathe vesting nadakkilla. Ith ningalude startup-il joli cheyyunna suhruthinu ayachu kodukkoo.')

duo('esd174', 'founder_esop', 'A', 'beach', 'കമ്പനി ഫൗണ്ടർക്ക്\nESOP എടുക്കാൻ\nനിയമം സമ്മതിക്കുമോ?', [('A', 'wide', 'നിഖിലേ, കമ്പനി തുടങ്ങിയ എനിക്ക് സ്വന്തമായി ESOP എടുക്കാൻ പറ്റുമോ?'), ('V', 'V', 'ദിവ്യേ, സാധാരണ 10 ശതമാനത്തിൽ കൂടുതൽ ഷെയറുള്ള പ്രൊമോട്ടർക്ക് ഇത് പറ്റില്ല.'), ('A', 'A', 'പക്ഷേ DPIIT സ്റ്റാർട്ടപ്പാണെങ്കിൽ ആദ്യ 10 വർഷം ഇതിൽ ഇളവുണ്ട്.'), ('V', 'wide', 'അതുകൊണ്ട് നിങ്ങളുടെ രജിസ്\u200cട്രേഷൻ നോക്കി വേണം ഇത് തീരുമാനിക്കാൻ.')],
 'ഫൗണ്ടർക്കും ലഭിക്കാം\nനിബന്ധനകൾ ബാധകം', topics.CTAS['esop'][1], theme='faq',
 cap_ml='ഫൗണ്ടർമാർക്ക് ESOP എടുക്കുന്നതിൽ ചില നിയന്ത്രണങ്ങളുണ്ട്. എന്നാൽ സ്റ്റാർട്ടപ്പുകൾക്ക് പ്രത്യേക ഇളവുകൾ ലഭ്യമാണ്. നിങ്ങൾക്ക് എന്ത് സംശയമാണ് ഇതിലുള്ളത്?',
 cap_en='There are restrictions on founders taking ESOPs, but startups have special exemptions. What doubts do you have about this?',
 cap_mg='Founder-maarkku ESOP edukkunnathil chila niyanthranangalundu. Ennal startup-ukalkku prathyeka ilavukal labhyamaanu. Ningalkku enthu samshayam aanu ithilullathu?')

