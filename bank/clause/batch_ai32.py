# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld169', 'about_to_sign', 'A', 'office', 'കമ്പനിയുമായി ഒപ്പിടും മുൻപ്\nആ സ്കോപ്പ് കൃത്യമായി\nനോക്കിയോ?', [('A', 'wide', 'രാഹുലേ, വെബ്സൈറ്റ് പണിയാമെന്ന് മാത്രം കരാറിലുണ്ട്.'), ('V', 'V', 'നേഹ, അതുകൊണ്ട് എന്താണ് കുഴപ്പം?'), ('A', 'A', 'എത്ര പേജ് വേണം, മാറ്റങ്ങൾ എന്തൊക്കെ എന്ന് എഴുതിയിരിക്കണം.'), ('V', 'wide', 'കൃത്യമായ ഡെലിവറികൾ ഇല്ലെങ്കിൽ പണി പാളും.')],
 'വ്യക്തത ഇല്ലാത്ത സ്കോപ്പ്\nവലിയ തലവേദനയാണ്', topics.CTAS['clause'][0], theme='crm',
 cap_ml='കരാർ ഒപ്പിടും മുൻപ് സ്കോപ്പ് പരിശോധിക്കുക.\nമാറ്റങ്ങളും ഡെലിവറികളും കൃത്യമായി എഴുതി വെക്കണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Check the scope before signing any business agreement.\nMake sure deliverables and revisions are clearly written down.',
 cap_mg='Contract ഒപ്പിടും മുൻപ് scope നോക്കണം.\nDeliverables കൃത്യമായി എഴുതി വെക്കണം.')

duo('cld170', 'late_payment', 'B', 'library', 'സപ്ലയർക്ക് പണം നൽകാൻ\nഎത്ര ദിവസമാണ്\nനിയമപരമായ പരിധി?', [('A', 'wide', 'അനൂപേ, മാസങ്ങൾ കഴിഞ്ഞാണ് പലർക്കും പണം കിട്ടുന്നത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് എന്തെങ്കിലും നിയമമുണ്ടോ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത മൈക്രോ സ്ഥാപനങ്ങൾക്ക് കൃത്യമായ സമയമുണ്ട്.'), ('V', 'wide', 'കരാർ ഇല്ലെങ്കിലും പതിനഞ്ച് ദിവസത്തിനകം നൽകണം.')],
 'വൈകിയുള്ള പണത്തിന്\nകൂടുതൽ തുക നൽകേണ്ടി വരും', topics.CTAS['clause'][0], theme='faq',
 cap_ml='രജിസ്റ്റർ ചെയ്ത സപ്ലയർമാർക്ക് പണം നൽകാൻ കൃത്യമായ നിയമമുണ്ട്.\nവൈകിയാൽ അധിക തുക നൽകേണ്ടി വരും.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='There are strict time limits for paying registered micro suppliers.\nDelays can attract extra charges.',
 cap_mg='Supplier ന് പണം നൽകാൻ time limit ഉണ്ട്.\nDelay ആയാൽ extra charges വരും.')

duo('cld171', 'term_sheet', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ കരാറിലെ ആ\nലിക്വിഡേഷൻ പ്രിഫറൻസ്\nശ്രദ്ധിച്ചോ?', [('A', 'wide', 'ശ്യാമേ, കമ്പനി വിൽക്കുമ്പോൾ ആർക്ക് ആദ്യം പണം കിട്ടും?'), ('V', 'V', 'ആര്യേ, ഇൻവെസ്റ്റർക്ക് അല്ലേ ആദ്യം?'), ('A', 'A', 'അതുകൊണ്ട് ഫൗണ്ടർക്ക് ഒന്നും കിട്ടാതെ വരാം.'), ('V', 'wide', 'പാർട്ടിസിപ്പേറ്റിംഗ് അല്ലാത്ത വ്യവസ്ഥയാണ് കൂടുതൽ സുരക്ഷിതം.')],
 'ലിക്വിഡേഷൻ പ്രിഫറൻസ്\nഫൗണ്ടറെ ബാധിക്കും', topics.CTAS['clause'][1], theme='new',
 cap_ml='ഇൻവെസ്റ്റർ നിബന്ധനകൾ ഒപ്പിടും മുൻപ് നന്നായി വായിക്കണം.\nലിക്വിഡേഷൻ പ്രിഫറൻസ് ഫൗണ്ടറുടെ ഓഹരിയെ ബാധിക്കാം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Understand liquidation preference before signing investor terms.\nIt decides who gets paid first during an exit.',
 cap_mg='Investor terms ലെ liquidation preference ശ്രദ്ധിക്കണം.\nExit സമയത്ത് പണം കിട്ടുന്നത് എങ്ങനെയെന്ന് അറിയുക.')

duo('clt172', 'lease_franchise', 'A', 'home', '3 കാര്യം:\nകട വാടകയ്ക്ക് എടുക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'അരുണേ, ലോക്ക് ഇൻ പിരീഡും വാടക വർദ്ധനവും പ്രധാനമാണ്.'), ('V', 'V', 'സ്നേഹേ, ഇത് കരാറിൽ കൃത്യമായി ഉണ്ടോ?'), ('A', 'A', 'ഡെപ്പോസിറ്റ് തിരികെ ലഭിക്കുന്ന വ്യവസ്ഥയും നോക്കണം.'), ('V', 'wide', 'മുൻകൂട്ടി എല്ലാ കാര്യങ്ങളും എഴുതി വെക്കുക.')],
 'വാടക കരാർ ഒപ്പിടും മുൻപ്\nവ്യവസ്ഥകൾ വായിക്കുക', topics.CTAS['clause'][0], theme='tip',
 cap_ml='കട വാടകയ്ക്ക് എടുക്കുമ്പോൾ ലോക്ക് ഇൻ പിരീഡ് പരിശോധിക്കുക.\nവാടക വർദ്ധനവും ഡെപ്പോസിറ്റും കൃത്യമായി മനസ്സിലാക്കുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Check lock in periods and deposit terms when taking a shop on lease.\nAlways read the agreement carefully.',
 cap_mg='Shop lease എടുക്കുമ്പോൾ lock in period ഉം deposit ഉം നോക്കണം.\nTerms കൃത്യമായി വായിക്കുക.')

duo('cld173', 'dev_contract', 'A', 'metro', 'സോഫ്റ്റ്വെയർ പണിതു നൽകി\nസോഴ്സ് കോഡ് ആരുടെ\nകയ്യിലാണ്?', [('A', 'wide', 'കിരണേ, പണം മുഴുവൻ നൽകിയിട്ടും കോഡ് തന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, അത് ഡെവലപ്പർ വെച്ചുകൂടേ?'), ('A', 'A', 'പണം നൽകിയാൽ കോഡ് പൂർണ്ണമായും കമ്പനിക്ക് കിട്ടണം.'), ('V', 'wide', 'കരാറിൽ ഇത് പ്രത്യേകം എഴുതി ചേർക്കണം.')],
 'സോഴ്സ് കോഡ് കമ്പനിക്ക്\nസ്വന്തമായിരിക്കണം', topics.CTAS['clause'][0], theme='crm',
 cap_ml='സോഫ്റ്റ്വെയർ നിർമ്മാണത്തിന് ശേഷം സോഴ്സ് കോഡ് കമ്പനിക്ക് കൈമാറണം.\nഇത് കരാറിൽ വ്യക്തമായി എഴുതണം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Ensure source code is assigned to your company upon full payment.\nNever leave this out of the contract.',
 cap_mg='Source code company ക്ക് കിട്ടണം.\nPayment കഴിഞ്ഞാൽ ഉടൻ transfer ചെയ്യണം.')

duo('cld174', 'about_to_sign', 'A', 'hospital', 'കരാർ റദ്ദാക്കുമ്പോൾ\nചെയ്ത പണത്തിന്\nപണം കിട്ടുമോ?', [('A', 'wide', 'ജോസഫേ, പെട്ടെന്ന് കരാർ അവസാനിപ്പിച്ചാൽ എന്ത് നടക്കും?'), ('V', 'V', 'ലക്ഷ്മീ, മുൻകൂർ തുക നഷ്ടപ്പെടുമോ?'), ('A', 'A', 'ഇതുവരെ ചെയ്ത ജോലിക്ക് പണം നൽകാൻ വ്യവസ്ഥ വേണം.'), ('V', 'wide', 'ഒരു വശത്തേക്ക് മാത്രം ചായുന്ന കരാർ ഒഴിവാക്കുക.')],
 'ചെയ്ത ജോലിക്ക് കൂലി\nകരാറിൽ ഉറപ്പാക്കുക', topics.CTAS['clause'][1], theme='faq',
 cap_ml='പെട്ടെന്ന് കരാർ അവസാനിപ്പിച്ചാലും ചെയ്ത ജോലിക്ക് പണം കിട്ടണം.\nഒരു വശത്തേക്ക് മാത്രം അനുകൂലമായ വ്യവസ്ഥകൾ ഒഴിവാക്കുക.\nഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure your contract protects payment for work already completed.\nAvoid one-sided termination clauses.',
 cap_mg='Contract cancel ആയാലും ചെയ്ത പണിക്ക് കൂലി കിട്ടണം.\nഈ reel പുതിയ ബിസിനസ് തുടങ്ങുന്ന friend ന് അയച്ചു കൊടുക്കൂ.')

duo('cld175', 'term_sheet', 'A', 'classroom', 'ആന്റി ഡൈല്യൂഷൻ വ്യവസ്ഥ\nഫൗണ്ടറെ എങ്ങനെ\nബാധിക്കുന്നു?', [('A', 'wide', 'ആദർശേ, പുതിയ ഓഹരികൾ ഇറക്കുമ്പോൾ പഴയ ഓഹരി കുറയുന്നു.'), ('V', 'V', 'നിമ്മീ, ഇതിൽ എന്താണ് പ്രത്യേകത?'), ('A', 'A', 'ഫുൾ റാച്ചറ്റ് രീതി ഫൗണ്ടർമാരെ ഗുരുതരമായി ബാധിക്കാം.'), ('V', 'wide', 'വെയ്റ്റഡ് ആവറേജ് രീതിയാണ് കുറച്ചുകൂടി നല്ലത്.')],
 'ആന്റി ഡൈല്യൂഷൻ വ്യവസ്ഥ\nശ്രദ്ധിച്ച് മനസ്സിലാക്കുക', topics.CTAS['clause'][1], theme='new',
 cap_ml='ഓഹരികളുടെ മൂല്യം കുറയാതിരിക്കാനുള്ള വ്യവസ്ഥകൾ ശ്രദ്ധിക്കുക.\nഫുൾ റാച്ചറ്റിനേക്കാൾ ഭേദം മറ്റുള്ള രീതികളാണ്.\nഈ റീൽ ഫണ്ടിംഗ് തേടുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Understand anti dilution clauses before raising funds.\nFull ratchet terms can heavily impact founders.',
 cap_mg='Anti dilution terms founder നെ എങ്ങനെ ബാധിക്കുമെന്ന് അറിയുക.\nഈ reel funding നോക്കുന്ന friend ന് അയച്ചു കൊടുക്കൂ.')

desk('clk021', 'late_payment', 'A', 'പണം നൽകാൻ വൈകിയാൽ\nകൂടുതൽ തുക ചോദിക്കാമോ?', [('W', 'wide', 'പണം നൽകാൻ വൈകിയാൽ\nകൂടുതൽ തുക ചോദിക്കാമോ?'), ('K', 'react:mouth', 'തീർച്ചയായും. എംഎസ്എംഇ നിയമപ്രകാരം കൃത്യസമയത്ത് പണം നൽകണം.'), ('W', 'close', 'കരാറിൽ പറഞ്ഞിട്ടില്ലെങ്കിൽ പോലും കിട്ടുമോ?'), ('K', 'panel:clock', 'രേഖാമൂലം കരാർ ഇല്ലെങ്കിൽ പതിനഞ്ച് ദിവസത്തിനകം പണം നൽകണം.'), ('K', 'panel:notice', 'കരാർ ഉണ്ടെങ്കിൽ പരമാവധി നാൽപ്പത്തിയഞ്ച് ദിവസത്തിനുള്ളിൽ നൽകണം.'), ('W', 'think:warning', 'വൈകിയാൽ പിന്നെ എന്ത് സംഭവിക്കും?'), ('K', 'panel:bank', 'റിസർവ് ബാങ്ക് നിരക്കിന്റെ മൂന്നിരട്ടി കൂട്ടപ്പലിശ നൽകേണ്ടി വരും.'), ('K', 'panel:scale', 'യൂസഫ് തന്റെ ബിസിനസിൽ ഈ നിയമം കൃത്യമായി പാലിക്കുന്നുണ്ട്.'), ('W', 'gag:papers', 'ഇത് അറിയാതെ എത്ര പേരാണ് നഷ്ടം സഹിക്കുന്നത്!'), ('K', 'wide', 'ചെറുകിട വിതരണക്കാർ ഈ നിയമം അറിഞ്ഞിരിക്കേണ്ടതാണ്.')],
 'എംഎസ്എംഇ പണമിടപാടുകൾ\nകൃത്യസമയത്ത് നടത്തുക', topics.CTAS['clause'][1], example='യൂസഫ്', theme='faq', opener='calendar',
 cap_ml='രജിസ്റ്റേർഡ് എംഎസ്എംഇ സപ്ലയർമാർക്ക് പണം വൈകിയാൽ പലിശ ലഭിക്കാൻ അർഹതയുണ്ട്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Understand late payment rules and interest rates under the MSMED Act for micro and small suppliers.',
 cap_mg='MSMED Act late payment rules and interest.')

