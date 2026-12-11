# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd036', 'vendor_deal', 'A', 'rooftop', 'സപ്ലയർ സാധനം വൈകിപ്പിച്ചു', [('A', 'wide', 'ശ്യാമേ, സപ്ലയർ സാധനം വൈകിപ്പിച്ചു.'), ('V', 'V', 'ആര്യേ, നഷ്ടം നമ്മൾ വഹിക്കണോ?'), ('A', 'A', 'ഡെലിവറി തീയതി കരാറിൽ എഴുതണം.'), ('V', 'wide', 'വൈകിയാൽ ഉള്ള നടപടിയും വ്യക്തമാക്കണം.')],
 'കൃത്യസമയത്ത് സാധനം കിട്ടാൻ\nവ്യക്തമായ കരാർ വേണം', topics.CTAS['contract'][1], theme='faq',
 cap_ml='വെണ്ടറുമായുള്ള കരാറിൽ ഡെലിവറി സമയവും വ്യവസ്ഥകളും വ്യക്തമായി പറയണം. സപ്ലൈ വൈകിയാൽ ഉണ്ടാകുന്ന ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കാൻ ഇത് സഹായിക്കും.',
 cap_en='Vendor and supplier agreements should clearly state delivery timelines and terms. Does your agreement cover delivery delays?',
 cap_mg='Vendor deal-il delivery timeum termsum clear aayi ezhuthanam. Ithupole cheyyarundo?')

duo('kcd037', 'freelance_service', 'B', 'library', 'വർക്ക് തീർന്നു പണം തന്നില്ല', [('A', 'wide', 'അനൂപേ, ഫ്രീലാൻസ് വർക്ക് തീർന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ക്ലയന്റ് പണം തന്നില്ല.'), ('A', 'A', 'ജോലിയുടെ പരിധി കരാറിൽ ഇല്ലായിരുന്നു.'), ('V', 'wide', 'അതുകൊണ്ടാണ് പണം കിട്ടാത്തത്.')],
 'സ്കോപ്പ് വ്യക്തമെങ്കിൽ\nതർക്കങ്ങൾ കുറയും', topics.CTAS['contract'][0], theme='new',
 cap_ml='ഫ്രീലാൻസ് സേവനങ്ങൾ നൽകുമ്പോൾ ജോലിയുടെ കൃത്യമായ വിവരങ്ങളും പണവും കരാറിൽ എഴുതിവെക്കണം. ഇത് ഭാവിയിലെ പ്രശ്നങ്ങൾ ഒഴിവാക്കും.',
 cap_en='Service agreements must clearly define the scope of work and payment terms. Are your freelance scopes always written down?',
 cap_mg='Freelance work cheyyumpol scope of workum payment termsum contract-il undakkiyal nallathaanu.')

duo('kcd038', 'unpaid_dues', 'A', 'home', 'കരാർ ഇല്ലാത്ത തർക്കം', [('A', 'wide', 'അരുണേ, തർക്കം വന്നപ്പോൾ പണം കുടുങ്ങി.'), ('V', 'V', 'സ്നേഹേ, ഇനി എന്ത് ചെയ്യും?'), ('A', 'A', 'സ്റ്റാമ്പ് ചെയ്യാത്ത കരാർ നിയമപ്രകാരം.'), ('V', 'wide', 'കോടതിയിൽ തെളിവായി എടുക്കാൻ ബുദ്ധിമുട്ടാണ്.')],
 'കേരള സ്റ്റാമ്പ് ആക്ട്\nനിയമങ്ങൾ അറിഞ്ഞിരിക്കുക', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ശരിയായി സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ കോടതിയിൽ തെളിവായി സ്വീകരിക്കാൻ പ്രയാസമാണ്. കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് മുദ്രപ്പത്രങ്ങൾ ഉപയോഗിക്കുക.',
 cap_en='An agreement that is not properly stamped under the Kerala Stamp Act can be refused as evidence. Do you use proper stamp paper?',
 cap_mg='Kerala Stamp Act anusarichu proper aayi stamp cheyyatha agreements court-il eduthu ennilla.')

duo('kcd039', 'staff_contract', 'A', 'metro', 'പുതിയ സ്റ്റാഫ് വന്നു', [('A', 'wide', 'കിരണേ, പുതിയ സ്റ്റാഫ് ജോലിക്ക് കയറി.'), ('V', 'V', 'അഞ്ജലീ, കരാർ ഒപ്പിടുവിച്ചോ?'), ('A', 'A', 'കൺസൾട്ടന്റ് കരാറിൽ നിയമങ്ങളും.'), ('V', 'wide', 'രഹസ്യസ്വഭാവവും കൃത്യമായി പറയണം.')],
 'ജീവനക്കാരുടെ കരാറിൽ\nഐപി ഉടമസ്ഥത വ്യക്തമാക്കുക', topics.CTAS['contract'][1], theme='faq',
 cap_ml='എംപ്ലോയ്മെന്റ് കരാറുകളിൽ ജോലി സമയവും രഹസ്യസ്വഭാവവും കൃത്യമായി എഴുതിയിരിക്കണം. ഇത് ബിസിനസിന്റെ സുരക്ഷയ്ക്ക് പ്രധാനമാണ്.',
 cap_en='Employment and consultant agreements should clearly cover confidentiality and who owns the work. Do you have written staff agreements?',
 cap_mg='Employment contracts-il confidentialityum IP rightsum clear aayi ezhuthanam.')

duo('kct040', 'vendor_deal', 'A', 'office', '3 കാര്യം: ബിസിനസ് കരാർ', [('A', 'wide', 'രാഹുലേ, കരാറിൽ ഒപ്പിടും മുൻപ്.'), ('V', 'V', 'നേഹ, ഈ കാര്യങ്ങൾ നോക്കൂ.'), ('A', 'A', 'കക്ഷികളും ഡെലിവറി തീയതിയും.'), ('V', 'wide', 'പണവും തർക്കപരിഹാരവും കൃത്യമാക്കുക.')],
 'സുരക്ഷിതമായ കരാർ\nബിസിനസിന് കരുത്താണ്', topics.CTAS['contract'][1], theme='tip',
 cap_ml='ഒരു നല്ല ബിസിനസ് കരാറിൽ കക്ഷികൾ, സേവനം, പണം നൽകുന്ന രീതി, തർക്കങ്ങൾ തീർക്കുന്ന വിധം എന്നിവ ഉണ്ടായിരിക്കണം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='A good contract covers parties, scope, payment terms, and dispute resolution. Send this reel to a friend starting a shop.',
 cap_mg='Nalla oru contract-il ellam clear aayi paranjirikkanam. Puthiyayi shop thudangunna frindinu ithu send cheyyu.')

desk('kck003', 'client_deal', 'A', 'ചാറ്റിൽ ഡീൽ ഉറപ്പിച്ചു.\nപണം തരാതെ ക്ലയന്റ് മുങ്ങിയോ?', [('W', 'wide', 'സത്യം പറ, വാട്സാപ്പിൽ ഡീൽ ചെയ്ത് പണം കിട്ടാതെ വന്നാൽ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ കരാർ ഇല്ലാതെ പണത്തിന് ഇറങ്ങിയാൽ നീ തന്നെ ബുദ്ധിമുട്ടും.'), ('W', 'close', 'ഫോൺ ചാറ്റും മെയിലും തെളിവല്ലേ പിന്നെ എന്തിനാ പേടിക്കുന്നത്?'), ('K', 'panel:docs', 'റിയ ചെയ്തതുപോലെ ചാറ്റുകൾ സഹായിക്കുമെങ്കിലും എഴുത്തു കരാറാണ് ശക്തം.'), ('K', 'panel:tick', 'കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് കൃത്യമായി സ്റ്റാമ്പ് ചെയ്ത കരാർ വേണം.'), ('W', 'think:laptop', 'അതുകൊണ്ട് എല്ലാത്തിനും ഇനി മുതൽ എഴുതി ഒപ്പിട്ടു വാങ്ങണം അല്ലേ.'), ('K', 'panel:scale', 'സ്കോപ്പും പെയ്മെന്റ് വ്യവസ്ഥകളും ഐപി ഉടമസ്ഥതയും കരാറിലുണ്ടാകണം.'), ('K', 'panel:shield', 'തർക്കങ്ങൾ പരിഹരിക്കാനുള്ള കൃത്യമായ വ്യവസ്ഥകളും കരാറിൽ വേണം.'), ('W', 'gag:papers', 'അയ്യോ! ഇനി മുതൽ വാട്സാപ്പ് ചാറ്റ് മാത്രം പോരാ കരാർ വേണം.'), ('K', 'react:laugh', 'അത് തന്നെ! എഴുതി ഒപ്പിട്ട കരാർ ഇടപാടുകൾ സുരക്ഷിതമാക്കും.'), ('W', 'close', 'ശരിയാണ്, ഇനി മുതൽ കാര്യങ്ങൾ വ്യക്തമായി എഴുതി വെക്കാം.')],
 'ബിസിനസ് ഇടപാടുകൾ\nഎഴുതി ഒപ്പിടുക.', topics.CTAS['contract'][0], example='റിയ', theme='faq', opener='phone',
 cap_ml='വാട്സാപ്പ് ചാറ്റുകൾ ഡീൽ തെളിയിക്കാൻ സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട എഴുത്തു കരാറാണ് കൂടുതൽ ശക്തം. സ്കോപ്പും പെയ്മെന്റും കരാറിൽ വ്യക്തമാക്കുക.',
 cap_en='WhatsApp chats help prove a deal, but a signed written contract is far stronger. Always define scope and payment terms clearly.',
 cap_mg='വാട്സാപ്പ് ചാറ്റുകൾ ഡീൽ തെളിയിക്കാൻ സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട എഴുത്തു കരാറാണ് കൂടുതൽ ശക്തം. സ്കോപ്പും പെയ്മെന്റും കരാറിൽ വ്യക്തമാക്കുക.')
