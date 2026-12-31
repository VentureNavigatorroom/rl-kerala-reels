# contract: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd157', 'client_deal', 'A', 'office', 'വാട്സാപ്പിലെ കരാർ\nകോടതിയിൽ എടുക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റിന്റെ വർക്ക് എല്ലാം കഴിഞ്ഞു, പക്ഷേ ഇപ്പോൾ പണം തരാൻ അവർ മടിക്കുന്നു.'), ('V', 'V', 'നേഹ, നമ്മൾ തമ്മിൽ കരാർ ഒന്നും എഴുതിയിട്ടില്ലല്ലോ എന്ന് അവർ ചോദിക്കുന്നു.'), ('A', 'A', 'വാട്സാപ്പ് മെസ്സേജും ഇമെയിലും തെളിവായി നൽകാം, പക്ഷേ ഒപ്പിട്ട കരാറാണ് ഏറ്റവും നല്ലത്.'), ('V', 'wide', 'ഡീൽ ഉറപ്പിക്കുമ്പോൾ തന്നെ നിബന്ധനകൾ എഴുതി ഒപ്പിടുന്നത് വലിയ തലവേദന ഒഴിവാക്കും.')],
 'മെസ്സേജ് മാത്രം പോരാ\nകരാർ എഴുതി ഒപ്പിടണം', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ബിസിനസ് ഇടപാടുകൾ വാട്സാപ്പിൽ മാത്രം ഉറപ്പിക്കുന്നത് സുരക്ഷിതമാണോ? കോടതിയിൽ മെസ്സേജുകൾ തെളിവായി നൽകാൻ കഴിയുമെങ്കിലും ഒരു കരാർ എഴുതി ഒപ്പിടുന്നതാണ് എപ്പോഴും നല്ലത്. നിങ്ങളുടെ ബിസിനസ് സുരക്ഷിതമാണോ?',
 cap_en='Is confirming deals on WhatsApp enough for your business? While messages can serve as evidence, a signed written contract is much stronger. Are you protecting your business interests correctly?',
 cap_mg='Business deals WhatsApp-il mathram urappikkunnathu surakshithamaano? Court-il messages thelivaayi nalkamengilum oru kararu ezhuthi oppidunnathaanu eppozhum nallathu. Ningalude business surakshithamaano?')

duo('kcd158', 'staff_contract', 'B', 'classroom', 'സ്റ്റാഫ് ചെയ്ത ജോലി\nകമ്പനിക്ക് സ്വന്തമോ?', [('A', 'wide', 'ആദർശേ, ഞങ്ങളുടെ സ്റ്റാഫ് ചെയ്ത ഡിസൈനുകൾ അവർ സ്വന്തം പോർട്ട്ഫോളിയോയിൽ ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'നിമ്മീ, അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ IP അതായത് ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി ആർക്കാണെന്ന് എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'ജോലി സമയത്ത് ചെയ്യുന്ന കാര്യങ്ങൾ കമ്പനിക്ക് സ്വന്തമാണെന്ന് കരാറിൽ വ്യക്തമാക്കണം.'), ('V', 'wide', 'രഹസ്യങ്ങൾ സൂക്ഷിക്കാനും ഉടമസ്ഥാവകാശം ഉറപ്പാക്കാനും കൃത്യമായ കരാർ വേണം.')],
 'IP ആർക്ക് സ്വന്തം?\nകരാറിൽ വ്യക്തമാക്കണം', topics.CTAS['contract'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ജീവനക്കാർ ചെയ്യുന്ന ജോലിയുടെ ഉടമസ്ഥാവകാശം ആർക്കാണ്? ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി അഥവാ IP ആർക്ക് സ്വന്തമാണെന്ന് കരാറിൽ കൃത്യമായി എഴുതണം. ഇതിനെക്കുറിച്ച് നിങ്ങൾക്ക് കൂടുതൽ അറിയാമോ?',
 cap_en='Who owns the work done by your employees? It is crucial to specify Intellectual Property (IP) ownership in your employment contracts. Do you have these clauses in your agreements?',
 cap_mg='Ningalude jeevanakkaar cheyyunna joliyude udamasthavakaasham aarkkaanu? IP aarkku swanthamanennu kararu ezhuthumpol prathyekam d d d d d d d d d d d d d d d d ശ്രദ്ധിക്കണം. Ithinekkurichu ningalkku ariyaamo?')

duo('kcd159', 'vendor_deal', 'B', 'metro', 'സപ്ലയർ തന്ന സാധനം\nകേടായാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, സപ്ലയർ തന്ന മെറ്റീരിയൽ ക്വാളിറ്റി കുറവാണ്, പക്ഷേ പണം തിരികെ തരുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, വെണ്ടർ കരാറിൽ സാധനങ്ങളുടെ ഗുണനിലവാരത്തെയും തിരിച്ചെടുക്കുന്നതിനെയും കുറിച്ച് പറഞ്ഞിട്ടുണ്ടോ?'), ('A', 'A', 'ഡെലിവറി വൈകിയാലും സാധനം കേടായാലും എന്ത് ചെയ്യണമെന്ന് കരാറിൽ മുൻകൂട്ടി എഴുതണം.'), ('V', 'wide', 'സ്പെസിഫിക്കേഷനും ഡെലിവറി സമയവും കരാറിൽ ഉണ്ടെങ്കിൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'വെണ്ടർ കരാറിൽ\nക്വാളിറ്റി ഉറപ്പാക്കാം', topics.CTAS['contract'][1], theme='crm',
 cap_ml='സപ്ലയർ നൽകുന്ന സാധനങ്ങൾക്ക് ഗുണനിലവാരം കുറവാണെങ്കിൽ എന്ത് ചെയ്യും? വെണ്ടർ കരാറിൽ ഗുണനിലവാരത്തെക്കുറിച്ചും ഡെലിവറി സമയത്തെക്കുറിച്ചും വ്യക്തമായ നിബന്ധനകൾ വേണം. നിങ്ങളുടെ വെണ്ടർ കരാറുകൾ കൃത്യമാണോ?',
 cap_en='What happens if your supplier delivers low-quality goods? Your vendor agreement must include specific terms about quality and delivery timelines. Are your vendor contracts robust enough?',
 cap_mg='Supplier nalkunna saadhanangalkku gunanilvaaram kuravaanengil enth cheyyum? Vendor agreement-il gunanilvaarathinekkurichum delivery samayathekkurichum vyakthamaaya nibandhanakal venam. Ningalude vendor contracts krithyamaano?')

duo('kcd162', 'freelance_service', 'A', 'home', 'ഫ്രീലാൻസ് വർക്ക് പകുതിക്ക്\nനിന്നുപോയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'അരുണേ, ഞാൻ ഒരു ഫ്രീലാൻസർക്ക് അഡ്വാൻസ് നൽകി, പക്ഷേ പണി തീർക്കാതെ അയാൾ മുങ്ങി.'), ('V', 'V', 'സ്നേഹേ, സർവീസ് അഗ്രീമെന്റിൽ വർക്കിന്റെ വ്യാപ്തിയും ടെർമിനേഷൻ ക്ലോസും ഉണ്ടായിരുന്നോ?'), ('A', 'A', 'ജോലി നിർത്തിയാൽ എന്ത് സംഭവിക്കുമെന്ന് കരാറിൽ എഴുതിയാൽ തർക്കം ഒഴിവാക്കാം.'), ('V', 'wide', 'പണം നൽകുന്ന രീതിയും ഡെലിവറി സമയവും കരാറിൽ കൃത്യമായി രേഖപ്പെടുത്തണം.')],
 'ഫ്രീലാൻസ് കരാർ വേണം\nനിങ്ങളുടെ സുഹൃത്തിന് അയക്കൂ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ഫ്രീലാൻസർമാരുമായി ഇടപെടുമ്പോൾ പണം നഷ്ടപ്പെടാതിരിക്കാൻ കൃത്യമായ സർവീസ് അഗ്രീമെന്റ് ആവശ്യമാണ്. ജോലി കൃത്യസമയത്ത് തീർത്തില്ലെങ്കിൽ എന്ത് ചെയ്യണമെന്ന് കരാറിൽ വ്യക്തമാക്കണം. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='To avoid losing money with freelancers, a clear service agreement is essential. Terms regarding work scope and termination help resolve disputes easily. Send this to a friend starting a new business.',
 cap_mg='Freelancer-maaruyaayi idapedumpol panam nashtappedaathirikkan krithyamaaya service agreement aavashyamaanu. Joli krithyasamayath theerthillengil enth cheyyannennu kararil vyakthamaakkanam. Puthiya business thudangunna suhruthinu ithu ayachu kodukkoo.')

desk('kck005', 'client_deal', 'A', 'ക്ലയന്റ് ഡീൽ ചാറ്റിൽ ഉറപ്പിച്ചു.\nപണം തരാതെ മുങ്ങിയോ?', [('W', 'wide', 'ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചു. പണം തരാതെ ക്ലയന്റ് മുങ്ങിയോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ കരാർ എഴുതണം.'), ('W', 'close', 'ചാറ്റ് തെളിവല്ലേ പിന്നെ എന്തിനാ കരാർ?'), ('K', 'panel:docs', 'ആയിഷ ഡീൽ ഉറപ്പിച്ചപ്പോൾ തന്നെ ഒപ്പുവെച്ച കരാർ വാങ്ങി.'), ('K', 'panel:tick', 'വർക്കും പണവും കൃത്യമായി അതിൽ പറഞ്ഞിരുന്നു.'), ('W', 'think:notice', 'ചാറ്റ് മാത്രം പോരെ എന്നാണോ പറയുന്നത്?'), ('K', 'panel:search', 'ഡെലിവറി സമയവും തുകകളും കൃത്യമായി കരാറിൽ വേണം.'), ('K', 'panel:shield', 'തർക്കം വരുമ്പോൾ വ്യക്തമായ കരാർ നിന്നെ രക്ഷിക്കും.'), ('W', 'gag:papers', 'ശരി, ഇനി എല്ലാത്തിനും എഴുതിയ കരാർ വെക്കാം.'), ('K', 'react:laugh', 'അത് തന്നെയാ നല്ലത്, സുരക്ഷിതമായി ബിസിനസ് നടത്താം.'), ('W', 'close', 'തീർച്ചയായും, ഇനിമുതൽ ശ്രദ്ധിക്കാം.')],
 'കരാർ കരുത്താണ്;\nസുരക്ഷിതം.', topics.CTAS['contract'][0], example='ആയിഷ', theme='faq', opener='chat',
 cap_ml='ചാറ്റിൽ മാത്രം ഡീൽ ഉറപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കുക. ഒപ്പുവെച്ച കരാർ എപ്പോഴും സുരക്ഷിതമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en="Don't rely only on chats for deals. Always use a proper written contract.",
 cap_mg='ക്ലയന്റ് ഡീൽ ചാറ്റിൽ ഉറപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?')

