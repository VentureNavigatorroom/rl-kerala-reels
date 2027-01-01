# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld176', 'about_to_sign', 'A', 'office', 'കമ്പനി കരാറിൽ ഒപ്പിടും മുൻപ്\nഈ ഒരു കാര്യം ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ പ്രൊജക്റ്റിന്റെ കരാർ കിട്ടി.'), ('V', 'V', 'നേഹ, എല്ലാം നോക്കിയില്ലേ?'), ('A', 'A', 'ജോലി എന്തൊക്കെയാണെന്ന് കൃത്യമായി എഴുതിയിട്ടില്ലെങ്കിൽ പണി കിട്ടും.'), ('V', 'wide', 'വ്യക്തത ഇല്ലാത്ത വ്യവസ്ഥകൾ ഒഴിവാക്കുക.')],
 'കരാർ വ്യക്തതയോടെ\nതുടങ് ഔദ്യോഗികമായി', topics.CTAS['clause'][0], theme='crm',
 cap_ml='കമ്പനി കരാറുകളിൽ വ്യക്തത ഇല്ലാത്ത കാര്യങ്ങൾ പിന്നീട് പ്രശ്നമാകും. ഓരോ ജോലിയും കൃത്യമായി എഴുതി ചേര്\u200dക്കുക.',
 cap_en='Always ensure deliverables and acceptance criteria are clearly stated in business agreements before signing.',
 cap_mg='Business contract ഒപ്പിടും മുൻപ് deliverables കൃത്യമായി എഴുതി വെക്കുക.')

duo('cld177', 'dev_contract', 'B', 'library', 'ആപ്പ് നിർമ്മിച്ചു നൽകിയാൽ\nസോഴ്സ് കോഡ് ആരുടെ?', [('A', 'wide', 'അനൂപേ, ആപ്പ് ഉണ്ടാക്കി കൊടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, കോഡ് ആരുടെ കയ്യിലാണ്?'), ('A', 'A', 'പണം മുഴുവൻ നൽകിയാൽ കോഡ് കമ്പനിക്ക് കൈമാറണം.'), ('V', 'wide', 'ഉടമസ്ഥത ഉറപ്പാക്കുക.')],
 'സോഴ്സ് കോഡ്\nകമ്പനിയിൽ നിലനിർത്തുക', topics.CTAS['clause'][0], theme='faq',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ വികസിപ്പിച്ച ശേഷം സോഴ്സ് കോഡ് ആരുടെ കൈയിലാണ് എന്ന് കരാറിൽ വ്യക്തമായിരിക്കണം.',
 cap_en='Ensure IP and source code assignment to your company upon full payment in developer contracts.',
 cap_mg='Developer contract ഇൽ സോഴ്സ് കോഡ് ആരുടെ കൈയിലാണ് എന്ന് ഉറപ്പാക്കുക.')

duo('cld178', 'term_sheet', 'B', 'rooftop', 'ഇൻവെസ്റ്റർ നൽകുന്ന ടേം ഷീറ്റിൽ\nഈ വരി ശ്രദ്ധിച്ചോ?', [('A', 'wide', 'ശ്യാമേ, ഫണ്ടിംഗ് ചർച്ച നടക്കുന്നുണ്ട്.'), ('V', 'V', 'ആര്യേ, ലിക്വിഡേഷൻ പ്രിഫറൻസ് നോക്കിയോ?'), ('A', 'A', 'ഫൗണ്ടർക്ക് അനുകൂലമായ ടേംസ് തിരഞ്ഞെടുക്കുക.'), ('V', 'wide', 'വ്യവസ്ഥകൾ കൃത്യമായി മനസ്സിലാക്കുക.')],
 'ടേം ഷീറ്റ്\nശ്രദ്ധാപൂർവ്വം വായിക്കുക', topics.CTAS['clause'][1], theme='new',
 cap_ml='നിക്ഷേപകരുമായി കരാറിൽ ഏർപ്പെടുമ്പോൾ ലിക്വിഡേഷൻ പ്രിഫറൻസ് പോലുള്ള വ്യവസ്ഥകൾ കൃത്യമായി മനസ്സിലാക്കുക.',
 cap_en='Understand investor terms like liquidation preference thoroughly before signing term sheets.',
 cap_mg='Term sheet ഒപ്പിടും മുൻപ് നിബന്ധനകൾ കൃത്യമായി മനസ്സിലാക്കുക.')

duo('clt179', 'lease_franchise', 'B', 'home', 'കട വാടകയ്ക്ക് എടുക്കുമ്പോൾ\nഈ 3 കാര്യം അറിയണം', [('A', 'wide', 'അരുണേ, വാടക കരാർ ഒപ്പിടാൻ പോകുന്നു.'), ('V', 'V', 'സ്നേഹേ, ലോക്ക്-ഇൻ പിരീഡ് നോക്കിയോ?'), ('A', 'A', 'ഡെപ്പോസിറ്റ് തിരികെ ലഭിക്കുന്ന വ്യവസ്ഥകൾ എഴുതി വെക്കുക.'), ('V', 'wide', 'വർഷാവർഷമുള്ള വാടക വർദ്ധനവ് കൃത്യമാക്കുക.')],
 'വാടക കരാർ\nകൃത്യമായി തയ്യാറാക്കുക', topics.CTAS['clause'][0], theme='tip',
 cap_ml='വാടകയ്ക്കും ഫ്രാഞ്ചൈസിക്കും കരാർ ഒപ്പിടുമ്പോൾ ലോക്ക്-ഇൻ പിരീഡ്, ഡെപ്പോസിറ്റ് വ്യവസ്ഥകൾ എന്നിവ പരിശോധിക്കുക.',
 cap_en='Check lock-in periods, deposit refund terms, and escalation clauses in lease agreements.',
 cap_mg='Lease agreement ഒപ്പിടും മുൻപ് ഡെപ്പോസിറ്റ് വ്യവസ്ഥകളും ലോക്ക്-ഇൻ പിരീഡും നോക്കുക.')

duo('cld181', 'dev_contract', 'A', 'classroom', 'കരാറിൽ പണമിടപാട് തീയതി\nഇല്ലെങ്കിൽ എന്ത് സംഭവിക്കും?', [('A', 'wide', 'ആദർശേ, ജോലി ചെയ്തു തീർത്തു.'), ('V', 'V', 'നിമ്മീ, എന്നാൽ പണം കിട്ടിയില്ല.'), ('A', 'A', 'കരാറിൽ കൃത്യമായ തീയതി ഇല്ലാത്തത് വലിയ പ്രശ്നമാകും.'), ('V', 'wide', 'വ്യക്തമായ ഷെഡ്യൂൾ ഉണ്ടാക്കുക.')],
 'കൃത്യമായ തീയതി\nകരാറിൽ ചേർക്കുക', topics.CTAS['clause'][0], theme='faq',
 cap_ml='കരാറുകളിൽ പണം നൽകേണ്ട തീയതി കൃത്യമായി എഴുതാത്തത് വലിയ പ്രതിസന്ധികൾ ഉണ്ടാക്കാം.',
 cap_en='Missing payment dates in agreements can delay your cash flow and create disputes.',
 cap_mg='Contract ഇൽ payment deadlines ഇല്ലാതിരുന്നാൽ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ.')

duo('cld182', 'lease_franchise', 'B', 'office', 'പുതിയ ഫ്രാഞ്ചൈസി എടുക്കുമ്പോൾ\nഈ കാര്യം ഓർക്കുക', [('A', 'wide', 'രാഹുലേ, ഫ്രാഞ്ചൈസി തുടങ്ങാൻ നോക്കുന്നു.'), ('V', 'V', 'നേഹ, ഏരിയാ പ്രൊട്ടക്ഷൻ ഉണ്ടോ?'), ('A', 'A', 'അടുത്തടുത്ത കടകളിൽ അതേ ബ്രാൻഡ് വരുന്നത് തടയുക.'), ('V', 'wide', 'വ്യവസ്ഥകൾ ആദ്യം പരിശോധിക്കുക.')],
 'ഫ്രാഞ്ചൈസി കരാർ\nനന്നായി പരിശോധിക്കുക', topics.CTAS['clause'][1], theme='new',
 cap_ml='ഫ്രാഞ്ചൈസി കരാറുകളിൽ പ്രദേശം സംബന്ധിച്ച വ്യക്തതയും റോയൽറ്റി വ്യവസ്ഥകളും കൃത്യമായി പരിശോധിക്കുക.',
 cap_en='Check territory protection and gross sales royalty terms before signing franchise agreements.',
 cap_mg='Franchise എടുക്കുമ്പോൾ territory protection ഉം royalty clauses ഉം ശ്രദ്ധിക്കുക. ഈ വിവരങ്ങൾ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.')

