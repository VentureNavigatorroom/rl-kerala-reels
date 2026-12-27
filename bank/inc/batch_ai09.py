# inc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ibd061', 'incubator_offer', 'A', 'office', 'ഇൻകുബേറ്ററിൽ ഫണ്ട്\nമാത്രമാണോ കിട്ടുക?', [('A', 'wide', 'രാഹുലേ, ഇൻകുബേറ്ററിൽ സെലക്ഷൻ കിട്ടി, പക്ഷെ അവർ പണമൊന്നും തരുന്നില്ല.'), ('V', 'V', 'നേഹ, പണം മാത്രമല്ലല്ലോ, അവർ തരുന്ന മറ്റ് സൗകര്യങ്ങൾ നോക്കിയോ?'), ('A', 'A', 'വർക്ക് സ്പേസും ലാബും മെന്റർഷിപ്പും ഒക്കെ അവർ തരുന്നുണ്ട്.'), ('V', 'wide', 'അതാണ് കാര്യം, പണമല്ലാതെ ഇത്തരം സഹായങ്ങളും വലിയ മൂല്യമുള്ളതാണ്.')],
 'പണം മാത്രമല്ല\nസഹായവും വലുതാണ്', topics.CTAS['inc'][0], theme='faq',
 cap_ml='ഇൻകുബേറ്ററുകൾ പണം നൽകുന്ന ഇടങ്ങൾ മാത്രമല്ല. ലാബ് സൗകര്യങ്ങളും ഇൻവെസ്റ്റർ കണക്ഷനുകളും വലിയ സഹായമാണ്. നിങ്ങളുടെ ബിസിനസ് വളർത്താൻ ഇത് എങ്ങനെ ഉപയോഗിക്കാം?',
 cap_en='Incubators offer more than just funding. Access to labs and investor networks are valuable assets. Are you utilizing these non-monetary benefits?',
 cap_mg='Incubator ennu parayunnath fund mathramalla. Lab facilityum mentor supportum ellam valiya karyamanu. Ningal ithu upayogikkunnundo?')

duo('ibd062', 'grant_hunt', 'B', 'library', 'BIRAC BIG ഗ്രാന്റ്\nനേരിട്ട് അപേക്ഷിക്കാമോ?', [('A', 'wide', 'അനൂപേ, ബയോടെക് ഐഡിയക്ക് വേണ്ടി BIRAC BIG ഗ്രാന്റ് അപേക്ഷിക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് നേരിട്ട് പോർട്ടലിൽ പോയി ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'ഇല്ല, ഇത് പാർട്ണർ ഇൻകുബേറ്ററുകൾ വഴി മാത്രമേ അപേക്ഷിക്കാൻ പറ്റു.'), ('V', 'wide', 'അപ്പോൾ ആദ്യം ഒരു അംഗീകൃത ഇൻകുബേറ്ററെ കണ്ടെത്തണം അല്ലെ?')],
 'ഇൻകുബേറ്റർ വഴി\nമാത്രം അപേക്ഷിക്കുക', topics.CTAS['inc'][1], theme='new',
 cap_ml='ബയോടെക് ഇന്നൊവേഷനുകൾക്കുള്ള BIRAC BIG ഗ്രാന്റ് പാർട്ണർ ഇൻകുബേറ്ററുകൾ വഴിയാണ് ലഭിക്കുന്നത്. ശരിയായ ഇൻകുബേറ്ററെ കണ്ടെത്തുക എന്നതാണ് ആദ്യ പടി. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='The BIRAC BIG grant for biotech innovations is routed through partner incubators. Finding the right incubator is your first step. Do you want to know more about this?',
 cap_mg='Biotech idea ullavarkulla BIRAC BIG grant partner incubator vazhiyane kittuka. Aa list engane kandu pidikkum ennu ariyo?')

duo('ibd065', 'grant_received', 'A', 'office', 'ഗ്രാന്റ് കിട്ടിയിട്ടും\nബാങ്കിൽ പണം വന്നില്ലേ?', [('A', 'wide', 'രാഹുലേ, ഗ്രാന്റ് അംഗീകരിച്ചു, പക്ഷെ പണം അക്കൗണ്ടിൽ വരുന്നില്ല.'), ('V', 'V', 'നേഹ, യൂട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും റിപ്പോർട്ടും സമർപ്പിച്ചോ?'), ('A', 'A', 'ആദ്യ ഘട്ടം കഴിഞ്ഞാൽ അടുത്ത ഘട്ടം പണം കിട്ടാൻ ഇത് നിർബന്ധമാണ്.'), ('V', 'wide', 'ഓരോ ഘട്ടത്തിലും റിപ്പോർട്ട് നൽകിയാൽ മാത്രമേ പണം കൃത്യമായി കിട്ടു.')],
 'റിപ്പോർട്ടുകൾ നൽകൂ\nപണം കൃത്യമായി നേടൂ', topics.CTAS['inc'][1], theme='crm',
 cap_ml='ഗ്രാന്റ് തുക ഘട്ടം ഘട്ടമായാണ് ലഭിക്കുക. റിപ്പോർട്ടുകളും സർട്ടിഫിക്കറ്റുകളും കൃത്യസമയത്ത് നൽകിയാൽ മാത്രമേ അടുത്ത ഗഡു ലഭിക്കൂ. നിങ്ങളുടെ ഗ്രാന്റ് നടപടികൾ ഏത് ഘട്ടത്തിലാണ്?',
 cap_en='Grants are released in tranches. You must submit reports and certificates on time to receive the next installment. At what stage is your grant process?',
 cap_mg='Grant thuka ghattanthara mayane kittuka. Reports krithyamayi nalkunnundo? Ningalkku enthu samshayamund?')

duo('ibt066', 'incubator_offer', 'B', 'rooftop', '3 കാര്യം:\nഇൻകുബേറ്റർ കരാറിൽ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'ശ്യാമേ, ഇൻകുബേറ്റർ എഗ്രിമെന്റ് ഒപ്പിടാൻ വിളിച്ചിട്ടുണ്ട്, എന്തൊക്കെ നോക്കണം?'), ('V', 'V', 'ആര്യേ, ആദ്യം അവർ എത്ര ശതമാനം ഇക്വിറ്റി ചോദിക്കുന്നു എന്ന് നോക്കൂ.'), ('A', 'A', 'IP നിങ്ങളുടെ പേരിൽ തന്നെയാണോ എന്ന് ഉറപ്പ് വരുത്തണം.'), ('V', 'wide', 'പിന്നെ എക്സിറ്റ് നിയമങ്ങളും എക്സ്ക്ലൂസിവിറ്റിയും ശ്രദ്ധിക്കണം.')],
 'കരാർ ശ്രദ്ധിക്കൂ\nഅവകാശം സംരക്ഷിക്കൂ', topics.CTAS['inc'][0], theme='tip',
 cap_ml='ഇൻകുബേറ്റർ കരാറുകളിൽ ഒപ്പിടും മുൻപ് ഇക്വിറ്റി, IP ഉടമസ്ഥാവകാശം എന്നിവ കൃത്യമായി പരിശോധിക്കണം. നിങ്ങളുടെ ബിസിനസ് നിയന്ത്രണം നഷ്ടപ്പെടാതെ നോക്കാം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="Check equity and IP ownership carefully before signing incubation agreements. Ensure you don't lose control of your business. Want to know more?",
 cap_mg='Incubator agreement sign cheyyum munpu equityum IP ownershipum shraddhikkanam. Ningalude doubt comment cheyyu.')

toon('ibx13', 'incubator_offer', 'B', {'A': 'ആതിര', 'B': 'അപ്പൂപ്പൻ', 'C': 'അമൽ'}, 'ഇൻകുബേഷൻ എന്നാൽ\nപണം തരുന്ന\nഏർപ്പാടാണോ?', [('A', 'അപ്പൂപ്പേ, ഇൻകുബേറ്ററിൽ ചേർന്നാൽ ഉടനെ ഫണ്ട് കിട്ടുമെന്നാണല്ലോ ഞാൻ കരുതിയത്.'), ('B', 'അനഘേ, പല ഇൻകുബേറ്ററുകളും പണം തരാറില്ല, പകരം വർക്ക്സ്പേസും മെന്റർഷിപ്പും തരും.'), ('A', 'പിന്നെ ലാബ് ആക്സസും ക്ലൗഡ് ക്രെഡിറ്റും ഒക്കെ കിട്ടുമെന്നോ?'), ('B', 'അതെ, കൂടാതെ ലീഗൽ സഹായവും DPIIT സപ്പോർട്ട് ലെറ്ററും മാർക്കറ്റ് ആക്സസും ലഭിക്കും.')],
 {'title': 'ഇൻകുബേഷൻ നേട്ടങ്ങൾ', 'rows': [('പണത്തിന് പകരം', 'മറ്റ് സേവനങ്ങൾ'), ('ലഭിക്കുന്നത്', 'വർക്ക്സ്പേസ്, ലാബ്'), ('സഹായം', 'മെന്റർഷിപ്പ്, ലീഗൽ')], 'total': ('ലക്ഷ്യം', 'വളർച്ച')},
 ['പല ഇൻകുബേറ്ററുകളും പണം നൽകാതെ മറ്റ് സേവനങ്ങൾ നൽകുന്നു.', 'വർക്ക്സ്പേസ്, മെന്റർഷിപ്പ്, ലാബ് ആക്സസ് എന്നിവ പ്രയോജനപ്പെടുത്തുക.'],
 'പണമില്ലാത്ത ഇൻകുബേഷനിൽ നിന്നും\nവലിയ നേട്ടങ്ങൾ സ്വന്തമാക്കൂ', topics.CTAS['inc'][0], mentor='B', series='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര', ep=13, next='അടുത്തതായി ഏത് തരം ഇൻകുബേറ്ററുകൾ ഉണ്ടെന്ന് നോക്കാം', scene='office', theme='faq',
 cap_ml='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര, എപ്പിസോഡ് 13: ഇൻകുബേഷനും ഫണ്ടിംഗും തമ്മിലുള്ള വ്യത്യാസം എന്താണെന്ന് അറിയാമോ? പല ഇൻകുബേറ്ററുകളും നേരിട്ട് പണം നൽകാതെ മികച്ച സേവനങ്ങളാണ് നൽകുന്നത്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Athirayude Incubation Yathra, episode 13: Understanding incubation benefits beyond funding. Comment your questions below. Follow for the next episode.',
 cap_mg='Athirayude Incubation Yathra, episode 13: Incubation benefits summary. Comment cheyyu. Follow cheyyu.')

toon('ibx14', 'grant_hunt', 'B', {'A': 'ആതിര', 'B': 'അപ്പൂപ്പൻ', 'C': 'അമൽ'}, 'ഗ്രാന്റ് കിട്ടി;\nഎല്ലാം സ്വന്തം\nശമ്പളത്തിന് എടുക്കാമോ?', [('A', 'അമലേ, ഗ്രാന്റ് പണം കിട്ടിയിട്ടുണ്ട്, ഇനി ഇത് വെച്ച് ശമ്പളവും വാടകയും കൊടുക്കാമല്ലോ?'), ('B', 'ആതിരയേ, ഗ്രാന്റ് പണം ഉപയോഗിക്കുന്നതിൽ കർശനമായ നിയമങ്ങളും പരിമിതികളും ഉണ്ട്.'), ('A', 'എന്തൊക്കെയാണ് ആ പരിമിതികൾ എന്ന് ഒന്ന് പറയാമോ?'), ('B', 'സ്ഥാപകരുടെ ശമ്പളത്തിനോ വാടകയ്ക്കോ സാധാരണയായി ഗ്രാന്റ് തുക ഉപയോഗിക്കാൻ പാടില്ല.')],
 {'title': 'ഗ്രാന്റ് ഉപയോഗം', 'rows': [('ശ്രദ്ധിക്കുക', 'കർശന നിയമങ്ങൾ'), ('പരിമിതി', 'ശമ്പളം നൽകാനാവില്ല'), ('മറ്റൊന്ന്', 'വാടകയും ഒഴിവാക്കണം')], 'total': ('ഉപയോഗം', 'കൃത്യമായി ചെയ്യുക')},
 ['ഗ്രാന്റ് തുക ഉപയോഗിക്കാൻ കർശനമായ പരിമിതികൾ ഉണ്ട്.', 'സ്ഥാപകരുടെ ശമ്പളത്തിനും വാടകയ്ക്കും സാധാരണയായി ഗ്രാന്റ് ഉപയോഗിക്കരുത്.'],
 'ഗ്രാന്റ് തുക കൃത്യമായ\nനിബന്ധനകൾ അറിഞ്ഞ് മാത്രം\nഉപയോഗിക്കുക', topics.CTAS['inc'][1], mentor='B', series='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര', ep=14, next='പുതിയ വിവരങ്ങളുമായി വീണ്ടും കാണാം', scene='office', theme='faq',
 cap_ml='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര, എപ്പിസോഡ് 14: ഗ്രാന്റ് തുക എന്തിനൊക്കെ ഉപയോഗിക്കാം? ശമ്പളത്തിനും വാടകയ്ക്കും ഗ്രാന്റ് തുക ഉപയോഗിക്കാൻ കഴിയുമോ എന്ന് നോക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് മിസ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യൂ.',
 cap_en='Athirayude Incubation Yathra, episode 14: Rules on using grant money. Comment your questions below. Follow for the next episode.',
 cap_mg='Athirayude Incubation Yathra, episode 14: Grant usage rules. Comment cheyyu. Follow cheyyu.')

desk('ibk002', 'grant_hunt', 'A', 'ഗ്രാന്റ് കിട്ടിയാൽ\nഎല്ലാം ചെയ്യാമോ?', [('W', 'wide', 'വിദ്യ, ഗ്രാന്റ് കിട്ടിയ പണം കൊണ്ട് എനിക്ക് എന്ത് വേണമെങ്കിലും ചെയ്യാമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഗ്രാന്റ് തുക ചെലവഴിക്കുന്നതിന് ചില കർശനമായ നിബന്ധനകളുണ്ട്.'), ('W', 'close', 'എല്ലാ ആവശ്യങ്ങൾക്കും ഈ പണം ഉപയോഗിക്കാൻ പറ്റില്ലേ?'), ('K', 'panel:cross', 'ഫൗണ്ടറുടെ ശമ്പളത്തിനോ വാടകയ്ക്കോ സാധാരണയായി ഗ്രാന്റ് പണം ഉപയോഗിക്കാൻ പാടില്ല.'), ('K', 'wide', 'ലഭിക്കുന്ന തുക കൃത്യമായ ട്രഞ്ചുകളായാണ് ലഭിക്കുന്നത്, ഒപ്പം യുട്ടിലൈസേഷൻ സർട്ടിഫിക്കറ്റും വേണം.'), ('W', 'close', 'ചെലവഴించാത്ത ബാക്കി പണം ഞാൻ എന്ത് ചെയ്യണം?'), ('K', 'panel:bank', 'ചെലവഴിക്കാത്ത ബാക്കി തുക തിരികെ നൽകേണ്ടി വരും.'), ('K', 'panel:tick', 'മാത്രമല്ല, നിന്റെ സ്വന്തം മാർജിൻ മണിയും ഇതിനൊപ്പം ചേർക്കേണ്ടി വരാം.'), ('W', 'gag:shake', 'ഇത്രയും കണക്കുകളും വ്യവസ്ഥകളും പാലിക്കുന്നത് വലിയൊരു ജോലിയാണല്ലോ!'), ('K', 'wide', 'ശരിയായി പ്ലാൻ ചെയ്താൽ ഗ്രാന്റുകൾ ബിസിനസിന് വലിയ പിന്തുണയാകും.')],
 'ഗ്രാന്റ് വ്യവസ്ഥകൾ\nശ്രദ്ധിക്കുക', topics.CTAS['inc'][1], example='വിദ്യ', theme='faq', opener='certificate',
 cap_ml='സ്റ്റാർട്ടപ്പ് ഗ്രാന്റ് ലഭിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന വ്യവസ്ഥകൾ എന്തൊക്കെയാണ്? നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Know the rules, tranches, and restrictions when utilizing grant money.',
 cap_mg='startup grants utilisation certificates tranches')

