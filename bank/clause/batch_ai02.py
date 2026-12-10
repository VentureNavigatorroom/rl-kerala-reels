# clause: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('cld029', 'dev_contract', 'A', 'office', 'സോഫ്റ്റ്\u200cവെയർ വർക്ക്.\nഡെലിവേഴ്സ് ഒന്നും എഴുതിയില്ല.', [('A', 'wide', 'രാഹുലേ, ആപ്പ് പണിതു തരാൻ ഏൽപ്പിച്ചു.\nപക്ഷേ എന്തൊക്കെ വേണം എന്ന് എഴുതിയില്ല.'), ('V', 'V', 'നേഹ, അതൊക്കെ ഓരോന്നായി ചോദിച്ച് തരുമെന്ന് കരുതി.'), ('A', 'A', 'ഡെലിവേഴ്സ് എന്തൊക്കെ എന്ന് കൃത്യമായി വെക്കണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ പണി തീരില്ല.')],
 'സ്കോപ്പ് കൃത്യമായി എഴുതുക.\nഅക്കൗണ്ട് സേഫ്.', topics.CTAS['clause'][1], theme='crm',
 cap_ml='കരാറിൽ ഡെലിവേഴ്സ് എന്തൊക്കെ എന്ന് കൃത്യമായി എഴുതി വെക്കണം. ഇല്ലെങ്കിൽ പണി പാളും.',
 cap_en='Always define deliverables clearly in your contract to avoid endless revisions and disputes.',
 cap_mg='Contract-il deliverables clear aayi ezhuthi vekkanam. Illenkil pani paalum.')

duo('cld030', 'late_payment', 'A', 'library', 'പണം തരാൻ നാല് മാസം!\nകരാറിൽ തീയതി ഇല്ല.', [('A', 'wide', 'അനൂപേ, നാല് മാസമായി പണം തന്നില്ല.\nചോദിച്ചപ്പോൾ കരാറിൽ തീയതി ഇല്ലത്രേ.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് നിയമമില്ലേ?'), ('A', 'A', 'എം.എസ്.എം.ഇ ആക്ട് പ്രകാരം പണം കൊടുക്കേണ്ടത് കൃത്യം സമയത്താണ്.'), ('V', 'wide', 'വൈകിയാൽ പലിശ അടക്കം നൽകേണ്ടി വരും.')],
 'പണ കൊടുക്കൽ തീയതി വെക്കുക.\nനിയമം കൂടെയുണ്ട്.', topics.CTAS['clause'][1], theme='faq',
 cap_ml='കരാറിൽ പണം നൽകേണ്ട തീയതി കൃത്യമായി വെക്കണം. വൈകിയാൽ നിയമപരമായ പലിശ ബാധകമാണ്.',
 cap_en='Always set clear payment dates in contracts. MSMED rules apply for delayed payments.',
 cap_mg='Contract-il payment dates vekkanam. MSMED rules anusarichu interest varum.')

duo('clt032', 'dev_contract', 'A', 'beach', '3 കാര്യം:\nകരാറിൽ നോക്കേണ്ട പ്രധാന കാര്യങ്ങൾ.', [('A', 'wide', 'നിഖിലേ, പുതിയ കരാർ ഒപ്പിടും മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ നോക്കണം.'), ('V', 'V', 'ദിവ്യേ, എന്തൊക്കെയാണ് ആ കാര്യങ്ങൾ?'), ('A', 'A', 'സ്കോപ്പ്, പണം നൽകുന്ന തീയതി, പിന്നെ ഐ.പി ഉടമസ്ഥത.'), ('V', 'wide', 'ഇവ മൂന്നും വ്യക്തമായിരിക്കണം.')],
 'കരാർ ഒപ്പിടും മുൻപ്\nഈ മൂന്ന് കാര്യം ഉറപ്പാക്കുക.', topics.CTAS['clause'][1], theme='tip',
 cap_ml='ഏത് കരാറും ഒപ്പിടും മുൻപ് സ്കോപ്പ്, പണമിടപാട് തീയതി, ഐ.പി അവകാശം എന്നിവ പരിശോധിക്കുക.',
 cap_en='Check scope, payment dates and IP ownership before signing any business contract.',
 cap_mg='Contract oppedum munpu scope, payment dates, IP rights enniva parishodikkuka.')

desk('clk003', 'about_to_sign', 'A', 'ഹേമ ഒപ്പിട്ട കരാറിൽ ഡെഡ്\u200cലൈൻ ഇല്ല!\nഇനി പണം എപ്പോൾ കിട്ടും?', [('W', 'wide', 'ഹേമ പുതിയ വർക്ക് കരാറിൽ ഒപ്പിട്ടു. പക്ഷേ പണം തരുന്ന തീയതി ഇല്ല!'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ചെറിയ സപ്ലയർക്ക് നിയമം വേറെയുണ്ട്.'), ('W', 'close', 'എഴുതി വെച്ചില്ലെങ്കിൽ പിന്നെന്താ നടക്കുക?'), ('K', 'panel:calendar', 'രജിസ്റ്റർ ചെയ്ത സ്ഥാപനങ്ങൾക്ക് തീയതി വേണം.'), ('K', 'panel:clock', 'അല്ലെങ്കിൽ പരമാവധി നാൽപത്തിയഞ്ച് ദിവസത്തിനുള്ളിൽ കിട്ടണം.'), ('W', 'think:notice', 'കരാറിൽ ഇല്ലെങ്കിലും നിയമം ബാധകമാണോ?'), ('K', 'panel:warning', 'എഴുതിയ കരാർ ഇല്ലെങ്കിൽ പതിനഞ്ച് ദിവസത്തിനകം നൽകണം.'), ('K', 'panel:bank', 'വൈകിയാൽ ആർബിഐ നിരക്കിന്റെ മൂന്നിരട്ടി കൂട്ടപ്പലിശ വരും.'), ('W', 'gag:papers', 'ഇത്രയും കർശനമായ വ്യവസ്ഥയാണോ ഇത്!'), ('K', 'react:laugh', 'അതുകൊണ്ട് ഒപ്പിടും മുൻപ് പേമെന്റ് ഡേറ്റ് ശ്രദ്ധിക്കൂ.'), ('W', 'close', 'ഇനി മുതൽ ഞാൻ തീയതി എഴുതി വാങ്ങും.')],
 'കരാറിൽ തീയതി ഇല്ലെങ്കിൽ\nനിയമം പണം വാങ്ങിത്തരും', topics.CTAS['clause'][1], example='ഹേമ', theme='faq', opener='docs',
 cap_ml='കരാറിൽ പണം തരുന്ന തീയതി ഇല്ലെങ്കിൽ എന്ത് സംഭവിക്കും? നിയമം അനുസരിച്ച് നിശ്ചിത ദിവസത്തിനകം പണം നൽകണം. വൈകിയാൽ പലിശ ലഭിക്കും.',
 cap_en='What happens if a contract lacks payment dates? The law mandates timelines and late-payment interest for registered suppliers.',
 cap_mg='Contract payment terms and rules.')

desk('clk004', 'dev_contract', 'A', 'ആപ്പ് പണിഞ്ഞ് കൊടുത്തു.\nസോഴ്സ് കോഡ് ആരാണ്?', [('W', 'wide', 'ആരതി ഡെവലപ്പർക്ക് ആപ്പ് നിർമ്മിക്കാൻ കൊടുത്തു. പക്ഷേ സോഴ്സ് കോഡ് കിട്ടിയില്ല!'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പണം കൊടുത്താൽ കോഡ് നമ്മുടേതാകണം.'), ('W', 'close', 'അവർ കോഡ് തന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('K', 'panel:docs', 'കരാറിൽ ഐപി അഥവാ ബൗദ്ധിക സ്വത്തവകാശം എഴുതണം.'), ('K', 'panel:tick', 'പൂർണ്ണമായ പണം നൽകിയാൽ സോഴ്സ് കോഡ് കമ്പനിക്ക് കൈമാറണം.'), ('W', 'wide', 'അത് കരാറിൽ വ്യക്തമായി ചേർക്കണോ?'), ('K', 'panel:signature', 'അല്ലെങ്കിൽ വെണ്ടർ പക്കൽ തന്നെ കോഡ് നിന്ന് പോകും.'), ('K', 'panel:shield', 'പിന്നീട് മാറ്റങ്ങൾ വരുത്താൻ വലിയ പ്രയാസമാകും.'), ('W', 'gag:shake', 'ഇതുവരെ ഞാൻ ഇത് ശ്രദ്ധിച്ചിരുന്നേയില്ല!'), ('K', 'wide', 'അതുകൊണ്ട് വർക്ക് കരാറിൽ ഐപി ക്ലോസ് നിർബന്ധമാണ്.'), ('W', 'close', 'ഇനി മുതൽ ഞാൻ ഇത് മുൻകൂട്ടി പറയും.')],
 'പണം കൊടുത്തു കഴിഞ്ഞാൽ\nസോഴ്സ് കോഡ് നമ്മുടേതാകണം', topics.CTAS['clause'][1], example='ആരതി', theme='faq', opener='laptop',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ വികസിപ്പിക്കുമ്പോൾ സോഴ്സ് കോഡും ബൗദ്ധിക സ്വത്തവകാശവും ആരുടെ കൈയിലാണ്? പണം നൽകിയ ശേഷം അവ കമ്പനിക്ക് കൈമാറുന്നതാണ് ശരിയായ രീതി.',
 cap_en='Who owns the source code and IP after development? Ensure it is assigned to your company upon payment.',
 cap_mg='Software development contract IP rules.')

