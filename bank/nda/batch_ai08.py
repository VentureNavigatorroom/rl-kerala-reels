# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ndd077', 'agency_client', 'A', 'office', 'ഇൻറർനെറ്റിൽ കിട്ടിയ NDA-\nയിൽ സ്റ്റാമ്പ് ഇല്ല.\nസാധുത ഉണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഇൻറർനെറ്റിൽ നിന്ന് കോപ്പി ചെയ്ത NDA-യിൽ സ്റ്റാമ്പ് ഇല്ലാ.'), ('V', 'V', 'നേഹ, സ്റ്റാമ്പ് ഇല്ലെങ്കിൽ പിന്നെ എന്ത് നിയമപരമായ സാധുത?'), ('A', 'A', 'സംസ്ഥാനത്തിന്റെ സ്റ്റാമ്പ് നിയമം അനുസരിച്ച് സ്റ്റാമ്പ് ഒട്ടിക്കണം.'), ('V', 'wide', 'ശരിയായി തയ്യാറാക്കി സ്റ്റാമ്പ് ചെയ്താൽ മാത്രമേ നിയമപരമായി നിലനിൽക്കൂ.')],
 'സ്റ്റാമ്പ് ഇല്ലാത്ത രേഖ,\nകോടതിയിൽ നിൽക്കില്ല.', topics.CTAS['nda'][0], theme='faq',
 cap_ml='സ്റ്റാമ്പ് ഇല്ലാത്ത NDA-യ്ക്ക് നിയമപരമായ സാധുത ഉണ്ടോ? സംസ്ഥാനത്തിന്റെ സ്റ്റാമ്പ് നിയമം അനുസരിച്ച് സ്റ്റാമ്പ് ഒട്ടിക്കണം. ഇതുപോലുള്ള സംശയങ്ങൾ തീർക്കാൻ ഈ വീഡിയോ കാണൂ.',
 cap_en="Does an unstamped NDA have legal validity in India? It must be properly drafted and stamped according to the state's stamp law. Watch this to know more.",
 cap_mg='Stamp illatha NDA-kku legal validity undo? State-inte stamp law anusarichu stamp ottikkanam. Idhu poleyulla doubts clear cheyyan ithu kaanuka.')

duo('ndd078', 'freelancer_nda', 'B', 'library', 'പബ്ലിക് ആയ കാര്യത്തിന്\nആളുകൾ NDA ചോദിക്കുന്നു.', [('A', 'wide', 'അനൂപേ, ഇന്റർനെറ്റിൽ ആർക്കും കിട്ടുന്ന വിവരത്തിന് അവർ NDA ചോദിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാവർക്കും അറിയാവുന്ന കാര്യത്തിന് എന്തിനാണ് ഈ കരാർ?'), ('A', 'A', 'ഇതിനകം പബ്ലിക് ആയ വിവരങ്ങളെ NDA വഴി സംരക്ഷിക്കാൻ ആകില്ല.'), ('V', 'wide', 'എല്ലാവർക്കും അറിയാവുന്ന വിവരങ്ങൾ രഹസ്യമായി വെക്കാൻ കഴിയില്ല.')],
 'പൊതുവായ വിവരങ്ങൾ,\nNDA-യിൽ വരില്ല.', topics.CTAS['nda'][1], theme='crm',
 cap_ml='ഇന്റർനെറ്റിൽ ലഭ്യമായ പൊതുവിവരങ്ങൾക്ക് NDA ബാധകമാണോ? ഇതിനകം പബ്ലിക് ആയ വിവരങ്ങളെ ഈ കരാർ വഴി സംരക്ഷിക്കാൻ ആകില്ല. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Is an NDA applicable to information already available in public? You cannot protect what is already public through this contract. Share this with your friends.',
 cap_mg='Internet-il ulla public details-nu NDA baadhakamano? Ithinakam public aya vivarangale ee contract vazhi samrakshikkan aavilla.')

duo('ndd079', 'vendor_supplier', 'B', 'rooftop', 'പരസ്പരമില്ലാത്ത NDA-\nയിൽ ഒപ്പിട്ടു കൊടുത്തു.', [('A', 'wide', 'ശ്യാമേ, സപ്ലയർ തന്ന പേപ്പറിൽ എന്റെ വിവരങ്ങൾ മാത്രം രഹസ്യമാക്കണം എന്ന് പറഞ്ഞു.'), ('V', 'V', 'ആര്യേ, ഒരു വശം മാത്രം രഹസ്യം സൂക്ഷിക്കാൻ പറഞ്ഞാൽ ശരിയാകുമോ?'), ('A', 'A', 'NDA ഒന്നുങ്കിൽ ഒറ്റവഴിയോ അല്ലെങ്കിൽ പരസ്പരമോ ആകാം.'), ('V', 'wide', 'രണ്ട് കൂട്ടരുടെയും വിവരങ്ങൾ സംരക്ഷിക്കാൻ പരസ്പരമുള്ള കരാർ വേണം.')],
 'പരസ്പരമുള്ള കരാർ,\nഇരുവർക്കും സുരക്ഷിതം.', topics.CTAS['nda'][0], theme='new',
 cap_ml='വൺ-വേ NDA ആണോ അതോ മ്യൂച്വൽ NDA ആണോ നല്ലത്? രണ്ട് കൂട്ടരുടെയും വിവരങ്ങൾ സംരക്ഷിക്കാൻ പരസ്പരമുള്ള കരാർ വേണം. ഈ നിയമം മനസ്സിലാക്കാൻ ഇത് കാണൂ.',
 cap_en="Should you sign a one-way or mutual NDA? A mutual agreement protects both parties' information. Watch this video to understand the basics.",
 cap_mg='One-way NDA ano atho mutual NDA ano nallathu? Randu kootarudeyum vivarangal samrakshikkan mutual agreement venam.')

duo('ndd080', 'employee_nda', 'A', 'home', 'സ്വന്തമായി കണ്ടെത്തിയ\nവിവരങ്ങൾ രഹസ്യമാണോ?', [('A', 'wide', 'അരുണേ, കമ്പനിയിൽ ചേരും മുൻപ് ഞാൻ സ്വയം കണ്ടെത്തിയ വിവരമാണിത്.'), ('V', 'V', 'സ്നേഹേ, ഇതും കമ്പനിയുടെ രഹസ്യ വിവരങ്ങളുടെ കൂട്ടത്തിൽ വരുമോ?'), ('A', 'A', 'സ്വതന്ത്രമായി വികസിപ്പിച്ചെടുത്ത വിവരങ്ങൾ ഒഴിവാക്കലുകളിൽ പെടും.'), ('V', 'wide', 'മുമ്പേ ഉള്ളതോ സ്വയം കണ്ടെത്തിയതോ ആയ വിവരങ്ങൾ ഇതിൽ പെടില്ല.')],
 'സ്വയം കണ്ടെത്തിയവ,\nരഹസ്യത്തിൽ പെടില്ല.', topics.CTAS['nda'][1], theme='faq',
 cap_ml='സ്വതന്ത്രമായി വികസിപ്പിച്ചെടുത്ത വിവരങ്ങൾ NDA-യുടെ പരിധിയിൽ വരുമോ? മുമ്പേ ഉള്ളതോ സ്വയം കണ്ടെത്തിയതോ ആയ വിവരങ്ങൾ ഇതിൽ പെടില്ല. ഈ നിയമം എല്ലാവരും അറിയുക.',
 cap_en='Do independently developed details come under an NDA? Exclusions include information that was already public or independently developed.',
 cap_mg='Independently develop cheytha vivarangal NDA-yude paridhiyil varumo? Munbe ulla details ithil pedilla.')

duo('ndd081', 'founder_pitching', 'A', 'metro', 'പിച്ച് ചെയ്യുമ്പോൾ\nഇൻവെസ്റ്റർ NDA തന്നില്ല.', [('A', 'wide', 'കിരണേ, നാളെ ഇൻവെസ്റ്ററുടെ മുന്നിൽ പിച്ച് ചെയ്യാനുണ്ട്, അദ്ദേഹം NDA തന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, അപ്പോൾ ഞാൻ എന്റെ ബിസിനസ് രഹസ്യങ്ങൾ എങ്ങനെ പറയും?'), ('A', 'A', 'പല ഇൻവെസ്റ്റർമാരും പിച്ച് ഘട്ടത്തിൽ NDA ഒപ്പിട്ടു തരാറില്ല.'), ('V', 'wide', 'ആദ്യ ഘട്ടങ്ങളിൽ ആശയം അവതരിപ്പിക്കുമ്പോൾ പലരും ഇത് ഒഴിവാക്കും.')],
 'തുടക്കത്തിൽ പലരും,\nNDA ഒപ്പിടില്ല.', topics.CTAS['nda'][0], theme='crm',
 cap_ml='പിച്ച് ചെയ്യുമ്പോൾ ഇൻവെസ്റ്റർ NDA ഒപ്പിടാൻ വിസമ്മതിക്കാറുണ്ടോ? പല ഇൻവെസ്റ്റർമാരും ഈ ഘട്ടത്തിൽ NDA ഒപ്പിട്ടു തരാറില്ല. ഈ യാഥാർത്ഥ്യം അറിയാൻ ഇത് കാണൂ.',
 cap_en="Do investors refuse to sign an NDA at the pitch stage? Many investors don't sign NDAs at this early stage. Watch this to know how to handle it.",
 cap_mg='Pitch cheyyumbol investor NDA ottikan visammathikkara undo? Pala investors-um ee stage-il NDA ottitu tharaarilla.')

duo('ndt082', 'agency_client', 'A', 'office', '3 കാര്യം: NDA\nഒപ്പിടും മുൻപ്.', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റിന് നൽകുന്ന കരാറിൽ പ്രധാനമായും എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'നേഹ, രഹസ്യ വിവരങ്ങളുടെ കൃത്യമായ നിർവചനം അവിടെയുണ്ടോ?'), ('A', 'A', 'ഒന്ന്, രഹസ്യ വിവരങ്ങളുടെ നിർവചനം. രണ്ട്, ഒഴിവാക്കലുകൾ.'), ('V', 'wide', 'മൂന്ന്, കാലാവധിയും ലംഘിച്ചാൽ ഉള്ള പരിഹാരങ്ങളും വ്യക്തമായിരിക്കണം.')],
 'കൃത്യമായ നിയമങ്ങൾ,\nഭാവിയിൽ രക്ഷ.', topics.CTAS['nda'][1], theme='tip',
 cap_ml='ഒരു NDA തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്? രഹസ്യ വിവരങ്ങളുടെ നിർവചനം, ഒഴിവാക്കലുകൾ, കാലാവധി എന്നിവ അറിഞ്ഞിരിക്കുക.',
 cap_en='What are the 3 key things to check before signing an NDA? Define confidential information, exclusions, duration, and remedies.',
 cap_mg='Oru NDA tayyarakkumbol shraddhikkേണ്ട 3 karyangal enthenkilum aanu? Confidential information definition, exclusions, duration.')

toon('ndx13', 'agency_client', 'B', {'A': 'ഹന്ന', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആൽബിൻ'}, 'ഏതൊക്കെ വിവരങ്ങൾ\nഎൻഡിഎയിൽ\nഒഴിവാക്കണം?', [('A', 'അപ്പൂപ്പൻ പറഞ്ഞപോലെ എല്ലാ കാര്യങ്ങളും എൻഡിഎ ഉപയോഗിച്ച് രഹസ്യമാക്കാൻ പറ്റുമോ?'), ('B', 'ഇല്ല ഹന്നേ, പൊതുവായി അറിയാവുന്ന കാര്യങ്ങളും പുറത്തുള്ള ഒരു വിവരവും ഇതിൽ ഉൾപ്പെടില്ല.'), ('A', 'അപ്പോൾ ഞാൻ സ്വന്തമായി വികസിപ്പിച്ചെടുത്ത കാര്യങ്ങൾ ആരെങ്കിലും ഉപയോഗിച്ചാലോ?'), ('B', 'സ്വതന്ത്രമായി വികസിപ്പിച്ച വിവരങ്ങളും ഇതിൽ നിന്ന് ഒഴിവാക്കണം. വ്യക്തമായി എഴുതണം.')],
 {'title': 'എൻഡിഎ ഒഴിവാക്കലുകൾ', 'rows': [('പൊതുവിവരം', 'ഒഴിവാക്കണം'), ('പുറത്തുള്ള ഡാറ്റ', 'ഒഴിവാക്കണം'), ('സ്വന്തം ഐഡിയ', 'രേഖപ്പെടുത്തണം')], 'total': ('ഒഴിവാക്കലുകൾ', 'കൃത്യമായിരിക്കണം')},
 ['പൊതുവായി അറിയാവുന്ന വിവരങ്ങൾ എൻഡിഎ വഴി സംരക്ഷിക്കാൻ കഴിയില്ല.', 'മറ്റൊരാൾ സ്വതന്ത്രമായി വികസിപ്പിച്ചെടുത്ത വിവരങ്ങളും എൻഡിഎയിൽ ഒഴിവാക്കണം.'],
 'എല്ലാം രഹസ്യമല്ല\nവ്യക്തത അത്യാവശ്യം', topics.CTAS['nda'][1], mentor='B', series='ഹന്നയുടെ ഡിസൈൻ ഏജൻസി', ep=13, next='ഇൻവെസ്റ്റർമാർ എൻഡിഎ ഒപ്പിടുമോ?', scene='office', theme='new',
 cap_ml='ഹന്നയുടെ ഡിസൈൻ ഏജൻസി, എപ്പിസോഡ് 13: എൻഡിഎയിൽ എന്തൊക്കെ കാര്യങ്ങൾ ഉൾപ്പെടുത്താൻ പാടില്ല എന്ന് നിങ്ങൾക്കറിയാമോ? എല്ലാ വിവരങ്ങളും രഹസ്യമായി സൂക്ഷിക്കാൻ എൻഡിഎ കൊണ്ട് സാധിക്കില്ല. ഇതിലെ ഒഴിവാക്കലുകൾ കൃത്യമായി മനസ്സിലാക്കുക. അടുത്ത ഭാഗത്തിനായി ഫോളോ ചെയ്യൂ.',
 cap_en="Hannah's Design Agency, episode 13: Do you know what should be excluded from an NDA? Not everything can be protected as a secret. Learn about the exclusions clearly. Follow for the next episode.",
 cap_mg='Hannayude Design Agency, episode 13: NDA-yil enthokke karyangal ozhivakkanam ennu ariyo? Ella vivarangalum secret akkan NDA kond kazhiyilla. Adutha bhagathinaayi follow cheyyu.')

toon('ndx14', 'founder_pitching', 'B', {'A': 'ഹന്ന', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആൽബിൻ'}, 'ഇൻവെസ്റ്റർമാർ\nഎൻഡിഎ\nഒപ്പിടുമോ?', [('C', 'ഹന്നേ, എന്റെ പുതിയ ഐഡിയ ഇൻവെസ്റ്ററോട് പറയാൻ പേടിയാകുന്നു. എൻഡിഎ ഒപ്പിടുമോ?'), ('B', 'ആൽബിൻ, ആദ്യഘട്ടത്തിൽ മിക്ക ഇൻവെസ്റ്റർമാരും എൻഡിഎ ഒപ്പിടാൻ തയ്യാറാവില്ല.'), ('A', 'അപ്പൂപ്പൻ പറഞ്ഞത് ശരിയാ, അവർ ഒരുപാട് ഐഡിയകൾ കേൾക്കുന്നവരാണ്.'), ('B', 'അതുകൊണ്ട് തുടക്കത്തിൽ നിങ്ങളുടെ ബിസിനസ്സിന്റെ പ്രധാന രഹസ്യങ്ങൾ മാത്രം പറയാതിരിക്കുക.')],
 {'title': 'ഇൻവെസ്റ്റർ പിച്ചിംഗ്', 'rows': [('ആദ്യഘട്ടം', 'എൻഡിഎ പതിവില്ല'), ('കാരണം', 'പല ഐഡിയകൾ'), ('പരിഹാരം', 'രഹസ്യങ്ങൾ കാക്കുക')], 'total': ('വിശ്വാസം', 'പ്രധാനം')},
 ['പിച്ചിംഗ് ഘട്ടത്തിൽ മിക്ക ഇൻവെസ്റ്റർമാരും എൻഡിഎ ഒപ്പിടാറില്ല.', 'നിങ്ങളുടെ ബിസിനസ്സിന്റെ ഏറ്റവും പ്രധാനപ്പെട്ട രഹസ്യങ്ങൾ തുടക്കത്തിൽ വെളിപ്പെടുത്താതിരിക്കുക.'],
 'പിച്ചിംഗിൽ ശ്രദ്ധിക്കുക\nഎല്ലാം പറയരുത്', topics.CTAS['nda'][1], mentor='B', series='ഹന്നയുടെ ഡിസൈൻ ഏജൻസി', ep=14, next='എൻഡിഎ ലംഘിച്ചാൽ എന്ത് ചെയ്യാൻ പറ്റും?', scene='office', theme='new',
 cap_ml='ഹന്നയുടെ ഡിസൈൻ ഏജൻസി, എപ്പിസോഡ് 14: ഇൻവെസ്റ്റർമാർക്ക് മുന്നിൽ ഐഡിയ അവതരിപ്പിക്കുമ്പോൾ എൻഡിഎ നിർബന്ധമാണോ? മിക്കവാറും ഇൻവെസ്റ്റർമാർ തുടക്കത്തിൽ ഇത് ഒപ്പിടില്ല. അത്തരം സാഹചര്യങ്ങളിൽ എങ്ങനെ മുന്നോട്ട് പോകണം? അടുത്ത ഭാഗത്തിനായി ഫോളോ ചെയ്യൂ.',
 cap_en="Hannah's Design Agency, episode 14: Is an NDA mandatory when pitching to investors? Most investors won't sign one at the early stage. How should you proceed then? Follow for the next episode.",
 cap_mg='Hannayude Design Agency, episode 14: Investor pitchil NDA nirbandhamano? Thudakkathil avar ithu oppidilla. Athukondu jagratha venam. Adutha bhagathinaayi follow cheyyu.')

