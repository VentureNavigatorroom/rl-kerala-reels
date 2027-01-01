# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld163', 'about_to_sign', 'A', 'office', 'കരാറിൽ വ്യക്തത ഇല്ലെങ്കിൽ പണി\nകിട്ടും', [('A', 'wide', 'രാഹുലേ, ആപ്പ് നിർമ്മിക്കാൻ കൊടുത്തു, ഡെലിവറി തീയതി ഇല്ല.'), ('V', 'V', 'നേഹ, അത് കുഴപ്പമാണോ? പിന്നീട് തർക്കമായാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'സ്വീകാര്യതയ്ക്കുള്ള മാനദണ്ഡങ്ങളും സമയവും എഴുതി വെക്കണം.'), ('V', 'wide', 'വ്യക്തമായ വ്യവസ്ഥകൾ ഉണ്ടെങ്കിൽ മാത്രമേ കരാർ ഒപ്പിടാവൂ.')],
 'വ്യക്തത ഇല്ലാത്ത കരാർ\nബാധ്യതയാകും.', topics.CTAS['clause'][0], theme='faq',
 cap_ml='കരാർ ഒപ്പിടും മുൻപ് അതിലെ വ്യവസ്ഥകൾ കൃത്യമായി പരിശോധിക്കുക. ഡെലിവറി തീയതിയും മറ്റ് വിവരങ്ങളും ഇല്ലെങ്കിൽ വലിയ തർക്കങ്ങൾക്ക് വഴിതെളിയും.\nഈ വിവരം ഉപകാരപ്പെടുമെന്ന് തോന്നുന്ന സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.',
 cap_en='Always check the terms before signing any business agreement. Vague deliverables lead to major disputes later.\nShare this with someone who needs to see it.',
 cap_mg='കരാർ ഒപ്പിടും മുൻപ് ഡെലിവറി തീയതിയും കാര്യങ്ങളും നോക്കണം. വ്യക്തത ഇല്ലെങ്കിൽ പണിയാകും.\nഈ വിവരം സുഹൃത്തുക്കൾക്ക് ഷെയർ ചെയ്യൂ.')

duo('cld166', 'term_sheet', 'A', 'classroom', 'ഇൻവെസ്റ്റർ കരാറിലെ ആപത്ത്', [('A', 'wide', 'ആദർശേ, ഫണ്ടിംഗ് കിട്ടുമ്പോൾ ഇൻവെസ്റ്റർ നൽകുന്ന നിബന്ധനകൾ.'), ('V', 'V', 'നിമ്മീ, ഇതിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ലിക്വിഡേഷൻ പ്രിഫറൻസ് പോലുള്ള വ്യവസ്ഥകൾ പരിശോധിക്കണം.'), ('V', 'wide', 'വ്യവസ്ഥകൾ ശരിയായി മനസ്സിലാക്കിയ ശേഷം മാത്രം മുന്നോട്ട് പോവുക.')],
 'നിബന്ധനകൾ കൃത്യമായി\nപരിശോധിക്കുക.', topics.CTAS['clause'][1], theme='faq',
 cap_ml='നിക്ഷേപകർ നൽകുന്ന ടേം ഷീറ്റിലെ ഓരോ നിബന്ധനയും ബിസിനസിനെ ബാധിക്കാം. ലിക്വിഡേഷൻ പ്രിഫറൻസ് പോലുള്ള കാര്യങ്ങൾ ശ്രദ്ധയോടെ വായിക്കുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Understand investor terms thoroughly before signing any agreement. Check preference clauses carefully.\nWhat questions do you have about this? Comment below and we will make a reel on good questions.',
 cap_mg='ഇൻവെസ്റ്റർ കരാറിലെ നിബന്ധനകൾ ബിസിനസിനെ ബാധിക്കാം. വ്യവസ്ഥകൾ ശ്രദ്ധയോടെ വായിക്കുക.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.')

desk('clk018', 'dev_contract', 'A', 'സോഫ്റ്റ്\u200cവെയർ കോഡ് ആരുടെ?', [('W', 'wide', 'സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കി ജോബി കൊടുത്തു. സോഴ്സ് കോഡ് ആരുടെ കയ്യിലാണ്?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പണം നൽകിയാൽ കോഡ് കമ്പനിക്ക് കൈമാറണം.'), ('W', 'close', 'കരാറിൽ ഇത് എഴുതിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('K', 'panel:docs', 'പണം പൂർണ്ണമായി നൽകുമ്പോൾ സോഴ്സ് കോഡ് കമ്പനിക്ക് കിട്ടണം.'), ('K', 'panel:approved', 'വ്യക്തമായ ഡെലിവറി നിബന്ധനകൾ കരാറിൽ ചേർത്തിരിക്കണം.'), ('W', 'think:search', 'ഡെഡ്\u200cലൈൻ ഇല്ലാത്ത കരാർ ആണെങ്കിലോ?'), ('K', 'panel:notice', 'വ്യക്തമായ ലക്ഷ്യങ്ങളും റിവ്യൂ ഘട്ടങ്ങളും കരാറിൽ വേണം.'), ('K', 'panel:tick', 'പണി പൂർത്തിയായാൽ ഐപി അവകാശം പൂർണ്ണമായി സ്വന്തമാക്കുക.'), ('W', 'gag:shake', 'ഇതൊക്കെ നേരത്തെ അറിയേണ്ടതായിരുന്നു!'), ('K', 'wide', 'ശരിയായ കരാർ ഉണ്ടാക്കിയാൽ പിന്നീട് തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'കോഡ് സ്വന്തമാക്കൂ\nകരാർ കൃത്യമാക്കൂ', topics.CTAS['clause'][1], example='ജോബി', theme='faq', opener='laptop',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ നിർമ്മാണ കരാറുകളിൽ സോഴ്സ് കോഡ് ആർക്ക് ലഭിക്കുമെന്ന് വ്യക്തമായി എഴുതണം.',
 cap_en='Ensure software development contracts clearly state that source code and IP belong to the company upon payment.',
 cap_mg='സോഫ്റ്റ്\u200cവെയർ കരാറുകളിൽ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?')

