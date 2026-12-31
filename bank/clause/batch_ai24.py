# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld136', 'dev_contract', 'B', 'office', 'സോഫ്റ്റ്\u200cവെയർ പണിഞ്ഞു നൽകിയപ്പോൾ\nസോഴ്സ് കോഡ് തന്നില്ലേ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കി കൊടുത്തു. പണവും പൂർണ്ണമായി നൽകി.'), ('V', 'V', 'നേഹ, എന്നാൽ സോഴ്സ് കോഡ് മാത്രം വെണ്ടർ തരുന്നില്ല!'), ('A', 'A', 'പണം പൂർണ്ണമായി നൽകുമ്പോൾ സോഴ്സ് കോഡ് കമ്പനിക്ക് കിട്ടണം.'), ('V', 'wide', 'കരാറിൽ ഇത് വ്യക്തമായി എഴുതിയില്ലെങ്കിൽ വലിയ പണി കിട്ടും.')],
 'സോഴ്സ് കോഡ് കൈമാറുന്നത്\nകരാറിൽ എഴുതുക.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ നിർമ്മിച്ചു നൽകുമ്പോൾ സോഴ്സ് കോഡ് ആരുടെ കൈവശം ആയിരിക്കണം എന്ന് കരാറിൽ വ്യക്തമായി എഴുതണം. പണം നൽകിയാൽ സോഴ്സ് കോഡ് കമ്പനിക്ക് സ്വന്തമാകണം.',
 cap_en='When building software or an app, ensure the source code is assigned to your company upon full payment through clear contract terms.',
 cap_mg='Software undakki koduthal source code companyku kittanam. Contractil ithu clear aayi ezhuthanam.')

duo('cld138', 'about_to_sign', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ കരാറിലെ\nആ ഒരു വരി ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ് വളർത്താൻ നിക്ഷേപകൻ പണം തരാൻ തയ്യാറാണ്.'), ('V', 'V', 'ആര്യേ, എന്നാൽ കരാറിലെ ചില വ്യവസ്ഥകൾ പിന്നീട് പണമാകും.'), ('A', 'A', 'ലിക്വിഡേഷൻ പ്രിഫറൻസ് പോലുള്ള വ്യവസ്ഥകൾ പരിശോധിക്കണം.'), ('V', 'wide', 'തുടക്കക്കാർ ഇത്തരം കാര്യങ്ങളിൽ കൂടുതൽ ശ്രദ്ധിക്കണം.')],
 'നിക്ഷേപകരുടെ വ്യവസ്ഥകൾ\nമുൻകൂട്ടി വായിക്കുക.', topics.CTAS['clause'][1], theme='new',
 cap_ml='നിക്ഷേപകർക്കൊപ്പം കരാറിൽ ഒപ്പിടും മുൻപ് അതിലെ ഓരോ വ്യവസ്ഥയും കൃത്യമായി മനസ്സിലാക്കുക. ഫൗണ്ടർമാർക്ക് അനുകൂലമായ നിബന്ധനകൾ ഉറപ്പാക്കുക.',
 cap_en='Understand investor terms like liquidation preference thoroughly before signing any term sheet or shareholder agreement.',
 cap_mg='Investor contractil oppidum munpu terms okke nannayi vayichu manassilakkanam.')

duo('cld140', 'term_sheet', 'B', 'beach', 'കമ്പനി വിൽക്കുമ്പോൾ\nഫൗണ്ടർക്ക് ഒന്നും കിട്ടിയില്ലേ?', [('A', 'wide', 'നിഖിലേ, വലിയ കമ്പനി ഏറ്റെടുക്കലിന് ശേഷം ഫൗണ്ടർമാർക്ക് ഒന്നും കിട്ടിയില്ല.'), ('V', 'V', 'ദിവ്യേ, തുടക്കത്തിൽ ഒപ്പിട്ട ടേം ഷീറ്റിലെ വ്യവസ്ഥകളായിരുന്നു കാരണം.'), ('A', 'A', 'ഓഹരികളുടെ വിഭജനവും മുൻഗണനയും മുൻകൂട്ടി അറിയണം.'), ('V', 'wide', 'ചെറിയ തെറ്റുകൾ പോലും വലിയ നഷ്ടമുണ്ടാക്കും.')],
 'ടേം ഷീറ്റ് പരിശോധിക്കാൻ\nവിദഗ്ദ്ധ സഹായം തേടുക.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='ടേം ഷീറ്റ് ഒപ്പിടും മുൻപ് അതിലെ പ്രധാന വ്യവസ്ഥകൾ മനസ്സിലാക്കുക. ഫൗണ്ടർമാരുടെ താല്പര്യങ്ങൾ സംരക്ഷിക്കുന്ന നിബന്ധനകൾ ഉറപ്പാക്കുക.',
 cap_en='Review term sheets carefully to understand how equity distribution and founder payouts work during an acquisition.',
 cap_mg='Term sheet sign cheyyum munpu athile clauses okke nannayi check cheyyanam.')

duo('cld142', 'lease_franchise', 'B', 'metro', 'ഫ്രാഞ്ചൈസി എടുത്തു എന്നാൽ\nഅടുത്തേക്ക് വേറൊരു കടയും!', [('A', 'wide', 'കിരണേ, വലിയ തുക മുടക്കി പുതിയ ഫ്രാഞ്ചൈസി എടുത്തു.'), ('V', 'V', 'അഞ്ജലീ, എന്നാൽ തൊട്ടടുത്തായി അതേ ബ്രാൻഡിന്റെ മറ്റൊരു കട കൂടി വന്നു!'), ('A', 'A', 'പ്രദേശത്തിന്റെ സംരക്ഷണം കരാറിൽ എഴുതിയിട്ടുണ്ടോ എന്ന് നോക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കച്ചവടം പൂർണ്ണമായി തകരും.')],
 'ഫ്രാഞ്ചൈസി കരാറിൽ ടെറിട്ടറി\nപ്രൊട്ടക്ഷൻ ഉറപ്പാക്കുക.', topics.CTAS['clause'][0], theme='new',
 cap_ml='ഫ്രാഞ്ചൈസി എടുക്കുമ്പോൾ നിശ്ചിത പ്രദേശത്ത് മറ്റ് ഔട്ട്ലെറ്റുകൾ വരാതിരിക്കാനുള്ള വ്യവസ്ഥകൾ കരാറിൽ ഉണ്ടെന്ന് ഉറപ്പുവരുത്തുക. ഈ വീഡിയോ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ',
 cap_en='Ensure territory protection clauses are included in your franchise agreement to avoid internal competition. Send this to a friend starting a business',
 cap_mg='Franchise edukkumbol territory protection undennu urappu varuthanam. Innivide puthu business thudangunna frindinu ayച്ചു kodukku')
