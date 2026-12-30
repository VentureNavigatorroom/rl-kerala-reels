# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd120', 'staff_contract', 'A', 'office', 'ഇന്റേണുകൾക്ക് പ്രതിമാസ സ്റ്റൈപൻഡ്\nനൽകേണ്ടത് നിർബന്ധമാണോ?', [('A', 'wide', 'രാഹുലേ, സൗജന്യമായി ജോലി ചെയ്യാൻ ആളുകൾ വരുന്നുണ്ട്.'), ('V', 'V', 'നേഹ, ഇന്റേണുകൾക്ക് സ്റ്റൈപൻഡ് നൽകേണ്ടതുണ്ടോ?'), ('A', 'A', 'ഇന്റേൺഷിപ്പ് കരാറിൽ ഇത് വ്യക്തമായി പറയണം.'), ('V', 'wide', 'നിയമപരമായ വ്യവസ്ഥകൾ അറിഞ്ഞു മാത്രം ചെയ്യുക.')],
 'വ്യക്തമായ കരാർ വേണം\nനിയമങ്ങൾ പാലിക്കുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ഇന്റേണുകളെ എടുക്കുമ്പോൾ കരാറിൽ എന്തൊക്കെ വേണം എന്ന് അറിയാമോ? വിശദമായി അറിയാൻ വീഡിയോ കാണൂ.',
 cap_en='Do interns need paid stipends? Learn how to structure agreements properly.',
 cap_mg='Interns-nu stipnd nalkendath anel contract-il enthellam arikkanam?')

duo('kcd121', 'client_deal', 'A', 'rooftop', 'കരാർ ഒപ്പിടും മുൻപ്\nഈ 3 കാര്യം നോക്കൂ', [('A', 'wide', 'ശ്യാമേ, ക്ലയന്റുമായി പുതിയ പ്രോജക്റ്റ് തുടങ്ങുകയാണോ?'), ('V', 'V', 'ആര്യേ, വാക്കാലുള്ള വാഗ്ദാനങ്ങൾ മാത്രം മതിയോ?'), ('A', 'A', 'എഴുതി തയ്യാറാക്കിയ കരാർ വളരെ ശക്തമാണ്.'), ('V', 'wide', 'കൃത്യമായ വ്യവസ്ഥകൾ കരാറിൽ ഉൾപ്പെടുത്തുക.')],
 'എഴുതിയ കരാർ ഉറപ്പാണ്\nപ്രശ്നങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['contract'][0], theme='new',
 cap_ml='ക്ലയന്റ് ഡീലുകൾ ഉറപ്പിക്കുമ്പോൾ കരാറിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം എന്ന് അറിയൂ.',
 cap_en='Important points to check in client agreements before signing.',
 cap_mg='Client agreement-il ottidum munpu ithu sradhikkuka.')

duo('kcd122', 'vendor_deal', 'A', 'home', 'സാധനം വൈകിയാൽ സപ്ലയർ\nഉത്തരം പറയേണ്ടി വരുമോ?', [('A', 'wide', 'അരുണേ, പറഞ്ഞ സമയത്ത് സാധനങ്ങൾ കിട്ടിയില്ലേ?'), ('V', 'V', 'സ്നേഹേ, ഡെലിവറി തീയതി കരാറിൽ പറഞ്ഞിട്ടുണ്ടോ?'), ('A', 'A', 'വ്യക്തമായ നിബന്ധനകൾ വെൻഡർ കരാറിൽ വേണം.'), ('V', 'wide', 'നഷ്ടങ്ങൾ ഒഴിവാക്കാൻ മുൻകൂട്ടി ശ്രദ്ധിക്കുക.')],
 'ഡെലിവറി സമയം പ്രധാനം\nകരാർ കൃത്യമാക്കുക', topics.CTAS['contract'][1], theme='faq',
 cap_ml='വെൻഡർ കരാറുകളിൽ ഡെലിവറി തീയതി എങ്ങനെ ബാധകമാകുന്നു എന്ന് നോക്കൂ.',
 cap_en='How to handle vendor delivery timelines in agreements.',
 cap_mg='Vendor deal-il delivery timeline engane set cheyyam?')

duo('kct123', 'freelance_service', 'A', 'metro', 'ഫ്രീലാൻസ് വർക്ക് ചെയ്യുമ്പോൾ\nഈ തെറ്റ് ചെയ്യരുത്', [('A', 'wide', 'കിരണേ, വാട്സാപ്പ് ചാറ്റിൽ മാത്രം ഡീൽ ഉറപ്പിക്കാറുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, പണം തരാൻ വൈകിയാൽ എന്ത് ചെയ്യും?'), ('A', 'A', 'ഒപ്പിട്ട കരാർ ഉണ്ടെങ്കിൽ സുരക്ഷിതമായിരിക്കാം.'), ('V', 'wide', 'ജോലിയുടെ പരിധി വ്യക്തമായി എഴുതുക.')],
 'ചാറ്റ് മാത്രം പോരാ\nകരാർ എഴുതുക', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസ് സേവനങ്ങൾ നൽകുമ്പോൾ കരാർ എന്ത്കൊണ്ട് പ്രധാനമാകുന്നു.',
 cap_en='Why written contracts matter for freelance services.',
 cap_mg='Freelance work cheyyumbol contract-inte importance enthanu?')

duo('kcd124', 'unpaid_dues', 'A', 'gym', 'പണി തീർന്നിട്ടും പണം\nതരാതെ ക്ലയന്റ് മുങ്ങിയോ?', [('A', 'wide', 'ജസ്റ്റിനേ, എല്ലാം പൂർത്തിയാക്കി നൽകിയതല്ലേ?'), ('V', 'V', 'റിയാ, പണം തരാൻ വൈകുന്നത് എന്തുകൊണ്ട്?'), ('A', 'A', 'മുൻകൂർ വ്യവസ്ഥകൾ കരാറിൽ ഉണ്ടായിരിക്കണം.'), ('V', 'wide', 'നിയമപരമായ വഴികൾ തേടുക.')],
 'പണം കിട്ടാൻ വൈകരുത്\nവ്യക്തമായ കരാർ വേണം', topics.CTAS['contract'][1], theme='crm',
 cap_ml='സേവനം നൽകിയിട്ടും പ്രതിഫലം കിട്ടാത്ത സാഹചര്യം ഒഴിവാക്കാൻ കരാർ സഹായിക്കും.',
 cap_en='How proper agreements protect against payment delays.',
 cap_mg='Payment delay ozhivakkan enthu cheyyanam?')
