# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd188', 'client_deal', 'A', 'office', 'ബിസിനസ് കരാറിൽ സ്കോപ്പ് ഓഫ് വർക്ക്\nകൃത്യമാണോ?', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റിന് വർക്ക് ചെയ്തു കൊടുക്കുമ്പോൾ പലരും ജോലി എന്താണെന്ന് എഴുതി വെക്കാറില്ല.'), ('V', 'V', 'നേഹ, അത് പിന്നീട് പ്രശ്നം ആകില്ലേ?'), ('A', 'A', 'ആദ്യം തന്നെ ചെയ്യേണ്ട ജോലികൾ എന്തൊക്കെയാണെന്ന് കരാറിൽ വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'കൃത്യമായ സ്കോപ്പ് ഉണ്ടായാൽ അനാവശ്യ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'വ്യക്തമായ കരാർ ഉണ്ടെങ്കിൽ\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ബിസിനസ് കരാറിൽ സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി എഴുതേണ്ടത് എങ്ങനെയെന്ന് നോക്കാം. ഇതുവഴി അനാവശ്യ തർക്കങ്ങൾ ഒഴിവാക്കാം. നിങ്ങളുടെ ബിസിനസിൽ കരാറുകൾ തയ്യാറാക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കാറുണ്ട്?',
 cap_en='Learn why a clear scope of work is important in business contracts to avoid future disputes. How do you handle client agreements in your business?',
 cap_mg='Bussiness contractil scope of work ezhuthendathu enganeyennu nokkam. Ithuvazhi tharkkangal ozhivakkam.')

duo('kcd189', 'vendor_deal', 'B', 'library', 'വെൻഡറുമായുള്ള കരാറിൽ ഡെലിവറി ടൈം\nവെക്കാറുണ്ടോ?', [('A', 'wide', 'അനൂപേ, സാധനങ്ങൾ വാങ്ങുമ്പോൾ പലപ്പോഴും ഡെലിവറി സമയവും തീയതിയും കരാറിൽ ചേർക്കാറില്ല.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് വൈകിയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'സപ്ലൈ വൈകിയാൽ ഉണ്ടാകുന്ന ബാധ്യതകളും ഡെലിവറി സമയവും കരാറിൽ കൃത്യമായി പറയണം.'), ('V', 'wide', 'കൃത്യമായ വ്യവസ്ഥകൾ വെക്കുന്നത് ബിസിനസിന് സുരക്ഷിതത്വമാണ്.')],
 'ഡെലിവറി സമയം ഉറപ്പാക്കൂ\nനഷ്ടങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['contract'][1], theme='faq',
 cap_ml='വെൻഡറുമായുള്ള കരാറിൽ ഡെലിവറി സമയവും വ്യവസ്ഥകളും ഉൾപ്പെടുത്തേണ്ടതിന്റെ പ്രാധാന്യമെന്താണ്? സപ്ലൈ വൈകിയാൽ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ എങ്ങനെ ഒഴിവാക്കാം? VENDOR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Why delivery timelines and terms are crucial in vendor agreements. How to protect your business from supply delays. Comment VENDOR.',
 cap_mg='Vendorumaayulla contractil delivery samayavum vyavasthakalum ulppaduthendathu engane? Comment VENDOR.')

duo('kcd190', 'staff_contract', 'B', 'rooftop', 'ജീവനക്കാരെ നിയമിക്കുമ്പോൾ കരാർ\nഎഴുതാറുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാഫിനെ നിയമിക്കുമ്പോൾ പലരും നിയമനങ്ങൾ വായനാവകാശത്തിൽ മാത്രം ഒതുക്കാറുണ്ട്.'), ('V', 'V', 'ആര്യേ, അത് നിയമപരമായി ശരിയാണോ?'), ('A', 'A', 'ജോലിയിൽ പ്രവേശിക്കുമ്പോൾ തന്നെ ശമ്പളം, ജോലി സമയം, ഉത്തരവാദിത്തങ്ങൾ എന്നിവ എഴുതി നൽകണം.'), ('V', 'wide', 'രേഖാമൂലമുള്ള നിയമനം സ്ഥാപനത്തിനും ജീവനക്കാരനും നല്ലതാണ്.')],
 'കൃത്യമായ നിയമനം\nനല്ല സ്ഥാപനത്തിന് അടിത്തറ', topics.CTAS['contract'][0], theme='new',
 cap_ml='ജീവനക്കാരെ നിയമിക്കുമ്പോൾ കരാർ എത്രത്തോളം പ്രധാനമാണെന്ന് അറിയാമോ? ശമ്പളവും ഉത്തരവാദിത്തങ്ങളും എഴുതി തയ്യാറാക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം. CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Why written employment agreements are essential for every business and staff member. Comment CONTRACT.',
 cap_mg='Jeevanakkare niyomikkumbol contract ethra tholam pradhanamanennu ariamo? Comment CONTRACT.')

duo('kcd191', 'unpaid_dues', 'A', 'metro', 'ഡീൽ വാട്സാപ്പിൽ ഉറപ്പിച്ചാൽ പണം\nകിട്ടുമോ?', [('A', 'wide', 'കിരണേ, ചാറ്റിൽ മാത്രം ഡീൽ ഉറപ്പിച്ച് പലരും വർക്ക് ചെയ്തു കൊടുക്കാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, പണം തരാതെ മുങ്ങിയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'മെസ്സേജുകൾ തെളിവായി സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട കരാറാണ് കൂടുതൽ ശക്തമായ തെളിവ്.'), ('V', 'wide', 'സുരക്ഷിതമായ ഇടപാടുകൾക്ക് എപ്പോഴും എഴുതി തയ്യാറാക്കിയ കരാർ വേണം.')],
 'വാട്സാപ്പ് ചാറ്റിനേക്കാൾ ശക്തം\nഒപ്പിട്ട രേഖാമൂലമുള്ള കരാർ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സാപ്പ് ചാറ്റിൽ ഡീൽ ഉറപ്പിക്കുന്നതിന്റെ പോരായ്മകൾ എന്തൊക്കെയാണ്? ഒപ്പിട്ട കരാർ എന്തിന് വേണം? CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Why written contracts are much stronger than chat messages for business deals. Comment CONTRACT.',
 cap_mg='Whatsapp chatil deal urappikkunnathinte poraymakal enthennu ariamo? Comment CONTRACT.')

duo('kct192', 'freelance_service', 'B', 'home', '3 കാര്യം: ഫ്രീലാൻസ് കരാറിൽ എന്തൊക്കെ\nവേണം?', [('A', 'wide', 'അരുണേ, ഫ്രീലാൻസ് സേവനങ്ങൾ നൽകുമ്പോൾ ജോലി ചെയ്യാൻ തുടങ്ങും മുൻപ് കരാർ ഉണ്ടാക്കണം.'), ('V', 'V', 'സ്നേഹേ, അതിൽ എന്തൊക്കെ പ്രധാന വിവരങ്ങൾ ഉൾപ്പെടുത്തണം?'), ('A', 'A', 'ജോലിയുടെ വ്യാപ്തി, പണം നൽകുന്ന രീതി, ആരുടെ കൈവശമാണ് ഐപി അവകാശങ്ങൾ എന്നിവ വ്യക്തമാക്കണം.'), ('V', 'wide', 'വ്യക്തമായ കരാർ ഉണ്ടെങ്കിൽ ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'ഫ്രീലാൻസ് കരാർ ഉണ്ടാക്കൂ\nബിസിനസ് സുരക്ഷിതമാക്കൂ', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസ് സേവനങ്ങൾ നൽകുമ്പോൾ കരാറിൽ ഏതൊക്കെ പ്രധാന കാര്യങ്ങൾ ഉൾപ്പെടുത്തണം? 3 പ്രധാന കാര്യങ്ങൾ അറിയാം. CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential things to include in every freelance service agreement. Comment CONTRACT.',
 cap_mg='Freelance sevanangal nalkumbol contractil ethokke pradhana karyangal ulppaduthanam? Comment CONTRACT.')
