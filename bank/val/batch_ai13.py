# val: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('qvd070', 'raising_round', 'A', 'office', 'ഇൻവെസ്റ്റർ വരുന്നു,\nകമ്പനിയുടെ മൂല്യം എങ്ങനെ\nകണക്കാക്കും?', [('A', 'wide', 'രാഹുലേ, നമ്മുടെ സ്റ്റാർട്ടപ്പിൽ പണം ഇറക്കാൻ ഒരു ഇൻവെസ്റ്റർ വരുന്നുണ്ട്.'), ('V', 'V', 'നേഹ, നല്ല കാര്യമാണല്ലോ, പക്ഷെ കമ്പനിയുടെ വാല്യൂ എങ്ങനെ നിശ്ചയിക്കും?'), ('A', 'A', 'പ്രൊജക്ഷനും മാർക്കറ്റും വെച്ച് CA ഒരു റിപ്പോർട്ട് നൽകും.'), ('V', 'wide', 'ശരിയായ വാല്യൂ അറിഞ്ഞാൽ മാത്രമേ ഷെയർ കൊടുക്കാവൂ.')],
 'ഇൻവെസ്റ്റ്മെന്റിന് മുൻപ്\nവാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കൂ', topics.CTAS['val'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിൽ ഇൻവെസ്റ്റർ വരുമ്പോൾ കമ്പനിയുടെ മൂല്യം കൃത്യമായി അറിഞ്ഞിരിക്കണം. പ്രൊജക്ഷനുകൾ വെച്ച് ഒരു റിപ്പോർട്ട് തയ്യാറാക്കുന്നത് വഴി നിങ്ങൾക്ക് കൃത്യമായ ചർച്ചകൾ നടത്താം. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് എന്ത് സംശയമാണ് ഉള്ളത്?',
 cap_en="Knowing your company's value is crucial before talking to investors. A valuation report based on projections helps in fair negotiations. What are your doubts regarding this process?",
 cap_mg='Ningalude startup-il investor varumbol company value krithyamayi arinjirikkanam. Projections vechu oru report thayyarakkunnath vazhi nalla reethiyil samsarikkan pattum. Ithinekkurichu ningalkku enthu samshayam aanu ullath?')

duo('qvd072', 'share_transfer', 'A', 'library', 'ഷെയർ ട്രാൻസ്ഫർ\nചെയ്യുമ്പോൾ പഴയ\nറിപ്പോർട്ട് മതിയോ?', [('A', 'wide', 'അനൂപേ, കഴിഞ്ഞ വർഷത്തെ വാല്യുവേഷൻ റിപ്പോർട്ട് കൈവശമുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ ഷെയർ ട്രാൻസ്ഫർ ചെയ്യാൻ അത് ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ഇല്ല, റിപ്പോർട്ട് ഒരു നിശ്ചിത കാലയളവ് വരെ മാത്രമേ നടപ്പുള്ളൂ.'), ('V', 'wide', 'പുതിയ തീയതി വെച്ച് വാല്യുവേഷൻ പുതുക്കേണ്ടി വരും.')],
 'ഓരോ ആവശ്യത്തിനും\nപുതിയ റിപ്പോർട്ട് വേണം', topics.CTAS['val'][0], theme='faq',
 cap_ml='വാല്യുവേഷൻ റിപ്പോർട്ടുകൾക്ക് കാലാവധി ഉണ്ടെന്ന് പലരും മറന്നുപോകുന്നു. ഓരോ തവണ ഷെയർ കൈമാറുമ്പോഴും പുതിയ റിപ്പോർട്ട് എടുക്കുന്നതാണ് സുരക്ഷിതം. നിങ്ങൾക്ക് ഇതിനെക്കുറിച്ച് കൂടുതൽ സംശയമുണ്ടോ?',
 cap_en='Many forget that valuation reports have a validity period. It is safer to get a fresh report during every share transfer. Do you have more doubts about this?',
 cap_mg='Valuation reportukalkku kalavadhi undennu palarum marannu pokunnu. Oro thavanayum puthiya report edukunnathaanu nallath. Ningalkku ithinekkurichu kooduthal samshayamundo?')

duo('qvd073', 'raising_round', 'A', 'home', 'വരുമാനം ഇല്ലാത്ത\nസ്റ്റാർട്ടപ്പിന് എങ്ങനെ\nമൂല്യം കണ്ടെത്തും?', [('A', 'wide', 'അരുണേ, നമ്മുടെ കമ്പനിയിൽ ഇപ്പോൾ വരുമാനം ഒന്നുമില്ലല്ലോ.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എങ്ങനെ നമ്മൾ വാല്യുവേഷൻ റിപ്പോർട്ട് ഉണ്ടാക്കും?'), ('A', 'A', 'ഭാവിയിലെ ബിസിനസ് മോഡലും പ്രൊജക്ഷനും ഇതിനായി നോക്കാം.'), ('V', 'wide', 'തുടക്കക്കാർക്ക് ഇത് ഇൻവെസ്റ്റർ ചർച്ചകൾക്ക് സഹായമാകും.')],
 'ഐഡിയയുടെ മൂല്യവും\nകണക്കാക്കാൻ സാധിക്കും', topics.CTAS['val'][1], theme='new',
 cap_ml='വരുമാനം തുടങ്ങാത്ത സ്റ്റാർട്ടപ്പുകൾക്കും അവയുടെ ബിസിനസ് മോഡൽ വെച്ച് മൂല്യം കണക്കാക്കാം. ഇത് ഇൻവെസ്റ്റർമാരുമായി സംസാരിക്കാൻ നിങ്ങളെ സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ് ഐഡിയയെക്കുറിച്ച് ഞങ്ങളോട് ചോദിക്കൂ.',
 cap_en='Even pre-revenue startups can be valued based on their business model and potential. This helps in investor pitches. Ask us about your business idea.',
 cap_mg='Varumanam thudangatha startup-ukalkkum business model vechu value nishchayikkan pattum. Ith investor pitch-inu sahayikkum. Ningalude business idea-ye kurichu njanggalodu chothikkoo.')

duo('qvt074', 'share_transfer', 'B', 'office', '3 കാര്യങ്ങൾ:\nവാല്യുവേഷൻ റിപ്പോർട്ട്\nആവശ്യം വരുന്നിടം', [('A', 'wide', 'രാഹുലേ, എപ്പോഴൊക്കെയാണ് ഒരു വാല്യുവേഷൻ റിപ്പോർട്ട് എടുക്കേണ്ടത്?'), ('V', 'V', 'നേഹ, പുതിയ നിക്ഷേപം സ്വീകരിക്കുമ്പോൾ ഇത് നിർബന്ധമാണ്.'), ('A', 'A', 'ഷെയറുകൾ കൈമാറുമ്പോഴോ പാർട്ണർ മാറുമ്പോഴോ വേണം.'), ('V', 'wide', 'മെർജറുകൾ നടക്കുമ്പോഴും കൃത്യമായ റിപ്പോർട്ട് ആവശ്യമാണ്.')],
 'കൃത്യമായ കണക്ക്\nബിസിനസ് സുരക്ഷയാണ്', topics.CTAS['val'][0], theme='tip',
 cap_ml='ബിസിനസ് വളർച്ചയുടെ ഓരോ ഘട്ടത്തിലും വാല്യുവേഷൻ റിപ്പോർട്ട് ആവശ്യമായി വരാം. നിക്ഷേപം, ഷെയർ ട്രാൻസ്ഫർ, മെർജർ എന്നിവ അതിൽ ചിലതാണ്. കൂടുതൽ വിവരങ്ങൾക്കായി താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Valuation reports are needed at various stages of business growth like investment, share transfer, or mergers. Comment below for more information.',
 cap_mg='Business valarchayude oro ghattathilum valuation report aavashyamayi varam. Investment, share transfer, merger enniva athil chilathaanu. Kooduthal vivarangalkkayi comment cheyyoo.')

desk('qvk001', 'partner_exit', 'A', 'പാർട്ണർ പുറപ്പെടുമ്പോൾ\nവാല്യുവേഷൻ വേണോ?', [('W', 'wide', 'കമ്പനിയിലെ പാർട്ണർ മാറുമ്പോൾ വാല്യുവേഷൻ കണക്കാക്കേണ്ട ആവശ്യം ഉണ്ടോ?'), ('K', 'react:mouth', 'തീർച്ചയായും ഉണ്ട്! അല്ലാതെ തുക നിശ്ചയിച്ചാൽ പിന്നീട് തർക്കമുണ്ടാകും.'), ('W', 'close', 'അപ്പോൾ എങ്ങനെയാണ് അവരുടെ വിഹിതം സമയത്ത് നൽകേണ്ടത്?'), ('K', 'panel:handshake', 'ആകാശ് തന്റെ ബിസിനസ് പാർട്ണർ പിരിഞ്ഞപ്പോൾ ആദ്യം ചെയ്തത് വാല്യുവേഷൻ ആണ്.'), ('K', 'panel:split', 'റിപ്പോർട്ട് പ്രകാരം കൃത്യമായ തുക നൽകി അവർ സമാധാനപരമായി വേർപിരിഞ്ഞു.'), ('W', 'think:laptop', 'വാല്യുവേഷൻ റിപ്പോർട്ടിന് എത്ര കാലാവധിയുണ്ടാകും?'), ('K', 'panel:calendar', 'സാധാരണയായി വാല്യുവേഷൻ റിപ്പോർട്ടുകൾ ഏതാനും മാസത്തേക്ക് മാത്രമാണ് കണക്കാക്കുന്നത്.'), ('K', 'panel:notice', 'ബിസിനസ് മാറുമ്പോൾ അതിനനുസരിച്ച് പുതിയ റിപ്പോർട്ട് തയ്യാറാക്കണം.'), ('W', 'gag:shake', 'ശരിയായ കണക്കില്ലെങ്കിൽ വലിയ പ്രശ്നമാകുമായിരുന്നു!'), ('K', 'wide', 'നിങ്ങൾക്ക് എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ റീൽ ചെയ്യും.')],
 'പാർട്ണർ എക്സിറ്റിന്\nവാല്യുവേഷൻ വേണം', topics.CTAS['val'][1], example='ആകാശ്', theme='new', opener='office',
 cap_ml='ബിസിനസ് പാർട്ണർമാർ പിരിഞ്ഞുപോകുമ്പോൾ ഷെയറുകളുടെ യഥാർത്ഥ മൂല്യം അറിയാൻ വാല്യുവേഷൻ റിപ്പോർട്ട് വേണം. റിപ്പോർട്ടുകൾക്ക് നിശ്ചിത കാലാവധി മാത്രമേയുള്ളൂ. നിങ്ങൾക്ക് എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ റീൽ ചെയ്യും.',
 cap_en='Valuation is required when a partner exits to determine fair share value. Valuation reports are time-bound. Comment your questions below for our next reels.',
 cap_mg='Business partner maarumbol share value ariyan valuation report avasyamaanu. Ningalude doubts comment cheyyoo.')

