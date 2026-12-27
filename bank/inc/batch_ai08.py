# inc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibd060', 'grant_hunt', 'A', 'library', 'അടൽ ഇൻകുബേഷൻ സെന്റർ ഗ്രാന്റ്\nനമുക്കും കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, അടൽ ഗ്രാന്റ് സ്റ്റാർട്ടപ്പിനാണോ കിട്ടുന്നത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, അല്ല, ആ ഗ്രാന്റ് കിട്ടുന്നത് ഇൻകുബേറ്ററിനാണ്.'), ('A', 'A', 'പിന്നെ സ്റ്റാർട്ടപ്പിന് എന്ത് കിട്ടും?'), ('V', 'wide', 'അവരുടെ സ്കീമുകൾ വഴി മറ്റ് പിന്തുണകൾ ലഭിക്കാം.')],
 'ഗ്രാന്റ് ആർക്കാണ് കിട്ടുന്നത്\nഎന്ന് കൃത്യമായി അറിയുക.', topics.CTAS['inc'][1], theme='faq',
 cap_ml='അടൽ ഇൻകുബേഷൻ സെന്റർ ഗ്രാന്റിനെക്കുറിച്ചുള്ള പ്രധാന വസ്തുത എന്താണെന്ന് അറിയാമോ? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you know who actually gets the Atal Incubation Centre grant? Comment your questions.',
 cap_mg='Atal incubation centre grantne kurichulla vasthutha enthanu? Ningalude samshayangal comment cheyyu.')

toon('ibx11', 'grant_received', 'B', {'A': 'ആതിര', 'B': 'അപ്പൂപ്പൻ', 'C': 'അമൽ'}, 'ഗ്രാന്റ് കിട്ടി!\nചിലവഴിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട\nഈ 2 കാര്യം അറിഞ്ഞിരിക്കൂ', [('A', 'ഗ്രാന്റ് കിട്ടിയിട്ടുണ്ട്! ഇനി എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത് അപ്പൂപ്പേ?'), ('B', 'അനഘേ, ഗ്രാന്റ് കിട്ടിയാൽ ഫൗണ്ടറുടെ ശമ്പളത്തിനും വാടകയ്ക്കും സാധാരണ തുക നൽകില്ല.'), ('A', 'അതെയോ? പിന്നെ മാർജിൻ മണിയും യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും വേണമെന്നോ?'), ('B', 'അതെ, ബാക്കി വന്ന തുക തിരികെ നൽകണം. കൃത്യമായ നിബന്ധനകൾ പാലിക്കുക.')],
 {'title': 'ഗ്രാന്റ് നിബന്ധനകൾ', 'rows': [('ശമ്പളം / വാടക', 'അനുവദനീയമല്ല'), ('ഉപയോഗ സർട്ടിഫിക്കറ്റ്', 'നൽകണം'), ('ബാക്കി തുക', 'തിരികെ നൽകുക')], 'total': ('ശ്രദ്ധിക്കുക', 'നിബന്ധനകൾ')},
 ['ഫൗണ്ടറുടെ ശമ്പളവും വാടകയും സാധാരണ ഗ്രാന്റിൽ നിന്ന് ലഭിക്കില്ല.', 'ഉപയോഗ സർട്ടിഫിക്കറ്റും ബാക്കി തുകയും കൃത്യമായി കൈകാര്യം ചെയ്യുക.'],
 'ഗ്രാന്റ് ലഭിച്ചാൽ ഈ കാര്യങ്ങൾ\nഓർക്കുക. അടുത്ത ഘട്ടത്തിലേക്ക്\nകടക്കാം.', topics.CTAS['inc'][0], mentor='B', series='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര', ep=11, next='അടുത്ത ഘട്ടമായി സ്കീമുകൾ പരിശോധിക്കാം', scene='office', theme='faq',
 cap_ml='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര, എപ്പിസോഡ് 11: ഗ്രാന്റ് കിട്ടിയാൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത വീഡിയോ মিস ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Athirayude Incubation Yathra, episode 11: Important things to keep in mind when a grant is received. Comment your questions below! Follow so you don't miss the next episode.",
 cap_mg='Athirayude Incubation Yathra, episode 11: Grant kitti, entokke ശ്രദ്ധikkanam ennu nokkaam. Ningalukku ithil enthu samshayam aanu? Comment cheyoo. Follow cheyoo!')

toon('ibx12', 'grant_received', 'B', {'A': 'ആതിര', 'B': 'അപ്പൂപ്പൻ', 'C': 'അമൽ'}, 'സ്കീം തുറന്നിട്ടുണ്ടോ?\nലൈവ് കോൾ മാത്രം\nനോക്കി അപേക്ഷിക്കൂ', [('A', 'അപ്പൂപ്പേ, ഈ സ്റ്റാർട്ടപ്പ് സ്കീം ഇപ്പോൾ തുറന്നിട്ടുണ്ടോ എന്ന് എങ്ങനെ അറിയാം?'), ('B', 'അനഘേ, എപ്പോഴും ഔദ്യോഗിക പോർട്ടലിലെ ലൈവ് കോൾ മാത്രം പരിശോധിക്കുക.'), ('A', 'പഴയ വിവരങ്ങൾ വെച്ച് അപേക്ഷിച്ചാൽ പ്രശ്നമാകുമോ?'), ('B', 'തീർച്ചയായും, സ്കീം തുറന്നിട്ടുണ്ടെന്ന് ഉറപ്പുവരുത്തിയ ശേഷം മാത്രം അപേക്ഷിക്കുക.')],
 {'title': 'സ്കീം പരിശോധന', 'rows': [('ലൈവ് കോൾ', 'മാത്രം നോക്കുക'), ('പോർട്ടൽ', 'പരിശോധിക്കുക'), ('അപേക്ഷ', 'തീയതി ഉറപ്പാക്കുക')], 'total': ('ഔദ്യോഗിക', 'വിവരങ്ങൾ മാത്രം')},
 ['ഔദ്യോഗിക പോർട്ടലിലെ ലൈവ് കോൾ മാത്രം നോക്കി അപേക്ഷിക്കുക.', 'പഴയ വിവരങ്ങൾ വെച്ച് അപേക്ഷിക്കാതിരിക്കുക.'],
 'സ്കീം പരിശോധിക്കുന്ന വിധം\nമനസ്സിലായല്ലോ. ശരിയായ രീതിയിൽ\nമുന്നോട്ട് പോകൂ.', topics.CTAS['inc'][1], mentor='B', series='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര', ep=12, next='പുതിയ വിവരങ്ങളുമായി വീണ്ടും കാണാം', scene='office', theme='faq',
 cap_ml='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര, എപ്പിസോഡ് 12: ഒരു സ്കീം തുറന്നിട്ടുണ്ടോ എന്ന് എങ്ങനെ പരിശോധിക്കാമെന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത വീഡിയോ মিস ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Athirayude Incubation Yathra, episode 12: How to check if a scheme is currently open. Comment your questions below! Follow so you don't miss the next episode.",
 cap_mg='Athirayude Incubation Yathra, episode 12: Scheme thurannittundo ennu eppolum check cheyyuka. Ningalukku ithil enthu samshayam aanu? Comment cheyoo. Follow cheyoo!')

desk('ibk001', 'incubator_offer', 'A', 'ഇൻകുബേറ്റർ കരാറിൽ\nഇക്വിറ്റി നൽകണോ?', [('W', 'wide', 'ഇൻകുബേറ്റർ കരാറിൽ ഇക്വിറ്റി കൊടുക്കണം എന്ന് പറയുന്നു! ഇത് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ കരാറിലെ വ്യവസ്ഥകൾ നീ തന്നെ കൃത്യമായി പരിശോധിക്കണം.'), ('W', 'close', 'ഏതൊക്കെ കാര്യങ്ങളാണ് നമ്മൾ പ്രധാനമായും അതിൽ ശ്രദ്ധിക്കേണ്ടത്?'), ('K', 'panel:docs', 'സന്ധ്യ കരാർ ഒപ്പിടും മുൻപ് അതിലെ ഇക്വിറ്റി ശതമാനം എത്രയെന്ന് നോക്കി.'), ('K', 'panel:shield', 'ഐ.പി. അവകാശം സ്റ്റാർട്ടപ്പിൽ തന്നെയാണെന്ന് അവൾ കണ്ടു.'), ('W', 'think:idea', 'ഓഫീസ് സൗകര്യത്തിന് ഇക്വിറ്റി നൽകുന്നത് ശരിയാണോ?'), ('K', 'panel:scale', 'ചില ഇൻകുബേറ്ററുകൾ സൗകര്യങ്ങൾക്ക് ഇക്വിറ്റി വാങ്ങാറുണ്ട്.'), ('K', 'panel:notice', 'എക്സിറ്റ് രീതിയും മറ്റ് വ്യവസ്ഥകളും വായിക്കണം.'), ('W', 'gag:papers', 'ഇത് കൃത്യമായി വായിക്കാതെ ഒപ്പിട്ടാൽ അമളി പറ്റിയേനെ!'), ('K', 'react:laugh', 'വ്യവസ്ഥകൾ നീ കൃത്യമായി മനസ്സിലാക്കി ഒപ്പിടുക.'), ('W', 'close', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.')],
 'ഇൻകുബേറ്റർ കരാറുകൾ\nശ്രദ്ധയോടെ വായിക്കൂ', topics.CTAS['inc'][1], example='സന്ധ്യ', theme='faq', opener='docs',
 cap_ml='ഇൻകുബേറ്റർ കരാറുകളിൽ ഒപ്പിടും മുൻപ് ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. ഇക്വിറ്റി ശതമാനം, ഐ.പി. അവകാശം എന്നിവ പരിശോധിക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Important terms to check before signing an incubation agreement including equity and IP rights. What questions do you have on this? Comment below.',
 cap_mg='Incubation agreement checklist: check equity %, IP ownership, and exit terms before signing.')
