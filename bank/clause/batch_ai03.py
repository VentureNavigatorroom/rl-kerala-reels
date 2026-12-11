# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld033', 'late_payment', 'B', 'library', 'നാല് മാസമായി പണം കിട്ടിയില്ല.', [('A', 'wide', 'അനൂപേ, ബില്ല് കൊടുത്ത് മാസങ്ങൾ കഴിഞ്ഞു, പണം വന്നില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ പണം തരുന്ന തീയതി എഴുതിയിരുന്നോ?'), ('A', 'A', 'ചെറുകിട സപ്ലയർമാരുടെ പണം നിശ്ചിത ദിവസത്തിനകം നൽകണം.'), ('V', 'wide', 'വൈകിയാൽ നിയമപ്രകാരം അധിക തുക ഈടാക്കാം.')],
 'കൃത്യമായ തീയതി\nകരാറിൽ ഉണ്ടാകണം.', topics.CTAS['clause'][1], theme='faq',
 cap_ml='സപ്ലയർമാർക്കുള്ള പണം നൽകേണ്ട അവസാന തീയതി കരാറിൽ വ്യക്തമാക്കണം. വൈകിയാൽ നിയമപരമായ പലിശ ബാധകമാണ്. ഈ വിവരം സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make sure your payment terms are clear to avoid delayed payments. Send this to a brother in business.',
 cap_mg='Payment terms clear alla enkil business il cash flow issue varum. Send this to a friend starting a business.')

duo('cld034', 'about_to_sign', 'A', 'rooftop', 'ഒപ്പിടും മുൻപ് ഈ വരി നോക്കൂ.', [('A', 'wide', 'ശ്യാമേ, പെട്ടെന്ന് പണി നിർത്താൻ ഒരുവരി കരാറിലുണ്ട്.'), ('V', 'V', 'ആര്യേ, ചെയ്ത ജോലിയുടെ പണം പോലും കിട്ടില്ലേ?'), ('A', 'A', 'ഇത്തരം വ്യവസ്ഥകൾ കമ്പനിയെ പ്രതികൂലമായി ബാധിക്കും.'), ('V', 'wide', 'കരാർ ഒപ്പിടും മുൻപ് ഓരോ വാക്കും വായിക്കണം.')],
 'ഒപ്പിടും മുൻപ്\nവായിച്ചു നോക്കൂ.', topics.CTAS['clause'][1], theme='new',
 cap_ml='ഒരു വശത്തുമാത്രമുള്ള കരാർ വ്യവസ്ഥകൾ ബിസിനസിന് വലിയ നഷ്ടം ഉണ്ടാക്കാം. ഒപ്പിടും മുൻപ് എല്ലാം ശ്രദ്ധയോടെ വായിക്കുക.',
 cap_en='Watch out for one-sided termination clauses before signing any business agreement.',
 cap_mg='One sided termination clauses sign cheyyum munpu check cheyyuka.')

duo('cld036', 'lease_franchise', 'B', 'beach', 'കട പൂട്ടി ഇറങ്ങിയാലും വാടക വേണം.', [('A', 'wide', 'നിഖിലേ, ലോക്ക്-ഇൻ കാലയളവിൽ കട ഒഴിഞ്ഞു.'), ('V', 'V', 'ദിവ്യേ, ബാക്കി മാസങ്ങളിലെ വാടകയും നൽകേണ്ടി വരുമോ?'), ('A', 'A', 'കരാറിലെ ഈ വ്യവസ്ഥ പലരെയും കുടുക്കാറുണ്ട്.'), ('V', 'wide', 'വാടക കരാർ ഒപ്പിടും മുൻപ് വ്യവസ്ഥകൾ നോക്കണം.')],
 'ലോക്ക്-ഇൻ വ്യവസ്ഥ\nശ്രദ്ധയോടെ വായിക്കുക.', topics.CTAS['clause'][1], theme='faq',
 cap_ml='വാടക കരാറിലെ ലോക്ക്-ഇൻ കാലയളവും ഡെപ്പോസിറ്റ് തിരികെ ലഭിക്കുന്ന വ്യവസ്ഥകളും വ്യക്തമായി മനസ്സിലാക്കുക.',
 cap_en='Check lease lock-in periods and deposit refund terms before signing rent agreements.',
 cap_mg='Rent agreement il lock in period um deposit terms um check cheyyuka.')

toon('clx09', 'dev_contract', 'B', {'A': 'ഷെറിൻ', 'B': 'അപ്പൂപ്പൻ'}, 'സോഫ്റ്റ്\u200cവെയർ പണിതു കൊടുത്തു\nആപ്പ് കോഡ് ആരുടെ?', [('A', 'ഷെറിൻ: ആപ്പ് വിട്ടു കൊടുത്തു. പക്ഷേ സോഴ്സ് കോഡ് കയ്യിലില്ലെന്ന് ക്ലയന്റ് പറയുന്നു.'), ('B', 'അപ്പൂപ്പൻ: പണം കൊടുത്തു തീർക്കുമ്പോൾ സോഴ്സ് കോഡും അതിന്റെ പൂർണ്ണ അവകാശവും കമ്പനിക്ക് നൽകണം.'), ('A', 'ഷെറിൻ: കോഡ് വെണ്ടറുടെ കയ്യിൽ തന്നെയായാൽ എന്താണ് കുഴപ്പം?'), ('B', 'അപ്പൂപ്പൻ: മറ്റൊരാളെ വെച്ച് ആപ്പ് മാറ്റാനോ പുതുക്കാനോ പറ്റില്ല. പണം പൂർണ്ണമായി തന്നാൽ അവകാശം വാങ്ങുക.')],
 {'title': 'ഐപി അവകാശം', 'rows': [('പൂർണ്ണ പണം', 'നൽകുക'), ('സോഴ്സ് കോഡ്', 'കമ്പനിയുടേത്'), ('അവകാശം', 'കൈമാറുക')], 'total': ('വെണ്ടർ', 'ഒഴിവാക്കുക')},
 ['പണം പൂർണ്ണമായി നൽകുമ്പോൾ സോഴ്സ് കോഡ് കമ്പനിക്ക് കൈമാറണം.', 'ഐപി അവകാശം വെണ്ടറുടെ കയ്യിൽ വെക്കാതിരിക്കുക.'],
 'കോഡ് നിങ്ങളുടെ കൈകളിൽ തന്നെയാകണം\nഅവകാശം മറ്റൊരാൾക്ക് കൊടുക്കരുത്', topics.CTAS['clause'][0], mentor='B', series='ഷെറിന്റെ കരാർ പാഠങ്ങൾ', ep=9, next='അറിയാതെ ഒപ്പിട്ടു പോകുന്ന ഓട്ടോ-റിന്യൂവൽ', scene='shop', theme='faq',
 cap_ml='ഷെറിന്റെ കരാർ പാഠങ്ങൾ, എപ്പിസോഡ് 9: സോഫ്റ്റ്\u200cവെയർ വികസിപ്പിച്ച ശേഷം കോഡ് കിട്ടിയില്ലെങ്കിൽ ബിസിനസ് സ്തംഭിക്കും. പണം നൽകിയാൽ സോഴ്സ് കോഡ് കമ്പനിക്ക് കിട്ടണം. കരാർ ഒപ്പിടും മുൻപ് ഇത് ശ്രദ്ധിക്കാറുണ്ടോ? കൂടുതൽ അറിയാൻ CLAUSE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Sherin's Contract Lessons, episode 9: Software IP and source code ownership after payment. Do you check these clauses before signing? Comment CLAUSE to know more.",
 cap_mg="Sherin's contract lessons, episode 9: Software source code ownershipinte pattanam kollam. Comment CLAUSE cheyyu.")

toon('clx10', 'dev_contract', 'B', {'A': 'ഷെറിൻ', 'B': 'അപ്പൂപ്പൻ'}, 'അറിയിപ്പില്ലാതെ നീണ്ടുപോകുന്ന കരാർ\nപുതുക്കൽ കുരുക്ക്', [('A', 'ഷെറിൻ: ഒരു വർഷം കഴിഞ്ഞിട്ടും കരാർ തനിയെ പുതുങ്ങി എന്ന് ക്ലയന്റ് പറയുന്നു.'), ('B', 'അപ്പൂപ്പൻ: വലിയ നോട്ടിസ് കാലാവതിയുള്ള ഓട്ടോ-റിന്യൂവൽ വ്യവസ്ഥകൾ കരാറിൽ ഉണ്ടാകാം.'), ('A', 'ഷെറിൻ: ഇത് മാറ്റാൻ എന്ത് ചെയ്യണം അപ്പൂപ്പൻ?'), ('B', 'അപ്പൂപ്പൻ: കൃത്യമായ നോട്ടിസ് നൽകി അവസാനിപ്പിക്കാനുള്ള വകുപ്പ് എഴുതി ചേർക്കുക.')],
 {'title': 'ഓട്ടോ-റിന്യൂവൽ', 'rows': [('കാലാവധി', 'ശ്രദ്ധിക്കുക'), ('നോട്ടിസ്', 'നൽകുക'), ('പുതുക്കൽ', 'ഒഴിവാക്കുക')], 'total': ('വ്യവസ്ഥ', 'വായിക്കുക')},
 ['വലിയ നോട്ടിസ് കാലാവതിയുള്ള ഓട്ടോ-റിന്യൂവൽ വ്യവസ്ഥകൾ ഒഴിവാക്കുക.', 'കരാർ അവസാനിക്കുന്ന തീയതിയും അറിയിപ്പും മുൻകൂട്ടി ഉറപ്പാക്കുക.'],
 'അറിയിപ്പില്ലാതെ കരാർ നീളരുത്\nവ്യവസ്ഥകൾ കൃത്യമായി വായിക്കുക', topics.CTAS['clause'][1], mentor='B', series='ഷെറിന്റെ കരാർ പാഠങ്ങൾ', ep=10, next='കരാറിലെ രഹസ്യ വരികൾ', scene='shop', theme='faq',
 cap_ml='ഷെറിന്റെ കരാർ പാഠങ്ങൾ, എപ്പിസോഡ് 10: ഓട്ടോ-റിന്യൂവൽ ക്ലോസുകൾ ബിസിനസിനെ അറിവില്ലാതെ ബന്ധിപ്പിക്കാം. നോട്ടിസ് കാലാവധി കൃത്യമായി പരിശോധിക്കൂ. ഈ റെഡ് ഫ്ലാഗുകൾ ശ്രദ്ധിക്കാറുണ്ടോ? REDFLAG എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Sherin's Contract Lessons, episode 10: Watch out for auto-renewal clauses and notice periods in your contracts. Spot the red flags. Comment REDFLAG.",
 cap_mg="Sherin's contract lessons, episode 10: Auto-renewal clausesine patti ariyan REDFLAG enn comment cheyyu.")

desk('clk005', 'about_to_sign', 'A', 'ഡെഡ്\u200dലൈൻ ഇല്ലാത്ത കരാർ\nപൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, ഡെഡ്\u200dലൈൻ ഇല്ലാത്ത കരാർ ഒപ്പിട്ടാൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പരിഹാരം നീ തന്നെ കണ്ടെത്തണം.'), ('W', 'close', 'എന്ത് പരിഹാരം? പണം തരാൻ അവർക്ക് ഇഷ്ടമുള്ള സമയമെടുക്കില്ലേ?'), ('K', 'panel:calendar', 'ആയിഷ തൻ്റെ കരാറിൽ കൃത്യമായ തീയതികൾ ചേർത്തു.'), ('K', 'panel:tick', 'സപ്ലയർമാർക്ക് പണം നൽകാൻ നിയമപരമായ സമയപരിധിയുണ്ട്.'), ('W', 'think:laptop', 'കരാറിൽ എഴുതി വെച്ചില്ലെങ്കിലും നിയമം സഹായിക്കുമോ?'), ('K', 'panel:notice', 'വൈകിയാൽ ഉയർന്ന നിരക്കിൽ പലിശ ഈടാക്കാൻ കഴിയും.'), ('K', 'panel:shield', 'എല്ലാ കാര്യങ്ങളും രേഖാമൂലം വെക്കുന്നത് സുരക്ഷയാണ്.'), ('W', 'gag:papers', 'ശരി, ഇനിമുതൽ ഓരോ ചെറിയ കാര്യവും ചേർക്കാം!'), ('K', 'react:laugh', 'അതാണ് നല്ലത്, വ്യക്തതയുള്ള കരാർ സുരക്ഷിതമാണ്.'), ('W', 'close', 'തീർച്ചയായും, ഇനി ശ്രദ്ധിക്കാം.')],
 'വ്യക്തതയുള്ള കരാർ\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['clause'][1], example='ആയിഷ', theme='faq', opener='docs',
 cap_ml='കരാറിൽ ഡെഡ്\u200dലൈൻ ഇല്ലാതിരുന്നാൽ പണം വൈകാം. നിയമപരമായ വ്യവസ്ഥകൾ അറിഞ്ഞിരിക്കുക.',
 cap_en='Missing deadlines in agreements can delay payments. Know the legal payment terms.',
 cap_mg='ഡെഡ്\u200dലൈൻ ഇല്ലാത്ത കരാർ അപകടമാണ്.')

desk('clk006', 'dev_contract', 'A', 'സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ്?', [('W', 'wide', 'സത്യം പറ, സോഴ്സ് കോഡ് കിട്ടിയില്ലെങ്കിൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പണം നൽകുമ്പോൾ തന്നെ കോഡ് കൈമാറണം.'), ('W', 'close', 'ഡെവലപ്പർ കോഡ് തടഞ്ഞുവെച്ചാൽ എന്ത് ചെയ്യും?'), ('K', 'panel:certificate', 'അഞ്ജന തന്റെ കരാറിൽ പണം നൽകിയാൽ ഉടൻ ഐപി കൈമാറാൻ എഴുതി.'), ('K', 'panel:approved', 'പണമടവ് കഴിഞ്ഞാൽ എല്ലാ അവകാശങ്ങളും നിനക്ക് ലഭിക്കും.'), ('W', 'think:docs', 'സ്കോപ്പ് കൃത്യമായി എഴുതിയില്ലെങ്കിൽ പ്രശ്നമാകില്ലേ?'), ('K', 'wide', 'എന്ത് നിർമ്മിക്കണം എന്ന് വ്യക്തത ഇല്ലാതിരുന്നാൽ തർക്കങ്ങളാകാം.'), ('K', 'panel:shield', 'അതുകൊണ്ട് എല്ലാ ഡെലിവറബിൾസും കരാറിൽ ഉൾപ്പെടുത്തുക.'), ('W', 'gag:papers', 'എല്ലാം ഒന്നുകൂടി പരിശോധിക്കണം, ഒപ്പിടും മുൻപ് ശ്രദ്ധിക്കാം!'), ('K', 'react:laugh', 'കൃത്യമായ വ്യവസ്ഥകൾ വെച്ചാൽ ബിസിനസ് സുരക്ഷിതമാക്കാം.'), ('W', 'close', 'ശരി, ശ്രദ്ധിക്കാം.')],
 'സോഴ്സ് കോഡ് കൈമാറ്റം\nകരാറിൽ വ്യക്തമാക്കുക', topics.CTAS['clause'][1], example='അഞ്ജന', theme='faq', opener='laptop',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ ഡെവലപ്\u200cമെന്റ് കരാറിൽ സോഴ്സ് കോഡും ഐപിയും ആരുടെ കയ്യിലാണെന്ന് വ്യക്തമാക്കണം.',
 cap_en='Software development agreements must clearly assign IP and source code upon payment.',
 cap_mg='സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ്?')

