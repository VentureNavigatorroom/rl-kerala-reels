# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd207', 'founder_raising', 'A', 'office', 'പാർട്ണർഷിപ്പിൽ ഫണ്ട് ഇറക്കാൻ\nപറ്റുമോ?', [('A', 'wide', 'രാഹുലേ, പാർട്ണർഷിപ്പ് സ്ഥാപനത്തിന് ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ കഴിയില്ല.'), ('V', 'V', 'നേഹ, അപ്പോൾ നിക്ഷേപകർക്ക് ഓഹരികൾ നൽകാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഇല്ല, പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമാണ് അതിന് നിയമപരമായ അനുവാദമുള്ളത്.'), ('V', 'wide', 'ഫണ്ട് സ്വീകരിക്കാൻ ആദ്യം കമ്പനിയായി രജിസ്റ്റർ ചെയ്യുക.')],
 'ഇക്വിറ്റി നിക്ഷേപത്തിന്\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണം', topics.CTAS['inv'][0], theme='faq',
 cap_ml='പാർട്ണർഷിപ്പിലും എൽ.എൽ.പിയിലും ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ സാധിക്കില്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി മാത്രമാണ് ഓഹരികൾ നൽകി നിക്ഷേപം സ്വീകരിക്കാൻ അർഹതയുള്ളത്. നിങ്ങളുടെ ബിസിനസ്സ് ഘടനയെക്കുറിച്ച് എന്താണ് അഭിപ്രായം?',
 cap_en='Partnerships and LLPs cannot issue shares to take equity investments. Only a private limited company has the legal provision for it. What is your take on business structuring?',
 cap_mg='Partnership-ilum LLP-yilum equity nkshepam edukkan pattilla. Private limited company mathramanu ohariyanam nalki nkshepam edukkan sadhikkunnathu. Ningalude business structure enthanu?')

duo('vd208', 'family_money', 'A', 'home', 'വീട്ടിൽ നിന്ന് വാങ്ങിയ പണത്തിന്\nപേപ്പർ വേണോ?', [('A', 'wide', 'അരുണേ, അമ്മ തന്ന പണത്തിന് ഷെയർ കൊടുക്കേണ്ടി വരുമോ?'), ('V', 'V', 'സ്നേഹേ, കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങിയാലും ഇൻവെസ്റ്റ്മെന്റ് അതുപോലെ തന്നെയാണ്.'), ('A', 'A', 'അതിന് ഷെയർ അഗ്രിമെന്റും കൃത്യമായ ഫയലിംഗും ആവശ്യമുണ്ട്.'), ('V', 'wide', 'കുടുംബമായാലും രേഖകൾ കൃത്യമായി സൂക്ഷിക്കുക.')],
 'കുടുംബ നിക്ഷേപത്തിനും\nരേഖകൾ നിർബന്ധം', topics.CTAS['inv'][1], theme='crm',
 cap_ml='കുടുംബാംഗങ്ങളിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങുമ്പോൾ അത് വെറുമൊരു കൈമാറ്റമല്ല. ഷെയറുകളും കൃത്യമായ രേഖകളും നൽകിയില്ലെങ്കിൽ പിന്നീട് നിയമപരമായ പ്രശ്നങ്ങൾ ഉണ്ടായേക്കാം. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Money from family and friends is still an investment that requires shares, agreements, and proper filings. Share your thoughts on this.',
 cap_mg='Family-yil ninnu panam vangumbol athu verumoru kaimattamalla. Share-ukalum kooti rekhakal nalkiyillel pnnod prasangam varum. Ningalude abhiprayam enthanu?')

duo('vt211', 'cofounder_split', 'A', 'metro', '3 കാര്യം: ഷെയർ ഹോൾഡേഴ്സ് അഗ്രിമെന്റ്\nഅറിയേണ്ടത്', [('A', 'wide', 'കിരണേ, ഷെയർ അഗ്രിമെന്റിലെ നിബന്ധനകൾ കമ്പനിയെ മാത്രം ബാധിക്കുമോ?'), ('V', 'V', 'അഞ്ജലീ, അല്ല, ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ എഴുതിയാൽ മാത്രമേ കമ്പനിക്ക് പൂർണ്ണമായി ബാധകമാകൂ.'), ('A', 'A', 'ഇല്ലെങ്കിൽ ഷെയർ ട്രാൻസ്ഫർ നിയന്ത്രണങ്ങൾ കമ്പനി പാലിക്കണമെന്നില്ല.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി രേഖകളിൽ ഉൾപ്പെടുത്തുക.')],
 'അർട്ടിക്കിൾസിൽ എഴുതിയാൽ\nമാത്രമേ നിയമപരമാകൂ', topics.CTAS['inv'][0], theme='tip',
 cap_ml='ഷെയർ ഹോൾഡേഴ്സ് അഗ്രിമെന്റിലെ പ്രധാന അവകാശങ്ങൾ കമ്പനിയെ ബാധിക്കണമെങ്കിൽ അത് ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഭേദഗതി ചെയ്യണം. ഈ ടിപ്പ് ഉപകാരപ്പെട്ടോ?',
 cap_en="Shareholders' agreement rights bind the company only if written into the Articles of Association. Did you find this tip helpful?",
 cap_mg='SHA rights company-kku badhakamakanamengil athu AoA-il eluthanam. ee tip upayogappetto?')

duo('vd212', 'founder_raising', 'A', 'classroom', 'ടേം ഷീറ്റിലെ വ്യവസ്ഥകൾ പിന്നീട്\nമാറ്റാൻ പറ്റുമോ?', [('A', 'wide', 'ആദർശേ, ടേം ഷീറ്റ് ഒപ്പിട്ടുകഴിഞ്ഞാൽ പിന്നെ അതിൽ മാറ്റങ്ങൾ വരുത്താമോ?'), ('V', 'V', 'നിമ്മീ, ടേം ഷീറ്റിലെ ഭൂരിഭാഗം വ്യവസ്ഥകളും നിയമപരമായി ബാധകമല്ലാത്തവയാണ്.'), ('A', 'A', 'എങ്കിലും രഹസ്യസ്വഭാവം, എക്സ്ക്ലൂസിവിറ്റി തുടങ്ങിയവ ഒപ്പിട്ട നിമിഷം മുതൽ ബാധകമാകും.'), ('V', 'wide', 'ഒപ്പിടുമ്പോൾ തന്നെ നിബന്ധനകൾ ശ്രദ്ധയോടെ വായിക്കുക.')],
 'ചില നിബന്ധനകൾ\nഒപ്പിട്ട ഉടൻ ബാധകം', topics.CTAS['inv'][1], theme='crm',
 cap_ml='ടേം ഷീറ്റിലെ എല്ലാ കാര്യങ്ങളും ഒരേപോലെ അല്ല പ്രവർത്തിക്കുന്നത്. രഹസ്യസ്വഭാവം പോലുള്ള കാര്യങ്ങൾ ഒപ്പിട്ട ഉടൻ ബാധകമാകും. ഇത് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Most term sheet clauses are non-binding, but confidentiality and exclusivity bind from signing. Send this to a friend who needs it.',
 cap_mg='Term sheet clause-ukal ellam non-binding alla, confidentiality sign cheytha udan badhakamakum. Ithu ningalude friends-nu ayachu kodukku.')

desk('vk011', 'founder_raising', 'A', 'ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണോ?', [('W', 'wide', 'എന്റെ എൽഎൽപിയിലേക്ക് ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ പറ്റുമാകും അല്ലേ?'), ('K', 'react:shock', 'ഇല്ല. പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം എടുക്കാൻ പറ്റൂ.'), ('W', 'close', 'ശരത് എൽഎൽപി വഴി ഇൻവെസ്റ്റ്മെന്റ് വാങ്ങിയത് എങ്ങനെയാണ്?'), ('K', 'panel:office', 'ശരത് ആദ്യം ബിസിനസ് പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയാക്കി മാറ്റി.'), ('K', 'panel:docs', 'അതിനുശേഷം മാത്രമാണ് പുതിയ ഓഹരികൾ നൽകി നിക്ഷേപം സ്വീകരിച്ചത്.'), ('W', 'think:shop', 'അപ്പോൾ എൽഎൽപിക്കും പാർട്ണർഷിപ്പിനും ഓഹരി നൽകാൻ കഴിയില്ലേ?'), ('K', 'panel:rejected', 'ഇല്ല, എൽഎൽപിക്കും പാർട്ണർഷിപ്പിനും ഓഹരികൾ ഇറക്കാൻ നിയമപരമായി കഴിയില്ല.'), ('K', 'panel:approved', 'ഇൻവെസ്റ്റർമാർക്ക് ഷെയർ നൽകണമെങ്കിൽ പ്രൈവറ്റ് ലിമിറ്റഡ് നിർബന്ധമാണ്.'), ('W', 'gag:papers', 'എന്നാൽ ഇപ്പോൾ തന്നെ പ്രൈവറ്റ് ലിമിറ്റഡ് ആക്കാൻ നോക്കട്ടെ!'), ('K', 'react:laugh', 'കൃത്യമായ നിയമങ്ങൾ മനസ്സിലാക്കി ബിസിനസ്സ് മുന്നോട്ട് കൊണ്ടുപോകൂ.'), ('W', 'close', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ!')],
 'ഇക്വിറ്റി എടുക്കാൻ\nപ്രൈവറ്റ് ലിമിറ്റഡ് വേണം', topics.CTAS['inv'][0], example='ശരത്', theme='faq', opener='docs',
 cap_ml='ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ സാധിക്കൂ. എൽഎൽപിക്കോ പാർട്ണർഷിപ്പിനോ ഷെയറുകൾ നൽകാൻ കഴിയില്ല. കൂടുതൽ വിവരങ്ങൾക്ക് INVEST എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ എഴുതുമോ?',
 cap_en='Only a private limited company can issue equity shares to investors. LLPs and partnerships cannot issue shares. Comment INVEST to learn more. What questions do you have?',
 cap_mg='Equity nikshepam edukkaan Private Limited company thanne venam. LLPkkum partnership-num shares nalkaan kayiyilla. Kooduthal ariyaan INVEST enn comment cheyyu.')
