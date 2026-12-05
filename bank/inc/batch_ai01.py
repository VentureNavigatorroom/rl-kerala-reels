# inc: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ibd020', 'incubator_offer', 'B', 'office', 'പണം ഇല്ല, പക്ഷേ എന്ത് ലഭിക്കും?', [('A', 'wide', 'രാഹുലേ, ഇൻകുബേറ്റർ അപേക്ഷിച്ചു, പണം കിട്ടില്ലെന്ന് പേടി.'), ('V', 'V', 'നേഹ, പണം ഇല്ലെന്ന്, പിന്നെ എന്ത്?'), ('A', 'A', 'വർക്ക്സ്പേസ്, മെന്ററുകൾ, ലാബ്, ക്ലൗഡ് ക്രെഡിറ്റ്, നിയമ സഹായം എന്നിവ ലഭിക്കും.'), ('V', 'wide', 'പണം ഇല്ല, വളർച്ചക്ക് പിന്തുണ മാത്രം.')],
 'പണം ഇല്ല, പിന്തുണയുണ്ട്\nവളരൂ', topics.CTAS['inc'][0], theme='crm',
 cap_ml='ഇൻകുബേറ്ററിലെ നോൺ‑മണി സപ്പോർട്ടുകൾ നിങ്ങളുടെ ബിസിനസ് വളർച്ചയ്ക്ക് സഹായകമാണ്. വർക്ക്സ്പേസ്, മെന്റർ, ലാബ് എന്നിവ ലഭിക്കും. നിങ്ങൾക്ക് ഏത് സപ്പോർട്ട് ഏറ്റവും ആവശ്യമുണ്ട്?',
 cap_en='Non‑money support from incubators helps your business grow. You get workspace, mentors, lab access. Which support do you need most?',
 cap_mg='Incubator il non‑money support ningalude business valarnnu. Workspace, mentor, lab kittum. Evide support venam?')

duo('ibd022', 'lab_hardware', 'A', 'library', 'വെർച്വൽ ഇൻകുബേറ്റർ എവിടെ?', [('A', 'wide', 'അനൂപേ, ഫിസിക്കൽ സ്പേസ് ഇല്ല, ഇൻകുബേഷൻ എവിടെ?'), ('V', 'V', 'ഗ്രീഷ്മേ, വെർച്വൽ പ്രോഗ്രാം ഉണ്ട്!'), ('A', 'A', 'ഓൺലൈൻ മെന്ററിംഗ്, ഡിജിറ്റൽ ലാബ്, ക്ലൗഡ് ക്രെഡിറ്റ് എന്നിവ ലഭിക്കും.'), ('V', 'wide', 'ഇന്റർനെറ്റ് മാത്രം, തുടങ്ങാം.')],
 'വെർച്വൽ ആണെങ്കിലും ഫലപ്രദം\nപങ്കെടുക്കൂ', topics.CTAS['inc'][1], theme='new',
 cap_ml='വെർച്വൽ ഇൻകുബേറ്ററുകൾ ഫിസിക്കൽ സ്ഥലം ഇല്ലാതെ മെന്ററിംഗ്, ഡിജിറ്റൽ ലാബ്, ക്ലൗഡ് ക്രെഡിറ്റ് പോലുള്ള സപ്പോർട്ട് നൽകുന്നു. ഇന്റർനെറ്റ് ബന്ധം മാത്രം മതിയാകും. നിങ്ങൾക്ക് വെർച്വൽ ഇൻകുബേഷൻ പരീക്ഷിക്കാനുണ്ടോ?',
 cap_en='Virtual incubators provide support like mentoring, digital labs, and cloud credits without a physical space. Only an internet connection is needed. Would you try a virtual incubation?',
 cap_mg='Virtual incubator il physical space venda, mentor, digital lab, cloud credit kittum. Internet connection mathi. Nee virtual incubation try cheyyumo?')

duo('ibd023', 'grant_received', 'B', 'rooftop', 'ഗ്രാന്റ് ചെലവിൽ ശമ്പളം അനുവദിക്കില്ല', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് ലഭിച്ചു, ശമ്പളം നൽകാൻ ആലോചിച്ചു.'), ('V', 'V', 'ആര്യേ, ശമ്പളം പെയ്മെന്റ് ചെയ്യാമോ?'), ('A', 'A', 'ഗ്രാന്റ് സാധാരണയായി ശമ്പളമോ വാടകയോ അനുവദിക്കുന്നില്ല.'), ('V', 'wide', 'മാർജിൻ മണി, ട്രാൻചുകൾ മാത്രം ഉപയോഗിക്കുക.')],
 'ഗ്രാന്റ് നിയന്ത്രിതം\nമാർജിൻ മണി മാത്രം', topics.CTAS['inc'][1], theme='faq',
 cap_ml='ഗ്രാന്റുകൾ സാധാരണയായി ശമ്പളമോ വാടകയോ ഉൾപ്പെടുന്ന ചെലവുകൾക്കായി ഉപയോഗിക്കാൻ അനുവദിക്കുന്നില്ല. അവ മാർജിൻ മണി, ട്രാൻച് അടിസ്ഥാനത്തിൽ ഉപയോഗിക്കണം. നിങ്ങളുടെ ഗ്രാന്റ് ഉപയോഗം എങ്ങനെ പ്ലാൻ ചെയ്യുന്നു?',
 cap_en='Grants usually cannot be used for salary or rent expenses. They should be used for margin money and tranche‑based costs. How are you planning to use your grant?',
 cap_mg='Grant salary allenkil rent use cheyyilla. Margin money, tranche basis il use cheyyuka. Nee grant evide use cheyyum?')

duo('ibd024', 'grant_hunt', 'B', 'metro', 'ഇൻകുബേറ്റർ വഴി സ്കീം കണ്ടെത്താം?', [('A', 'wide', 'കിരണേ, എന്തെങ്കിലും സ്കീം കിട്ടാനായി ഇൻകുബേറ്റർ ചേർന്നു.'), ('V', 'V', 'അഞ്ജലീ, എല്ലാ സ്കീം അവിടെ നിന്നോ?'), ('A', 'A', 'ചില ഗ്രാന്റുകൾ, DPIIT അപേക്ഷകൾ, നിധി-പ്രയാസ് തുടങ്ങിയവ ഇൻകുബേറ്റർ വഴിയാണ്.'), ('V', 'wide', 'ഇൻകുബേറ്റർ വഴി അവസരങ്ങൾ തുറക്കൂ.')],
 'ഇൻകുബേറ്റർ = വഴികാട്ടി\nപുതിയ സ്കീം കണ്ടെത്തൂ', topics.CTAS['inc'][1], theme='new',
 cap_ml='ഇൻകുബേറ്ററുകൾ ചില ഗ്രാന്റുകൾ, DPIIT അപേക്ഷ, നിധി‑പ്രയാസ് തുടങ്ങിയ സ്കീം വിവരങ്ങൾ നൽകുന്നു. അതിലൂടെ നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന് അനുയോജ്യമായ അവസരങ്ങൾ കണ്ടെത്താം. നിങ്ങൾക്ക് ഏത് സ്കീം ആവശ്യമാണെന്ന് അറിയാമോ?',
 cap_en='Incubators provide information on certain grants, DPIIT applications, and schemes like NIDHI‑PRAYAS. This helps you find suitable opportunities for your startup. Do you know which scheme you need?',
 cap_mg='Incubatorgal grants, DPIIT application, NIDHI‑PRAYAS scheme info provide cheyyum. Startupinu suitable opportunities kandupidikkam. Nee evide scheme venam?')

duo('ibt025', 'incubator_offer', 'B', 'home', '3 കാര്യം: ഇൻകുബേറ്റർ എഗ്രിമെന്റ്', [('A', 'wide', 'അരുണേ, ഇൻകുബേറ്റർ എഗ്രിമെന്റ് ഒപ്പിടാൻ ഭയമുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, എന്താണ് പ്രധാനമായി പരിശോധിക്കേണ്ടത്?'), ('A', 'A', 'ഇക്വിറ്റി %, IP ഉടമസ്ഥത, എക്സ്ക്ലൂസീവ്, ലോക്ക്‑ഇൻ, ക്ലോബ്\u200cബാക്ക്.'), ('V', 'wide', 'വായിച്ചു, ഉറപ്പോടെ ഒപ്പിടൂ.')],
 'എഗ്രിമെന്റ് വായിക്കുക\nഅവകാശങ്ങൾ സംരക്ഷിക്കുക', topics.CTAS['inc'][0], theme='tip',
 cap_ml='ഇൻകുബേറ്റർ എഗ്രിമെന്റ് ഒപ്പിടുമ്പോൾ ഇക്വിറ്റി ശതമാനം, IP ഉടമസ്ഥത, എക്സ്ക്ലൂസീവ് അവകാശം, ലോക്ക്‑ഇൻ, ക്ലോബ്\u200cബാക്ക് എന്നിവ ശ്രദ്ധിക്കുക. കരാർ സൂക്ഷ്മമായി വായിക്കുക. നിങ്ങൾക്ക് ഏത് നിബന്ധന കൂടുതൽ പ്രധാനമാണ്?',
 cap_en='When signing an incubator agreement, watch the equity percentage, IP ownership, exclusivity rights, lock‑in and clawback clauses. Read the contract carefully. Which condition matters most to you?',
 cap_mg='Incubator agreement sign cheyyumbo equity %, IP ownership, exclusivity, lock‑in, clawback nokkuka. Contract nannayi vayikuka. Ningalude important condition evide?')

toon('ibx09', 'incubator_offer', 'B', {'A': 'ആതിര', 'B': 'അപ്പൂപ്പൻ', 'C': 'അമൽ'}, 'സ്കീം തുറന്നോ?\nഅറിയാൻ എന്ത് ചെയ്യണം?', [('A', 'അപ്പൂപ്പാ, ഈ ഗ്രാന്റ് സ്കീം ഒക്കെ ഇപ്പോൾ തുറന്നിട്ടുണ്ടോ എന്ന് എങ്ങനെ അറിയാം?'), ('B', 'അനഘേ, എപ്പോഴും ഔദ്യോഗിക പോർട്ടലിൽ ലൈവ് കോൾ നോക്കി മാത്രം ഉറപ്പിക്കുക.'), ('A', 'പഴയ വിവരങ്ങൾ വെച്ച് അപേക്ഷിച്ചാൽ പ്രശ്നമാകുമോ?'), ('B', 'തീർച്ചയായും, പഴയ ലിങ്കുകൾ നോക്കാതെ പുതിയ കാൾ വന്നോ എന്ന് പരിശോധിക്കുക.')],
 {'title': 'സ്കീം പരിശോധന', 'rows': [('പരിശോധന', 'ഔദ്യോഗിക പോർട്ടൽ'), ('ശ്രദ്ധിക്കുക', 'ലൈവ് കോൾ മാത്രം'), ('ഒഴിവാക്കുക', 'പഴയ വിവരങ്ങൾ')], 'total': ('ഉറപ്പ്', 'തത്സമയ സ്ഥിരീകരണം')},
 ['ഔദ്യോഗിക പോർട്ടലിൽ ലൈവ് കോൾ മാത്രം നോക്കുക.', 'പഴയ വിവരങ്ങൾ വെച്ച് അപേക്ഷിക്കാതിരിക്കുക.'],
 'ശരിയായ സമയം നോക്കി അപേക്ഷിക്കുക.\nതട്ടിപ്പുകളിൽ വീഴാതിരിക്കുക.', topics.CTAS['inc'][1], mentor='B', series='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര', ep=9, next='അടുത്ത സീസൺ', scene='office', theme='faq',
 cap_ml='ആതിരയുടെ ഇൻകുബേഷൻ യാത്ര, എപ്പിസോഡ് 9: ഒരു സ്കീം തുറന്നിട്ടുണ്ടോ എന്ന് എങ്ങനെ പരിശോധിക്കാമെന്ന് നോക്കാം. ഔദ്യോഗിക പോർട്ടലുകൾ മാത്രം ആശ്രയിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Athirayude Incubation Yathra, episode 9: How to check if a scheme is currently open using live calls. Always rely on official portals. Comment below!',
 cap_mg='Athirayude Incubation Yathra, episode 9: Oru scheme thurannittundo enn engane check cheyyam. Official portal mathram nokkuka. Comment cheyyoo SCHEME.')

