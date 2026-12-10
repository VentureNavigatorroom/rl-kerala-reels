# contract: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd025', 'vendor_deal', 'A', 'office', 'സപ്ലയർ വൈകിയാൽ\nനഷ്ടം ആര് തരും?', [('A', 'wide', 'രാഹുലേ, മെറ്റീരിയൽ വന്നില്ല, സൈറ്റിൽ പണി മൊത്തം പടപടാന്ന് നിൽക്കുകയാണ്.'), ('V', 'V', 'നേഹ, സപ്ലയറോട് ചോദിച്ചില്ലേ? കരാറിൽ ഡെലിവറി ഡേറ്റ് ഉണ്ടോ?'), ('A', 'A', 'എണ്ണം മാത്രമേ ഉള്ളൂ. വൈകിയാൽ എന്ത് ചെയ്യണമെന്ന് എഴുതിയില്ല.'), ('V', 'wide', 'ഡെലിവറി ടൈംലൈനും ലേറ്റ് ഫീസും കരാറിൽ വേണം. അല്ലെങ്കിൽ നമ്മൾ കുടുങ്ങും.')],
 'ഡെലിവറി ഡേറ്റും പെനാൽറ്റിയും\nകരാറിൽ കൃത്യമാക്കൂ', topics.CTAS['contract'][1], theme='new',
 cap_ml='സപ്ലയർ സാധനങ്ങൾ എത്തിക്കാൻ വൈകിയാൽ നിങ്ങളുടെ ബിസിനസ് നഷ്ടത്തിലാകാം. വെണ്ടർ കരാറിൽ കൃത്യമായ ഡെലിവറി തീയതിയും അത് പാലിച്ചില്ലെങ്കിൽ ഉള്ള പിഴയും ചേർക്കേണ്ടത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ വെണ്ടർ കരാറുകൾ കൃത്യമാണോ?',
 cap_en='Delayed supplies can hurt your business. Always include strict delivery timelines and penalty clauses in your vendor agreements to protect your operations. Are your vendor contracts solid?',
 cap_mg='Supplier saadhanangal ethikkaan vaikiyaal ningalude business nashtathilaakaam. Vendor agreementil delivery dateum penalty clauseum nirbandhamayi cherkkanam. Ningalude vendor contracts okke correct aano?')

duo('kcd026', 'freelance_service', 'A', 'home', 'വാട്സാപ്പിലെ മെസ്സേജ്\nകോടതിയിൽ തെളിവാകുമോ?', [('A', 'wide', 'അരുണേ, ക്ലയന്റ് പണം തരുന്നില്ല, വാട്സാപ്പിൽ ഡീൽ ഉറപ്പിച്ചത് കാണിച്ചാൽ മതിയോ?'), ('V', 'V', 'സ്നേഹേ, മെസ്സേജ് തെളിവാക്കാം, പക്ഷെ ഒപ്പിട്ട കരാറിനോളം പവർ അതിനില്ല.'), ('A', 'A', 'സ്റ്റാമ്പ് പേപ്പറിൽ വേണമായിരുന്നോ? ഇതിപ്പോൾ ആകെ കൺഫ്യൂഷൻ ആയല്ലോ.'), ('V', 'wide', 'കേരള സ്റ്റാമ്പ് ആക്ട് 1959 അനുസരിച്ച് സ്റ്റാമ്പ് ചെയ്ത കരാറാണ് ഏറ്റവും സേഫ്.')],
 'മെസ്സേജ് നല്ലത്\nകരാർ അതിലും നല്ലത്', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ബിസിനസ് ഇടപാടുകൾ വാട്സാപ്പിൽ ഉറപ്പിക്കുന്നത് എളുപ്പമാണ്, പക്ഷെ നിയമപരമായി ഒരു കരാർ ഒപ്പിടുന്നതാണ് ഏറ്റവും സുരക്ഷിതം. കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം സ്റ്റാമ്പ് ഡ്യൂട്ടി അടച്ച കരാറുകൾക്ക് കോടതിയിൽ കൂടുതൽ മൂല്യമുണ്ട്. നിങ്ങൾ കരാറുകൾ കൃത്യമായി ഒപ്പിടാറുണ്ടോ?',
 cap_en="While messages can prove a deal, a signed and stamped contract is far stronger in court under the Kerala Stamp Act. Don't rely solely on chats for big deals. Do you sign formal contracts?",
 cap_mg='Business idapaadukal WhatsAppil urappikkunnathinekaal nallath sign cheytha karaarukal aanu. Kerala Stamp Act prakaaram stamp cheytha agreements aanu courtil nallath. Ningal contracts sign cheyyaarundo?')

duo('kcd027', 'staff_contract', 'A', 'office', 'സ്റ്റാഫ് പോയപ്പോൾ\nപഴയ ഡിസൈനും കൊണ്ടുപോയി', [('A', 'wide', 'രാഹുലേ, ഡിസൈനർ ജോലി വിട്ടു, അയാൾ ചെയ്ത വർക്കുകൾ അയാളുടേതാണെന്ന് പറയുന്നു.'), ('V', 'V', 'നേഹ, കരാറിൽ ഐപി ക്ലോസ് ഇല്ലായിരുന്നോ? ആരാണ് ഓണർ എന്ന് എഴുതിയില്ലേ?'), ('A', 'A', 'അപ്പോയിന്റ്മെന്റ് ലെറ്ററിൽ ശമ്പളം മാത്രമേ ഉള്ളൂ, ബാക്കിയൊന്നും ശ്രദ്ധിച്ചില്ല.'), ('V', 'wide', 'ജോലി സമയത്ത് ചെയ്യുന്ന വർക്കിന്റെ ഓണർഷിപ്പ് കമ്പനിക്കാണെന്ന് കരാറിൽ വേണം.')],
 'ഐപി ഓണർഷിപ്പ് കരാറിൽ\nഉറപ്പായും ചേർക്കണം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ജീവനക്കാർ ചെയ്യുന്ന ജോലിയുടെ ഉടമസ്ഥാവകാശം ആർക്കാണെന്ന് കരാറിൽ വ്യക്തമാക്കണം. ഐപി അഥവാ ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി ക്ലോസ് ഇല്ലാത്തത് ഭാവിയിൽ വലിയ പ്രശ്നങ്ങൾക്ക് കാരണമാകും. നിങ്ങളുടെ സ്റ്റാഫ് കോൺട്രാക്ടിൽ ഈ ക്ലോസ് ഉണ്ടോ?',
 cap_en='Who owns the work your staff creates? Without an IP ownership clause in the employment contract, your business could lose its assets. Is your IP protected in your staff contracts?',
 cap_mg='Staff cheyyunna joliyude udamastha-avakaasham aarkkaanennu agreementil venam. IP clause illatha contracts businessinu apakadamaanu. Ningalude staff contractil ee clause undo?')

duo('kcd028', 'unpaid_dues', 'A', 'beach', 'ഇൻവെസ്റ്റർ വരുന്നു\nപഴയ കരാറുകൾ എവിടെ?', [('A', 'wide', 'നിഖിലേ, ഇൻവെസ്റ്റർ ഡ്യൂ ഡിലിജൻസ് തുടങ്ങാൻ പോകുന്നു, ഞാൻ എന്ത് റെഡിയാക്കണം?'), ('V', 'V', 'ദിവ്യേ, നിങ്ങളുടെ മെയിൻ ക്ലയന്റുകളുടെയും വെണ്ടർമാരുടെയും കരാറുകൾ ആദ്യം എടുക്കൂ.'), ('A', 'A', 'അതൊക്കെ നോക്കുമോ? വെറും ഫിനാൻഷ്യൽസ് മാത്രം പോരെ?'), ('V', 'wide', 'കരാറിലെ റിസ്കുകളും പേയ്മെന്റ് ടേംസും ഇൻവെസ്റ്റർമാർ കൃത്യമായി പരിശോധിക്കും.')],
 'ഇൻവെസ്റ്റർ നോക്കുന്നത്\nനിങ്ങളുടെ കരാറുകളാണ്', topics.CTAS['contract'][0], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിൽ നിക്ഷേപം വരണമെങ്കിൽ കരാറുകൾ കൃത്യമായിരിക്കണം. ഡ്യൂ ഡിലിജൻസ് സമയത്ത് ഇൻവെസ്റ്റർമാർ പ്രധാന കരാറുകൾ പരിശോധിക്കും. നിങ്ങളുടെ ബിസിനസ് കരാറുകൾ ഒരു ഓർഡറിൽ സൂക്ഷിച്ചിട്ടുണ്ടോ?',
 cap_en='Investors check your key customer and vendor contracts during due diligence. Strong, clear contracts show your business is professional and low-risk. Are your contracts ready for inspection?',
 cap_mg='Investment varumpol investor ningalude main agreements parishodhikkum. Due diligence samayathu contracts ellam orderil aayirikkunnath nallathaanu. Ningalude business contracts ready aano?')

duo('kcd029', 'client_deal', 'B', 'metro', 'അഞ്ച് കൊല്ലത്തെ കരാർ\nരജിസ്റ്റർ ചെയ്തില്ലെങ്കിൽ?', [('A', 'wide', 'കിരണേ, ഷോപ്പ് അഞ്ച് വർഷത്തേക്ക് ലീസിന് എടുത്തു, വെറും സ്റ്റാമ്പ് പേപ്പറിൽ ഒപ്പിട്ടു.'), ('V', 'V', 'അഞ്ജലീ, കൂടുതൽ കാലത്തേക്കുള്ള ലീസ് കരാറുകൾ രജിസ്റ്റർ ചെയ്യേണ്ടതുണ്ട് കേട്ടോ.'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്തില്ലെങ്കിൽ എന്തെങ്കിലും കുഴപ്പമുണ്ടോ? വെറുതെ എന്തിനാ?'), ('V', 'wide', 'തർക്കം വന്നാൽ രജിസ്റ്റർ ചെയ്യാത്ത കരാർ തെളിവായി കോടതി സ്വീകരിക്കില്ല.')],
 'ദീർഘകാല ലീസ് കരാറുകൾ\nരജിസ്റ്റർ ചെയ്യാൻ മറക്കല്ലേ', topics.CTAS['contract'][0], theme='new',
 cap_ml='ദീർഘകാലത്തേക്കുള്ള ലീസ് കരാറുകൾ നിയമപരമായി രജിസ്റ്റർ ചെയ്യേണ്ടതുണ്ട്. രജിസ്റ്റർ ചെയ്യാത്ത കരാറുകൾ കോടതിയിൽ തെളിവായി ഹാജരാക്കാൻ ബുദ്ധിമുട്ടായിരിക്കും. കടയോ ഓഫീസോ വാടകയ്ക്ക് എടുക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Long-term lease agreements must be registered to be legally binding. Unregistered leases can be rejected as evidence in court. Send this to a friend who is renting a shop.',
 cap_mg='Kooduthal kaalathekkulla lease agreements register cheyyanam. Register cheyyatha karaarukal courtil thelivaayi swikarikilla. Shop vaadakaikku edukunna koottukaaranu ithu ayച്ചു kodukku.')

duo('kcd030', 'vendor_deal', 'B', 'rooftop', 'ഇ-സ്റ്റാമ്പിംഗ് എന്നാൽ എന്ത്?\nവക്കീൽ ഓഫീസിൽ പോകണോ?', [('A', 'wide', 'ശ്യാമേ, കരാർ ഒപ്പിടാൻ സ്റ്റാമ്പ് പേപ്പർ വാങ്ങാൻ നടക്കുകയാണ്, ഇതിന് വല്ല വഴിയുമുണ്ടോ?'), ('V', 'V', 'ആര്യേ, ഇപ്പോൾ ഓൺലൈനായി ഇ-സ്റ്റാമ്പിംഗ് ചെയ്യാം, എളുപ്പത്തിൽ പണി തീരും.'), ('A', 'A', 'ഫിസിക്കൽ പേപ്പർ വേണ്ടേ? ഇതിന് നിയമസാധുത ഉണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, കേരളത്തിൽ ഇ-സ്റ്റാമ്പിംഗ് സർക്കാരിന്റെ പോർട്ടൽ വഴി ചെയ്യാം.')],
 'ഇ-സ്റ്റാമ്പിംഗ് വഴി കരാറുകൾ\nവേഗത്തിൽ തയ്യാറാക്കാം', topics.CTAS['contract'][1], theme='faq',
 cap_ml='കരാറുകൾക്കായി സ്റ്റാമ്പ് പേപ്പർ തേടി നടക്കേണ്ട ആവശ്യമില്ല. ഇ-സ്റ്റാമ്പിംഗ് വഴി ഓൺലൈനായി തന്നെ സ്റ്റാമ്പ് ഡ്യൂട്ടി അടച്ച് കരാറുകൾ തയ്യാറാക്കാം. ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ പാർട്ണർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='No need to hunt for physical stamp papers anymore. E-stamping is available in Kerala for quick and legal business agreements. Send this to your business partner.',
 cap_mg='Agreements thayaaraakkan e-stamping upayogikkaam. Online aayi stamp duty adachu karaarukal thayaaraakkaam. Business thudangunna ningalude partneru ithu ayachu kodukku.')

duo('kct031', 'client_deal', 'A', 'office', '3 കാര്യം:\nകരാറിൽ നോക്കേണ്ടത്', [('A', 'wide', 'രാഹുലേ, പുതിയ ക്ലയന്റുമായി കരാർ ഒപ്പിടുകയാണ്, എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹ, ആദ്യം സ്കോപ്പ് ഓഫ് വർക്ക് നോക്കണം, എന്തൊക്കെ ചെയ്യുമെന്ന് കൃത്യമായി എഴുതണം.'), ('A', 'A', 'പേയ്മെന്റ് ടേംസും ഡിസ്പ്യൂട്ട് സോൾവ് ചെയ്യേണ്ട രീതിയും ഉണ്ടോ എന്ന് നോക്കൂ.'), ('V', 'wide', 'ടെർമിനേഷൻ ക്ലോസ് ഉണ്ടോ എന്നും നോക്കണം, കരാർ എങ്ങനെ അവസാനിപ്പിക്കാം?')],
 'സ്കോപ്പ്, പേയ്മെന്റ്, ടെർമിനേഷൻ\nകൃത്യമായി പരിശോധിക്കൂ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഒരു ബിസിനസ് കരാറിൽ സ്കോപ്പ് ഓഫ് വർക്ക്, പേയ്മെന്റ് ടേംസ്, ടെർമിനേഷൻ എന്നിവ കൃത്യമായിരിക്കണം. ഇത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങളുടെ കരാറുകളിൽ ഈ മൂന്ന് കാര്യങ്ങൾ ഉണ്ടോ?',
 cap_en='Check for scope of work, payment terms, and termination clauses in every contract. These three points save you from major business disputes. Are these clear in your contracts?',
 cap_mg='Business agreementil scope of work, payment terms, termination ennivayundu ennu urappakkuka. Tharkangal ozhivaakkaan ithu sahayikkum. Ningalude contractil ithu undo?')

desk('kck001', 'client_deal', 'A', 'വാട്സാപ്പിൽ ക്ലയന്റ് ഡീൽ ഉറപ്പിച്ചു.\nവർക്ക് ചെയ്താൽ പണം കിട്ടുമോ?', [('W', 'wide', 'വാട്സാപ്പിൽ ഡീൽ ഉറപ്പിച്ചു. വർക്ക് ചെയ്താൽ പണം കിട്ടുമോ?'), ('K', 'react:mouth', 'സന്ദേശങ്ങൾ സഹായിക്കും. പക്ഷേ ഒപ്പിട്ട കരാർ മാത്രമേ ശക്തം.'), ('W', 'close', 'സന്ദേശങ്ങൾ പോരെ? ഞാൻ കഴിഞ്ഞ തവണ അങ്ങനെ തന്നെ ചെയ്തു.'), ('K', 'panel:docs', 'ഹന്ന വാട്സാപ്പ് ചാറ്റ് മാത്രം വെച്ച് പ്രോജക്റ്റ് തുടങ്ങി.'), ('K', 'panel:rejected', 'പക്ഷേ പണി കഴിഞ്ഞപ്പോൾ ക്ലയന്റ് പണം തന്നില്ല.'), ('W', 'think:laptop', 'ഫോൺ ചാറ്റ് തെളിവല്ലേ? അത് പോരോ?'), ('K', 'panel:signature', 'മെസ്സേജുകൾ സഹായിക്കും. എന്നാൽ ഒപ്പിട്ട കരാറാണ് ഏറ്റവും ശക്തം.'), ('K', 'panel:scale', 'കേരള സ്റ്റാമ്പ് നിയമപ്രകാരം മുദ്രപത്രം വേണം. അല്ലെങ്കിൽ തെളിവായി നിരസിക്കും.'), ('W', 'gag:papers', 'ഒപ്പില്ലാതെ പണിഞ്ഞത് അബദ്ധമായി!'), ('K', 'react:laugh', 'അടുത്ത പ്രാവശ്യം കരാർ എഴുതി ഒപ്പിടൂ.'), ('W', 'close', 'ശരി, അടുത്ത തവണ ഞാൻ അങ്ങനെ തന്നെ ചെയ്യും.')],
 'ഒപ്പില്ലാത്ത കരാർ\nതെളിവല്ല', topics.CTAS['contract'][0], example='ഹന്ന', theme='faq', opener='phone',
 cap_ml='വാട്സാപ്പ് ചാറ്റിനേക്കാൾ ശക്തമാണ് ഒപ്പിട്ട രേഖാമൂലമുള്ള കരാർ. കേരള സ്റ്റാമ്പ് നിയമം ശ്രദ്ധിക്കൂ. നിങ്ങളുടെ ബിസിനസിൽ കരാറുകൾ കൃത്യമായി ഉണ്ടാക്കാറുണ്ടോ?',
 cap_en='Messages help, but a signed written contract is far stronger. Do you use proper agreements in your business?',
 cap_mg='മെസ്സേജുകൾ സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട കരാറാണ് പ്രധാനം.')

desk('kck002', 'vendor_deal', 'A', 'സപ്ലയർ സാധനം വൈകിപ്പിച്ചു.\nനഷ്ടം നമ്മൾ വഹിക്കണോ?', [('W', 'wide', 'സപ്ലയർ സാധനം വൈകിപ്പിച്ചു. നഷ്ടം നമ്മൾ വഹിക്കണോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ കൃത്യമായ കരാർ വ്യവസ്ഥകൾ വേണം.'), ('W', 'close', 'വാക്കാൽ പറഞ്ഞ ഉറപ്പുകൾ പോരേ കൂട്ടുകാരാ?'), ('K', 'panel:docs', 'ഷമീന സപ്ലയറുമായി എഴുതി തയ്യാറാക്കിയ കരാർ ഉണ്ടാക്കിയില്ല.'), ('K', 'panel:clock', 'സമയം വൈകിയപ്പോൾ ഉത്തരവാദിത്തം പറയാൻ ആരുമില്ലാത്ത അവസ്ഥ വന്നു.'), ('W', 'think:search', 'നല്ലൊരു ബിസിനസ് കരാറിൽ എന്തൊക്കെയാണ് ഉൾപ്പെടുത്തേണ്ടത്?'), ('K', 'panel:tick', 'ഡെഡ്ലൈൻ, ഡെലിവറി സമയം, പെയ്മെന്റ് നിബന്ധനകൾ എന്നിവ എഴുതണം.'), ('K', 'panel:shield', 'കേരള സ്റ്റാമ്പ് ആക്ട് പ്രകാരം സ്റ്റാമ്പ് ചെയ്ത കരാറുകൾ സുരക്ഷിതമാണ്.'), ('K', 'panel:scale', 'ഈ-സ്റ്റാമ്പിംഗ് സൗകര്യം ഉപയോഗിച്ച് കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുക.'), ('W', 'gag:shake', 'ഇനിമുതൽ എല്ലാ ബിസിനസ് ഇടപാടുകൾക്കും രേഖകൾ വേണം.'), ('K', 'react:laugh', 'ശരിയായ കരാർ ബിസിനസിനെ നിയമപരമായ പ്രശ്നങ്ങളിൽ നിന്നും രക്ഷിക്കും.')],
 'സപ്ലയർ കരാർ\nസുരക്ഷിതം', topics.CTAS['contract'][1], example='ഷമീന', theme='faq', opener='notice',
 cap_ml='സപ്ലയറുമായുള്ള കരാറിൽ ഡെഡ്ലൈൻ, പിഴവുകൾ എന്നിവ വ്യക്തമായിരിക്കണം. നിങ്ങളുടെ സപ്ലയർ കരാറുകൾ എങ്ങനെയാണ്?',
 cap_en='Vendor agreements must clearly specify delivery timelines and dispute terms. How do you handle supplier contracts?',
 cap_mg='സപ്ലയർ കരാറുകളിൽ സമയപരിധി വ്യക്തമായിരിക്കണം.')

