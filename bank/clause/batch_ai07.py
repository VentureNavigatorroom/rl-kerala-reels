# clause: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld049', 'dev_contract', 'A', 'office', 'ആപ്പ് പണി കഴിഞ്ഞ്\nപണം ചോദിക്കുമ്പോൾ\nഇങ്ങനെ പറയുമോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് പണി തീർന്നു, പണം തരാൻ ക്ലയന്റ് ഒഴിഞ്ഞു മാറുന്നു.'), ('V', 'V', 'നേഹ, കരാറിൽ പണം തരാൻ കൃത്യം തീയതി ഉണ്ടോ?'), ('A', 'A', 'ഇല്ല, പണി കഴിഞ്ഞാൽ തരാം എന്ന് മാത്രമേ ഉള്ളൂ.'), ('V', 'wide', 'MSMED ആക്ട് പ്രകാരം 45 ദിവസത്തിനുള്ളിൽ പണം തന്നില്ലെങ്കിൽ പലിശ കിട്ടും.')],
 'കരാറിൽ പണം ലഭിക്കേണ്ട\nതീയതി ഉറപ്പാക്കുക', topics.CTAS['clause'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ക്ലയന്റ് പണം തരാൻ വൈകിപ്പിക്കുന്നുണ്ടോ? MSMED ആക്ട് പ്രകാരം ചെറുകിട ബിസിനസുകൾക്ക് കൃത്യസമയത്ത് പണം ലഭിക്കാൻ അവകാശമുണ്ട്. നിങ്ങളുടെ കരാറിൽ ഈ കാര്യങ്ങൾ ഉണ്ടോ എന്ന് പരിശോധിക്കൂ.',
 cap_en='Is your client delaying payment? Under the MSMED Act, small businesses are entitled to payments within 45 days. Check if your contract has clear payment timelines.',
 cap_mg='Client panam tharan vaikunundo? MSMED Act prakaram small businessesinu krithya samayath panam labhikkan avakashamundu. Ningalude contractil ee karyangal undo ennu nokku.')

duo('cld050', 'late_payment', 'B', 'metro', 'കരാറിലെ പിഴ\nമുഴുവൻ കോടതി\nതരുമോ?', [('A', 'wide', 'കിരണേ, കരാറിൽ പറഞ്ഞ ലക്ഷങ്ങൾ പിഴയായി ഉടനെ കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, സെക്ഷൻ 74 പ്രകാരം കോടതി ന്യായമായ തുക മാത്രമേ നൽകൂ.'), ('A', 'A', 'അപ്പോൾ കരാറിൽ എഴുതിയ തുകയ്ക്ക് വലിയ കാര്യമില്ലേ?'), ('V', 'wide', 'അത് പരമാവധി പരിധി മാത്രമാണ്, യഥാർത്ഥ നഷ്ടം ബോധ്യപ്പെടുത്തണം.')],
 'പിഴ തുക കരാറിൽ\nമാത്രം പോരാ', topics.CTAS['clause'][1], theme='faq',
 cap_ml='കരാറിൽ വലിയൊരു തുക പിഴയായി എഴുതിയാൽ അത് നേരിട്ട് കിട്ടുമെന്ന് കരുതരുത്. സെക്ഷൻ 74 പ്രകാരം കോടതി ന്യായമായ നഷ്ടപരിഹാരം മാത്രമേ അനുവദിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="Don't assume large penalty figures in contracts are automatically awarded. Under Section 74, courts award reasonable compensation. What are your doubts regarding this? Comment below.",
 cap_mg='Contractile penalty thuka muzhuvan kittum ennu karutharuthu. Section 74 prakaram court nyayamaya nashtapariharam mathrame tharu. Ningalkku ithil enthu samshayamundu? Comment cheyyu.')

duo('cld051', 'about_to_sign', 'A', 'library', 'സ്റ്റാമ്പ് പേപ്പറിൽ\nഅല്ലെങ്കിൽ കരാർ\nകോടതി തള്ളുമോ?', [('A', 'wide', 'അനൂപേ, സാധാരണ പേപ്പറിൽ ഒപ്പിട്ട കരാറിന് കോടതിയിൽ വിലയില്ലേ?'), ('V', 'V', 'ഗ്രീഷ്മേ, സ്റ്റാമ്പ് ഡ്യൂട്ടി അടച്ചില്ലെങ്കിലും കരാർ അസാധുവാകില്ല.'), ('A', 'A', 'പക്ഷേ കോടതിയിൽ തെളിവായി കൊടുക്കാൻ കഴിയില്ലല്ലോ?'), ('V', 'wide', 'ശരിയാണ്, ഡ്യൂട്ടിയും പിഴയും അടച്ചാൽ കോടതി തെളിവായി സ്വീകരിക്കും.')],
 'കേരളത്തിൽ ഇപ്പോൾ\nഇ-സ്റ്റാമ്പിംഗ് ചെയ്യാം', topics.CTAS['clause'][0], theme='new',
 cap_ml='സ്റ്റാമ്പ് പേപ്പറിൽ അല്ലാത്ത കരാറുകൾ കോടതിയിൽ നേരിട്ട് തെളിവായി നൽകാൻ കഴിയില്ല. എന്നാൽ പിഴ അടച്ച് ഇത് പരിഹരിക്കാൻ സുപ്രീം കോടതി വിധി അനുവദിക്കുന്നുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Unstamped agreements are not void but cannot be used as evidence without paying duty and penalty. The Supreme Court recently clarified this. Ask your questions in the comments.',
 cap_mg='Stamp paperil allatha contract courtil thelivayi nalkan kazhiyilla. Ennal penalty adachu ithu pariharikkan Supreme Court vidhi anuvadikkunnundu. Ningalude samshayangal comment cheyyu.')

duo('cld053', 'lease_franchise', 'B', 'beach', 'കട പൂട്ടിയാലും\nവാടക കൊടുക്കണം\nഎന്ന വരിയുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, ബിസിനസ് നഷ്ടമായി കട പൂട്ടി, പക്ഷേ ഉടമ ബാക്കി മാസത്തെ വാടക ചോദിക്കുന്നു.'), ('V', 'V', 'ദിവ്യേ, കരാറിലെ ലോക്ക്-ഇൻ പിരീഡ് നിങ്ങൾ ശ്രദ്ധിച്ചിരുന്നോ?'), ('A', 'A', 'അതിൽ ഇങ്ങനെ ഒരു നിബന്ധന ഉള്ള കാര്യം അറിഞ്ഞില്ല.'), ('V', 'wide', 'ലോക്ക്-ഇൻ സമയത്ത് കട ഒഴിഞ്ഞാലും വാടക നൽകേണ്ടി വരും.')],
 'ലോക്ക്-ഇൻ പിരീഡ്\nഒപ്പിടും മുൻപ് നോക്കൂ', topics.CTAS['clause'][0], theme='crm',
 cap_ml='വാടക കരാറിലെ ലോക്ക്-ഇൻ പിരീഡ് പലപ്പോഴും വലിയ ബാധ്യതയാകാറുണ്ട്. കട പൂട്ടിയാലും ആ കാലയളവിലെ വാടക നൽകേണ്ടി വരും. കട തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Lock-in periods in lease agreements can be a huge liability. You might have to pay rent even if you close the shop. Send this to a friend starting a shop.',
 cap_mg='Rent contractile lock-in period palappozhum valiya badhyathayakaru. Kada poottiyalum aa kalayalavile rent nalkendi varum. Kada thudangunna ningalude suhruthinu ithu ayachu kodukku.')

duo('clt054', 'dev_contract', 'A', 'home', '3 കാര്യം:\nഐടി കരാറുകളിൽ\nശ്രദ്ധിക്കാൻ', [('A', 'wide', 'അരുണേ, സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കാൻ നൽകുമ്പോൾ 3 കാര്യങ്ങൾ നിർബന്ധമായും നോക്കണം.'), ('V', 'V', 'സ്നേഹേ, ആദ്യത്തേത് സോഴ്സ് കോഡ് പണം നൽകുമ്പോൾ കമ്പനിക്ക് കിട്ടണം എന്നതാണ്.'), ('A', 'A', 'രണ്ടാമത് എന്തൊക്കെ പണി തീർക്കണം എന്ന് കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'മൂന്നാമത് പണി കഴിഞ്ഞില്ലെങ്കിൽ കരാർ നിർത്താനുള്ള അവകാശം വേണം.')],
 'ഐടി പണികൾക്ക്\nകൃത്യമായ കരാർ വേണം', topics.CTAS['clause'][1], theme='tip',
 cap_ml='ഐടി പണികൾ നൽകുമ്പോൾ സോഴ്സ് കോഡ് ഉടമസ്ഥാവകാശം നിങ്ങളുടെ കമ്പനിക്ക് തന്നെയാണെന്ന് ഉറപ്പാക്കുക. ഡെലിവറബിൾസ് കൃത്യമായി എഴുതാത്തത് പിന്നീട് തർക്കങ്ങൾക്ക് കാരണമാകും. ഈ ടിപ്പുകൾ ഫ്രീലാൻസ് പണി നൽകുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Ensure source code ownership stays with your company when outsourcing IT work. Vague deliverables lead to disputes later. Send these tips to those outsourcing work.',
 cap_mg='IT panikal nalkumpol source code ownership ningalude companykku thanneyannu ennu urappakkuka. Deliverables krithyamayi ezhuthathathu tharkkangalkku karanamakum. Send this to those outsourcing work.')

duo('cld055', 'about_to_sign', 'A', 'classroom', 'ജോലി മാറിയാൽ\nകേസ് എടുക്കുമെന്ന്\nകരാറിൽ ഉണ്ടോ?', [('A', 'wide', 'ആദർശേ, സ്ഥാപനം വിട്ടാൽ വേറെ എവിടെയും ജോലി ചെയ്യരുത് എന്ന് കരാറിൽ എഴുതാമോ?'), ('V', 'V', 'നിമ്മീ, ഇന്ത്യൻ കോൺട്രാക്ട് ആക്ട് സെക്ഷൻ 27 പ്രകാരം ഇത് നിലനിൽക്കില്ല.'), ('A', 'A', 'അപ്പോൾ കരാറിൽ എഴുതിയാലും പേടിക്കേണ്ടതില്ലേ?'), ('V', 'wide', 'ജോലിയിൽ ഇരിക്കുമ്പോൾ നിയന്ത്രണം വെക്കാം, വിട്ടു കഴിഞ്ഞാൽ അത് പാടില്ല.')],
 'ജോലി മാറാനുള്ള\nഅവകാശം തടയാനാവില്ല', topics.CTAS['clause'][0], theme='faq',
 cap_ml='ജോലി വിട്ട ശേഷം മറ്റൊരു സ്ഥാപനത്തിൽ ചേരുന്നത് തടയാൻ തൊഴിലുടമയ്ക്ക് നിയമപരമായി കഴിയില്ല. സെക്ഷൻ 27 പ്രകാരം ഇത്തരം കരാറുകൾ അസാധുവാണ്. ഈ വിവരം ജോലി മാറാൻ ആഗ്രഹിക്കുന്ന പ്രവാസികളായ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Employers cannot legally stop you from joining another firm after leaving. Under Section 27, post-termination non-competes are void. Send this to your NRI friends planning a job change.',
 cap_mg='Joli vitta shesham mattoru sthapanathil cherunnathu thadayan employerku niyamaparamayi kazhiyilla. Section 27 prakaram itharam contracts asadhuvannu. Send this to your NRI friends.')

toon('clx11', 'lease_franchise', 'B', {'A': 'ഷെറിൻ', 'B': 'അപ്പൂപ്പൻ'}, 'വാടക കരാറിലെ രഹസ്യ\nവർഷാവർഷം വർദ്ധനവ്\nകരുതിയിരിക്കുക', [('A', 'അപ്പൂപ്പേ, കടയുടെ വാടക കരാർ പുതുക്കുമ്പോൾ വർഷാവർഷം വാടക കൂട്ടാമെന്ന് എഴുതിയിട്ടുണ്ടല്ലോ.'), ('B', 'അനഘേ, വാടക കരാറിൽ വർഷാവർഷമുള്ള വർദ്ധനവ് എത്രയെന്ന് വ്യക്തമായി മുൻകൂട്ടി എഴുതി വെക്കണം.'), ('A', 'അത് വെച്ചില്ലെങ്കിൽ പിന്നീട് വലിയ തുക തരണമെന്ന് ഉടമ പറഞ്ഞാലോ?'), ('B', 'അത് വലിയ പ്രശനമാകും. ഡെപ്പോസിറ്റ് തിരികെ കിട്ടുന്ന വ്യവസ്ഥകളും കരാറിൽ കൃത്യമായി ചേർക്കണം.')],
 {'title': 'വാടക കരാർ ശ്രദ്ധിക്കേണ്ടവ', 'rows': [('വർഷാവർഷം', 'വർദ്ധനവ് എഴുതുക'), ('ഡെപ്പോസിറ്റ്', 'തിരികെ കിട്ടുന്ന വ്യവസ്ഥ'), ('ലോക്ക്-ഇൻ', 'കാലാവധി പരിശോധിക്കുക')], 'total': ('ശ്രദ്ധിക്കുക', 'മുൻകൂട്ടി എഴുതുക')},
 ['വാടക കരാറിൽ വർഷാവർഷമുള്ള വർദ്ധനവ് വ്യക്തമായി എഴുതുക.', 'ഡെപ്പോസിറ്റ് തിരികെ ലഭിക്കുന്ന വ്യവസ്ഥകൾ കരാറിൽ ഉൾപ്പെടുത്തുക.'],
 'വാടക കരാറുകൾ ശ്രദ്ധിച്ച്\nഒപ്പിടുക. പണികൾ\nസുരക്ഷിതമാക്കുക.', topics.CTAS['clause'][0], mentor='B', series='ഷെറിന്റെ കരാർ പാഠങ്ങൾ', ep=11, next='കരാറിലെ അടുത്ത പാഠം', scene='shop', theme='faq',
 cap_ml='ഷെറിന്റെ കരാർ പാഠങ്ങൾ, എപ്പിസോഡ് 11: വാടക കരാർ പുതുക്കുമ്പോൾ വർഷാവർഷമുള്ള വർദ്ധനവും ഡെപ്പോസിറ്റ് തിരികെ കിട്ടുന്ന വ്യവസ്ഥകളും വ്യക്തമായി എഴുതണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. ഈ പരമ്പര മുടങ്ങാതെ കാണാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Sherin's Contract Lessons, episode 11: Clear terms on yearly rent escalation and deposit refunds are crucial in lease agreements. What is your doubt on this? Comment below, and follow for more episodes.",
 cap_mg='Sherinte karar padangal, episode 11: Lease agreementil yearly escalationum deposit refundum clear ayi ezhuthanam. Ningalkku ithil enthu samshayam anu? Comment cheyyu, followers aayi koode nilkku.')

