# sk: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('md115', 'idea_stage', 'A', 'office', 'കെഎസ്\u200cയുഎം യൂണിക്ക് ഐഡി എന്തിന്?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാർട്ടപ്പ് മിഷൻ്റെ ആനുകൂല്യങ്ങൾ കിട്ടാൻ എന്ത് വേണം?'), ('V', 'V', 'നേഹ, കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ്റെ യൂണിക്ക് ഐഡി വേണം.'), ('A', 'A', 'പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്താൽ ഇത് ലഭിക്കും.'), ('V', 'wide', 'സ്കീമുകൾക്കും ഗ്രാൻ്റുകൾക്കും ഇത് നിർബന്ധമാണ്.')],
 'യൂണിക്ക് ഐഡി\nഇന്ന് തന്നെ നേടൂ', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കേരള സ്റ്റാർട്ടപ്പ് മിഷൻ്റെ യൂണിക്ക് ഐഡി എങ്ങനെ ലഭിക്കുമെന്ന് നോക്കാം. സ്റ്റാർട്ടപ്പ് പോർട്ടൽ വഴി ഇതിനായി അപേക്ഷിക്കാം. നിങ്ങളുടെ സംരംഭത്തിന് ഇത് എങ്ങനെ സഹായകരമാകും?',
 cap_en='Learn how to get the KSUM Unique ID for your startup. Apply through the startup portal to access grants and benefits.',
 cap_mg='Kerala startup missionnte unique id engane labhikkum ennu nokkam. Portal vazhi abhyarthikkam. Ningalude sambarambathinu ithu eppol venam?')

duo('md117', 'returnee', 'A', 'rooftop', 'ഗ്രാന്റ് കിട്ടി പകുതി മാത്രം\nകിട്ടിയോ?', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് തുക മുഴുവനായി അക്കൗണ്ടിൽ വന്നില്ലേ?'), ('V', 'V', 'ആര്യേ, ആദ്യം പകുതി തുക മാത്രമെ ലഭിക്കൂ.'), ('A', 'A', 'ഇന്റർമിം റിപ്പോർട്ടും നൽകിയാൽ ബാക്കി കിട്ടും.'), ('V', 'wide', 'സ്വന്തം മാർജിൻ തുകയും ഇതിൽ വേണം.')],
 'ഗ്രാന്റ് തുക\nഗഡുക്കളായി ലഭിക്കും', topics.CTAS['sk'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഗ്രാന്റുകൾ എങ്ങനെയാണ് അക്കൗണ്ടിൽ എത്തുന്നതെന്ന് നോക്കാം. ആദ്യ ഗഡുവിന് ശേഷം റിപ്പോർട്ടുകൾ സമർപ്പിക്കേണ്ടതുണ്ട്.',
 cap_en='Understand how startup grants are disbursed in tranches and what reports are required for the remaining amount.',
 cap_mg='Startup grantukal enganeyanu accountil ethunnathu ennu nokkam. Adya gaduvinu sesham reports samarpikkendathundu.')

duo('mt118', 'campus', 'B', 'classroom', '3 കാര്യം: സ്റ്റാർട്ടപ്പ് ഗ്രാൻഡ് തുക', [('A', 'wide', 'ആദർശേ, ഗ്രാന്റ് തുക എങ്ങനെയൊക്കെ ഉപയോഗിക്കാം?'), ('V', 'V', 'നിമ്മീ, ശമ്പളത്തിനോ വാടകയ്ക്കോ ഇത് ഉപയോഗിക്കാൻ പറ്റില്ല.'), ('A', 'A', 'സ്ഥാപകരുടെ സ്വന്തം മാർജിൻ തുകയും വേണം.'), ('V', 'wide', 'പദ്ധതിയുടെ മാനദണ്ഡങ്ങൾ കൃത്യമായി പാലിക്കണം.')],
 'ഗ്രാന്റ് തുക\nനിയമങ്ങൾ അറിയുക', topics.CTAS['sk'][0], theme='tip',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഗ്രാന്റ് തുക എന്തിനൊക്കെ ഉപയോഗിക്കാൻ പാടില്ല എന്ന് അറിയാമോ? ശമ്പളത്തിനും വാടകയ്ക്കും ഇത് നൽകാൻ കഴിയില്ല.',
 cap_en='Know the restrictions on using startup grant funds for salaries or rent and ensure compliance with guidelines.',
 cap_mg='Startup grant thuka enthinokke upayogikkan padilla ennu ariamo? Sambalathinum vaadakakkum ithu nalkkan kazhiyilla.')

duo('md119', 'women_founder', 'A', 'home', 'സീഡ് ഫണ്ട് ഗ്രാന്റോ ലോണോ?', [('A', 'wide', 'അരുണേ, കെഎസ്\u200cയുഎം സീഡ് ഫണ്ട് ഒരു ഗ്രാന്റാണോ?'), ('V', 'V', 'സ്നേഹേ, അല്ല, ഇതൊരു സോഫ്റ്റ് ലോൺ ആണ്.'), ('A', 'A', 'ഔദ്യോഗിക പേജിൽ വിവരങ്ങൾ ലഭ്യമാണ്.'), ('V', 'wide', 'അപേക്ഷിക്കുന്നതിന് മുൻപ് വ്യവസ്ഥകൾ നോക്കൂ.')],
 'സീഡ് ഫണ്ട്\nലോൺ ആണെന്ന് അറിയുക', topics.CTAS['sk'][0], theme='faq',
 cap_ml='കെഎസ്\u200cയുഎം സീഡ് ഫണ്ട് ഗ്രാന്റ് ആണോ അതോ ലോൺ ആണോ എന്ന സംശയം പലർക്കുമുണ്ട്. ഇതൊരു സോഫ്റ്റ് ലോൺ ആണ്.',
 cap_en='Is the KSUM seed fund a grant or a loan? Clarify the exact nature of this financial support.',
 cap_mg='KSUM seed fund grant ano atho loan ano ennu samshayam palarkkumundu. Ithu oru soft loan aanu.')

duo('md120', 'kerala_registered', 'A', 'metro', 'സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട്', [('A', 'wide', 'കിരണേ, സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ടിന് അപേക്ഷിക്കാമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, പുതിയ അപേക്ഷകൾ ഇപ്പോൾ സ്വീകരിക്കുന്നില്ല.'), ('A', 'A', 'അത് നേരത്തെ തന്നെ അവസാനിപ്പിച്ചിരുന്നു.'), ('V', 'wide', 'മറ്റ് ഗ്രാൻ്റ് ഓപ്ഷനുകൾ പരിശോധിക്കുക.')],
 'പുതിയ അപേക്ഷ\nഇപ്പോൾ ലഭ്യമല്ല', topics.CTAS['sk'][0], theme='crm',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഇന്ത്യ സീഡ് ഫണ്ട് സ്കീമുമായി ബന്ധപ്പെട്ട പുതിയ അപ്ഡേറ്റ് അറിയാമോ? പുതിയ അപേക്ഷകൾ നിലവിൽ സ്വീകരിക്കുന്നില്ല.',
 cap_en='Know the latest update regarding the Startup India seed fund scheme and current application status.',
 cap_mg='Startup India seed fund schemumaayi banthappetta puthiya update ariamo? Puthiya abhyarthakal nilavil sweekarikkunnilla.')

duo('md121', 'returnee', 'B', 'hospital', 'പുതിയ സംരംഭത്തിന് പിഎംഇജിപി', [('A', 'wide', 'ജോസഫേ, പിഎംഇജിപി വഴി പുതിയ ലോൻ കിട്ടുമോ?'), ('V', 'V', 'ലക്ഷ്മീ, പുതിയ അപേക്ഷകൾ ഇപ്പോൾ താൽക്കാലികമായി നിർത്തിവെച്ചിരിക്കുന്നു.'), ('A', 'A', 'മാർഗ്ഗനിർദ്ദേശങ്ങൾ വന്നതിന് ശേഷമേ തുടരൂ.'), ('V', 'wide', 'അതുവരെ മറ്റ് വായ്പകൾ പരിശോധിക്കാം.')],
 'പിഎംഇജിപി അപേക്ഷ\nഇപ്പോൾ ലഭ്യമല്ല', topics.CTAS['sk'][1], theme='new',
 cap_ml='പിഎംഇജിപി പദ്ധതി വഴി പുതിയ അപേക്ഷകൾ നൽകുന്നത് സംബന്ധിച്ച തടസ്സങ്ങൾ അറിയാമോ? ഈ വീഡിയോ നിങ്ങളുടെ ബിസിനസ്സ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Learn about the current status of PMEGP fresh applications. Send this reel to a friend starting a business.',
 cap_mg='PMEGP padhathi vazhi puthiya abhyarthakal nalkunnathu sambanthicha thadassangal ariamo? ee reel friendin ayachu kodukku.')

toon('mx17', 'kerala_registered', 'B', {'A': 'അഞ്ജലി', 'B': 'അപ്പൂപ്പൻ', 'C': 'കിരൺ'}, 'ഐഡിയ ഗ്രാന്റിന് കമ്പനി\nതുടങ്ങാൻ വൈകിയാൽ?', [('A', 'അപ്പൂപ്പേ, ഐഡിയ ഗ്രാന്റിനായി കമ്പനി രജിസ്റ്റർ ചെയ്യാതെ അപേക്ഷിക്കാമോ?'), ('B', 'അനഘേ, ഐഡിയ ഗ്രാന്റിന് കമ്പനി ഇല്ലാതെയും അപേക്ഷിക്കാം.'), ('A', 'എന്നാൽ പൈസ കിട്ടാൻ കമ്പനി വേണോ?'), ('B', 'പണം അക്കൗണ്ടിൽ എത്തുന്നതിന് മുൻപ് കമ്പനിയും KSUM യുണീക്ക് ഐഡിയും നിർബന്ധമാണ്.')],
 {'title': 'ഐഡിയ ഗ്രാന്റും കമ്പനിയും', 'rows': [('അപേക്ഷിക്കാൻ', 'കമ്പനി വേണമെന്നില്ല'), ('പണം കിട്ടാൻ', 'കമ്പനി രജിസ്ട്രേഷൻ വേണം'), ('ഒപ്പം', 'യുണീക്ക് ഐഡിയും വേണം')], 'total': ('ഗ്രാന്റ് ഫണ്ട്', 'കൃത്യസമയത്ത്')},
 ['ഐഡിയ ഗ്രാന്റിന് കമ്പനി ഇല്ലാതെയും അപേക്ഷിക്കാം.', 'എന്നാൽ ഫണ്ട് അനുവദിക്കുമ്പോൾ കമ്പനിയും യുണീക്ക് ഐഡിയും വേണം.'],
 'ഗ്രാന്റ് കിട്ടുന്നതിന് മുൻപ്\nതന്നെ കമ്പനി രജിസ്ട്രേഷൻ\nപൂർത്തിയാക്കുക.', topics.CTAS['sk'][1], mentor='B', series='അഞ്ജലിയുടെ ഐഡിയ', ep=17, next='ഇൻക്യുബേഷന് അപേക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്', scene='office', theme='faq',
 cap_ml='അഞ്ജലിയുടെ ഐഡിയ, എപ്പിസോഡ് 17: ഐഡിയ ഗ്രാന്റിനായി എപ്പോഴാണ് കമ്പനി രജിസ്റ്റർ ചെയ്യേണ്ടത്? പണം കൈപ്പറ്റാൻ കമ്പനിയും യുണീക്ക് ഐഡിയും ആവശ്യമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Anjali's Idea, episode 17: When do you need a company for an idea grant? Learn about incorporation and unique ID rules. Comment your questions below, and follow for the next episode.",
 cap_mg='Anjaliyude Idea, episode 17: Idea grant-inai eppozhan company register cheyyendathu. Fund kittan companyum unique id-yum venam. Ningalude doubt comment cheyyu, adutha episode-kkai follow cheyyu.')

