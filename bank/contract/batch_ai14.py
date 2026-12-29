# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd088', 'vendor_deal', 'A', 'metro', 'സാധനം വൈകി വന്നാൽ\nനഷ്ടം ആര് വഹിക്കും?', [('A', 'wide', 'കിരണേ, സപ്ലയർ സാധനം തരാൻ വൈകിയപ്പോൾ എല്ലാം നഷ്ടമായി.'), ('V', 'V', 'അഞ്ജലീ, ഇതിനുള്ള പരിഹാരം എന്താണ്?'), ('A', 'A', 'വെണ്ടർ കരാറിൽ ഡെഡ്ലൈനും പിഴയും വ്യക്തമായി എഴുതണം.'), ('V', 'wide', 'കരാർ ഇല്ലെങ്കിൽ ആരും ഉത്തരവാദിയാകില്ല.')],
 'കൃത്യസമയത്ത് സാധനം കിട്ടാൻ\nകരാറിൽ വ്യവസ്ഥ വേണം', topics.CTAS['contract'][1], theme='faq',
 cap_ml='സപ്ലയർ സാധനം വൈകിപ്പിച്ചാൽ ബിസിനസിന് വലിയ നഷ്ടം വരാം. ഇത് കരാറിൽ മുൻകൂട്ടി എഴുതി വെക്കണം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് പങ്കുവെക്കൂ.',
 cap_en='Supplier delays can hurt your business if not managed. Send this to someone who deals with suppliers.',
 cap_mg='Supplier samayam theriyathe irunnal nattam varum. Send this to your business partner.')

duo('kcd089', 'staff_contract', 'A', 'home', 'സ്റ്റാഫ് ജോലി വിട്ടുപോയാൽ\nവിവരങ്ങൾ ചോർത്താമോ?', [('A', 'wide', 'അരുണേ, പഴയ ജീവനക്കാരൻ രേഖകൾ വേറെ എവിടെയോ ഉപയോഗിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് തടയാൻ എന്ത് ചെയ്യണം?'), ('A', 'A', 'നിയമപരമായി കൺഫിഡൻഷ്യൽ കരാർ ഒപ്പിടുവിക്കണം.'), ('V', 'wide', 'രഹസ്യങ്ങൾ സൂക്ഷിക്കാൻ രേഖകൾ വേണം.')],
 'കമ്പനി രഹസ്യങ്ങൾ കാക്കാൻ\nകരാർ അനിവാര്യം', topics.CTAS['contract'][0], theme='new',
 cap_ml='ജീവനക്കാർ ജോലിക്കു കയറുമ്പോൾ തന്നെ വിവരങ്ങൾ സൂക്ഷിക്കാനുള്ള കരാർ വാങ്ങണം. ഇത് ബിസിനസ് സുരക്ഷിതമാക്കാൻ സഹായിക്കും. ഈ റീൽ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Protect company secrets with proper agreements. Send this to a friend running a team.',
 cap_mg='Company secrets protect cheyyan agreement venam. Send this reel to your friends.')

duo('kcd090', 'freelance_service', 'B', 'library', 'എക്സ്ട്രാ വർക്ക് ചെയ്താൽ\nപണം ചോദിക്കാമോ?', [('A', 'wide', 'അനൂപേ, പറഞ്ഞതിനേക്കാൾ കൂടുതൽ ജോലി ക്ലയന്റ് ചെയ്തു വാങ്ങി.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് പണം കിട്ടുമോ?'), ('A', 'A', 'ആദ്യം ഉണ്ടാക്കിയ കരാറിൽ സ്കോപ്പ് കൃത്യമായി പറയണം.'), ('V', 'wide', 'അല്ലാതായാൽ തുക കിട്ടില്ല.')],
 'അധിക ജോലിക്ക് അധികം\nതുക ഉറപ്പാക്കണം', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ഫ്രീലാൻസ് ചെയ്യുമ്പോൾ സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി കരാറിൽ എഴുതണം. ഇല്ലെങ്കിൽ അധിക ജോലിക്ക് പണം കിട്ടില്ല. ഇത് ഫ്രീലാൻസ് ചെയ്യുന്നവർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Define work scope clearly for extra tasks. Send this to a freelance friend.',
 cap_mg='Freelance cheyyumbol scope clear aakki vekkanam. Send this to your freelance friend.')

duo('kcd091', 'vendor_deal', 'A', 'metro', 'സാധനത്തിന് കേടുപാട് വന്നാൽ\nമാറ്റി കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, വാങ്ങിയ സാധനങ്ങളിൽ കേടുപാടുകൾ കണ്ടെത്തി.'), ('V', 'V', 'അഞ്ജലീ, വെണ്ടർ മാറ്റിക്ക കൊടുക്കുന്നില്ല.'), ('A', 'A', 'ഡെലിവറി കരാറിൽ റിട്ടേൺ പോളിസി എഴുതണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ നഷ്ടം നമുക്ക് തന്നെ.')],
 'കേടായ സാധനങ്ങൾ മാറ്റാൻ\nകരാർ വ്യവസ്ഥ വേണം', topics.CTAS['contract'][1], theme='new',
 cap_ml='സാധനങ്ങൾ വാങ്ങുമ്പോൾ ഡിഫെക്ട് മാറ്റാനുള്ള വ്യവസ്ഥകൾ കരാറിൽ ചേർക്കണം. ഈ റീൽ ഷോപ്പ് നടത്തുന്ന കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Include defect replacement terms in supply deals. Send this to a shop owner friend.',
 cap_mg='Defects replace cheyyan terms venam. Send this to a shop owner friend.')
