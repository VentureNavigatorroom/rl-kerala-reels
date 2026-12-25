# clause: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld043', 'dev_contract', 'A', 'office', 'സോഫ്റ്റ്\u200cവെയർ പണി കഴിഞ്ഞു.\nസോഴ്സ് കോഡ് കമ്പനിക്ക് ലഭിച്ചില്ല!', [('A', 'wide', 'രാഹുലേ, ഐടി ഏജൻസി പണി തീർത്തു, പക്ഷേ സോഴ്സ് കോഡ് തരുന്നില്ല.'), ('V', 'V', 'നേഹ, കരാറിൽ IP കൈമാറുന്ന കാര്യം എഴുതിയിരുന്നോ?'), ('A', 'A', 'ഇല്ല, പണം പൂർണ്ണമായി നൽകിയാൽ IP വരുമെന്ന് കരുതുകയായിരുന്നു.'), ('V', 'wide', 'പണം നൽകിയാൽ കമ്പനിക്ക് ലഭിക്കണം എന്ന് കൃത്യമായി കരാറിൽ വേണം.')],
 'കരാർ ഒപ്പിടും മുൻപ്\nഐപി വ്യവസ്ഥ നോക്കൂ', topics.CTAS['clause'][0], theme='crm',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ ഡെവലപ്\u200cമെന്റ് കരാറുകളിൽ പണം നൽകിയാൽ ഐപി അല്ലെങ്കിൽ സോഴ്സ് കോഡ് കമ്പനിക്ക് സ്വന്തമാകുമെന്ന വ്യവസ്ഥ നിർബന്ധമാണ്. ഇത് വ്യക്തമായി എഴുതിയില്ലെങ്കിൽ പിന്നീട് വെണ്ടറുമായി തർക്കമുണ്ടാകും. നിങ്ങളുടെ കരാറുകൾ സുരക്ഷിതമാണോ?',
 cap_en='Always ensure your development contracts clearly assign all IP and source code to your company upon payment. Without this clause, you might not own the code you paid for. How are your contracts structured?',
 cap_mg='Software development karaarukalil panam nalkiyaal IP allegil source code companykk swabhamakumenna vyavastha nirbandhamaanu. Ithu vyakthamayi ezhuthiyillegil pinneedu problem aakam. Niggalde contracts safe aano?')

duo('cld044', 'lease_franchise', 'A', 'rooftop', 'കട പൂട്ടി ഇട്ടിട്ടും\nമാസം തോറും വാടക കൊടുക്കണോ?', [('A', 'wide', 'ശ്യാമേ, ബിസിനസ്സ് നഷ്ടത്തിലായി കട പൂട്ടി, പക്ഷേ ഓണർ ഇപ്പോഴും വാടക ചോദിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, വാടക കരാറിൽ ലോക്ക്-ഇൻ പിരീഡ് എഴുതിയിരുന്നോ?'), ('A', 'A', 'ഉണ്ട്, മൂന്ന് വർഷത്തേക്ക് ഒപ്പിട്ടിരുന്നു.'), ('V', 'wide', 'ലോക്ക്-ഇൻ പിരീഡ് ഉണ്ടെങ്കിൽ പൂട്ടിയാലും വാടക നൽകാൻ ബാധ്യത വരാം.')],
 'ഇത് കരാർ ഒപ്പിടുന്ന നിങ്ങളുടെ\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['clause'][1], theme='crm',
 cap_ml='വാടക കരാറുകളിലെ ലോക്ക്-ഇൻ പിരീഡ് വ്യവസ്ഥ ശ്രദ്ധിക്കുക. ഈ സമയത്തിനുള്ളിൽ കട ഒഴിഞ്ഞാലും കരാർ പ്രകാരമുള്ള വാടക നൽകേണ്ടി വന്നേക്കാം. പുതിയ കടയോ ഓഫീസോ തുടങ്ങാൻ നിൽക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Lock-in clauses in commercial leases can obligate you to pay rent even if you vacate early. Always review early-exit conditions carefully. Send this to a friend starting a new store!',
 cap_mg='Vaadaka karaarukalile lock-in period vyavastha shraddhikkuka. Ee samayathinullil kada ozhinjaalum karaar prakaaramulla vaadaka nalkendi vandhekkam. Pudiya kadayo office-o thudaggaunha friendinithu ayachu kodukkoo!')

duo('cld045', 'term_sheet', 'B', 'beach', 'ഇൻവെസ്റ്റർ ടേം ഷീറ്റിൽ\nഫുൾ റാച്ചറ്റ് ക്ലോസ് എന്നുവെച്ചാൽ?', [('A', 'wide', 'നിഖിലേ, ടേം ഷീറ്റിൽ ആന്റി-ഡൈലൂഷൻ ക്ലോസ് വന്നിട്ടുണ്ട്.'), ('V', 'V', 'ദിവ്യേ, ഫുൾ റാച്ചറ്റ് ആണോ അതോ വെയിറ്റഡ് ആവറേജ് ആണോ?'), ('A', 'A', 'ഫുൾ റാച്ചറ്റ് എന്നാണ് പറയുന്നത്, അത് കൂടുതൽ കുഴപ്പമാണോ?'), ('V', 'wide', 'ഫുൾ റാച്ചറ്റ് ഫൗണ്ടർമാരുടെ ഷെയർ വൻതോതിൽ കുറയ്ക്കും, ശ്രദ്ധിക്കുക.')],
 'ആന്റി-ഡൈലൂഷൻ ക്ലോസുകൾ\nശ്രദ്ധിച്ച് തിരഞ്ഞെടുക്കൂ', topics.CTAS['clause'][0], theme='new',
 cap_ml='ഇൻവെസ്റ്റ്\u200cമെന്റ് കരാറുകളിൽ ഫുൾ റാച്ചറ്റ് ആന്റി-ഡൈലൂഷൻ ക്ലോസ് ഫൗണ്ടർമാർക്ക് വലിയ നഷ്ടമുണ്ടാക്കാം. ഇതിന് പകരം ബ്രോഡ്-ബേസ്ഡ് വെയിറ്റഡ് ആവറേജ് രീതിയാണ് കൂടുതൽ അനുയോജ്യം. നിങ്ങളുടെ ടേം ഷീറ്റിൽ എന്താണ് ഉള്ളത്?',
 cap_en='Full ratchet anti-dilution protects investors heavily at the cost of founders during down rounds. Broad-based weighted average is usually safer for founders. What terms are in your term sheet?',
 cap_mg='Investment karaarukalil full ratchet anti-dilution clause foundermarkku valiya nashtamudakkaam. Ithinu pakaram broad-based weighted average reethiyaanu nallath. Niggalde term sheetil endhanu ullath?')

duo('clt046', 'about_to_sign', 'A', 'gym', 'കരാർ ഒപ്പിടും മുൻപ്\nശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ', [('A', 'wide', 'ജസ്റ്റിനേ, കരാറുകളിൽ ഏറ്റവും കൂടുതൽ ആളുകൾ വരുത്തുന്ന തെറ്റുകൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'റിയാ, അൺലിമിറ്റഡ് ലയബിലിറ്റി ഒഴിവാക്കുക എന്നതാണ് ആദ്യത്തേത്.'), ('A', 'A', 'രണ്ടാമത്തേത് പേയ്\u200cമെന്റ് വൈകിയാൽ നൽകേണ്ട തീയതിയും പലിശയും എഴുതണം.'), ('V', 'wide', 'മൂന്നാമതായി തർക്കങ്ങൾ പരിഹരിക്കേണ്ട സ്ഥലവും കോടതിയും വ്യക്തമാക്കണം.')],
 'ശരിയായ ക്ലോസുകൾ\nബിസിനസ്സിന് സുരക്ഷ നൽകും', topics.CTAS['clause'][0], theme='tip',
 cap_ml='ഏതൊരു ബിസിനസ്സ് കരാറിലും ബാധ്യത പരിധി നിർണ്ണയിക്കൽ, പേയ്\u200cമെന്റ് വ്യവസ്ഥകൾ, ആർബിട്രേഷൻ സ്ഥലം എന്നിവ വ്യക്തമായിരിക്കണം. അല്ലാത്തപക്ഷം ഭാവിയിൽ വലിയ സാമ്പത്തിക നഷ്ടം ഉണ്ടാകാം. നിങ്ങളുടെ കരാറുകളിൽ ഇത് ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ?',
 cap_en='Always check liability caps, payment timelines, and dispute resolution seats before signing any business contract. Clear terms prevent expensive legal battles later. Have you checked your clauses?',
 cap_mg='Ethoru business karaarilum baadhyatha paridhi, payment vyavasthakal, dispute resolution sthalam enniva vyakthamayirikkanam. Allathapaksham bhaviyil valiya nashtamundaagaam. Niggalde contracts safe aano?')

desk('clk006', 'dev_contract', 'A', 'ആപ്പ് എന്ന് മാത്രം എഴുതി ഒപ്പിട്ടോ?', [('W', 'wide', 'ആപ്പ് എന്ന് മാത്രം എഴുതിയ കരാർ ഒപ്പിട്ടു. നൗഫൽ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഡെലിവറി നിശ്ചയിക്കേണ്ടത് നീ തന്നെ.'), ('W', 'close', 'ജോലി ചെയ്യാൻ അവർക്ക് ഡെഡ്\u200cലൈൻ ഇല്ലേ?'), ('K', 'panel:laptop', 'അവനെക്കൊണ്ട് ഡെലിവറി തീയതിയും ഘട്ടങ്ങളും എഴുതിപ്പിക്കണം.'), ('K', 'panel:tick', 'സോഴ്സ് കോഡ് പൂർണ്ണമായും കമ്പനിക്ക് ലഭിക്കുമെന്ന് വ്യക്തമാക്കുക.'), ('W', 'think:idea', 'എല്ലാ മാറ്റങ്ങളും അവർ സൗജന്യമായി ചെയ്യുമോ?'), ('K', 'wide', 'ഓരോ മാറ്റത്തിനും എന്ത് മാറ്റം വരുമെന്ന് കരാറിൽ കൃത്യമായി പറയുക.'), ('K', 'panel:shield', 'അംഗീകാര മാനദണ്ഡങ്ങൾ മുൻകൂട്ടി വ്യവസ്ഥ ചെയ്യുക.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി പാളുമല്ലോ.'), ('K', 'react:laugh', 'വിവരങ്ങൾ കൃത്യമായാൽ പേടിക്കേണ്ടതില്ലല്ലോ.'), ('W', 'wide', 'ശരി, ഇനി എല്ലാ കരാറും ശ്രദ്ധിക്കാം.')],
 'വ്യക്തമായ സ്കോപ്പ്.\nപണിയും സുരക്ഷിതം.', topics.CTAS['clause'][1], example='നൗഫൽ', theme='faq', opener='docs',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ വികസന കരാറുകളിൽ കൃത്യമായ ഡെലിവറി മാനദണ്ഡങ്ങളും സോഴ്സ് കോഡ് കൈമാറ്റവും എഴുതുക. ഇത്തരം പ്രശ്നങ്ങൾ ഒഴിവാക്കാൻ എന്താണ് ചെയ്യേണ്ടത്?',
 cap_en='Ensure clear scope and source code handover in development contracts. What steps do you follow?',
 cap_mg='വ്യക്തമായ സ്കോപ്പ് ഇല്ലെങ്കിൽ എന്താണ് പ്രശ്നം?')
