# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd195', 'vendor_deal', 'A', 'home', 'സപ്ലയറുമായുള്ള കരാറിൽ\nഈ 3 കാര്യം നോക്കൂ', [('A', 'wide', 'അരുണേ, സപ്ലയർ സാധനങ്ങൾ തരാൻ വൈകിയാൽ നഷ്ടം ആര് വഹിക്കും?'), ('V', 'V', 'സ്നേഹേ, അത് നമ്മൾ എന്തിന് നോക്കണം, സാധനം കിട്ടിയാൽ പോരെ?'), ('A', 'A', 'കരാറിൽ ഡെെവറി ഡേജും പിഴയും കൃത്യമായി എഴുതി ചേർക്കണം.'), ('V', 'wide', 'വ്യക്തമായ വ്യവസ്ഥകൾ ഉണ്ടെങ്കിൽ മാത്രമേ നഷ്ടം ഒഴിവാക്കാൻ പറ്റൂ.')],
 'വ്യക്തമായ കരാർ\nനഷ്ടങ്ങൾ ഒഴിവാക്കും', topics.CTAS['contract'][1], theme='faq',
 cap_ml='സപ്ലയറുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ ഡെലിവറി തീയതിയും പിഴയും കൃത്യമായി എഴുതുക.\nഈ വിഷയം നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make sure to include delivery timelines and penalties in supplier agreements.\nShare this with business owners.',
 cap_mg='Supplier contractil delivery timelinesum penaltiesum ezhuthuka.\nEe reel kooduthal perilekku ethikkuka.')

duo('kcd198', 'unpaid_dues', 'A', 'metro', 'പണം തരാതെ ക്ലയന്റ്\nമുങ്ങിയാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, പണി കഴിഞ്ഞിട്ടും ക്ലയന്റ് പണം തരാതെ വൈകിപ്പിക്കുന്നുവോ?'), ('V', 'V', 'അഞ്ജലീ, ഫോൺ വിളിച്ചിട്ട് എടുക്കുന്നില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'തുടക്കത്തിൽ ഉണ്ടാക്കിയ കരാറിലെ വ്യവസ്ഥകൾ ഇവിടെയാണ് തുണയ്ക്കുന്നത്.'), ('V', 'wide', 'തർക്കങ്ങൾ പരിഹരിക്കാൻ നിയമപരമായ വഴികൾ കരാറിലുണ്ടാകണം.')],
 'ബലമുള്ള കരാർ\nപണം തടയില്ല', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ക്ലയന്റുകൾ പണം തരാതെ വൈകിപ്പിക്കുമ്പോൾ കരാറിലെ വ്യവസ്ഥകൾ സഹായകരമാകും.\nഇത് ഒരു ഫ്രീലാൻസർ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Strong contract terms help when clients delay payments.\nSend this to a freelancer friend.',
 cap_mg='Client payment delay cheyyumbol contract terms sahayamakum.\nEe reel oru freelance koottukaranu ayachukodukkuka.')

duo('kcd200', 'staff_contract', 'A', 'rooftop', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ\nഈ രേഖകൾ നോക്കും', [('A', 'wide', 'ശ്യാമേ, ബിസിനസിലേക്ക് നിക്ഷേപകർ വരുമ്പോൾ എന്തൊക്കെയാണ് പരിശോധിക്കുന്നത്?'), ('V', 'V', 'ആര്യേ, അക്കൗണ്ട്സ് മാത്രം നോക്കിയാൽ പോരെ?'), ('A', 'A', 'പ്രധാനപ്പെട്ട ക്ലയന്റ്, സപ്ലയർ കരാറുകൾ അവർ വിശദമായി പരിശോധിക്കും.'), ('V', 'wide', 'കരാറുകൾ കൃത്യമായി സൂക്ഷിക്കുന്നത് നിക്ഷേപങ്ങൾ എളുപ്പമാക്കും.')],
 'കൃത്യമായ കരാറുകൾ\nവളർച്ചയ്ക്ക് അടിത്തറ', topics.CTAS['contract'][0], theme='new',
 cap_ml='നിക്ഷേപകർ എത്തുമ്പോൾ നിങ്ങളുടെ ബിസിനസ് കരാറുകൾ കൃത്യമായി പരിശോധിക്കും.\nപുതിയ സംരംഭങ്ങൾ തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Investors carefully review your business contracts during due diligence.\nSend this to a friend starting a business.',
 cap_mg='Investors business contracts check cheyyum.\nPuthiya samrambhangal thudangunna frindinu ithu ayachukodukkuka.')

