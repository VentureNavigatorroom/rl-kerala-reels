# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd099', 'client_deal', 'A', 'office', 'വാട്സാപ്പിൽ ഡീൽ ഉറപ്പിച്ചു,\nപക്ഷേ വർക്ക് ചെയ്തപ്പോൾ\nപണം കിട്ടിയില്ല.', [('A', 'wide', 'രാഹുലേ, മെസ്സേജിൽ ഡീൽ പറഞ്ഞാൽ മാത്രം പോരാ.'), ('V', 'V', 'നേഹ, പിന്നെ എന്ത് വേണം?'), ('A', 'A', 'ഒപ്പിട്ട കരാർ ഇല്ലെങ്കിൽ പണം കിട്ടാൻ വിഷമമാണ്.'), ('V', 'wide', 'എഴുതി തയ്യാറാക്കിയ കരാർ വേണം.')],
 'വാക്ക് പോകും,\nകരാർ നിലനിൽക്കും.', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സാപ്പിൽ മാത്രം സംസാരിച്ച് ബിസിനസ് ചെയ്യുന്നവർ ഇത് കാണുക. എഴുതിയ കരാർ ഇല്ലാത്തപ്പോൾ എന്ത് ചെയ്യണം എന്ന് അറിയാമോ? കരാറിനെ കുറിച്ച് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Business deals on chat can be risky without a signed written agreement. Send this to a friend who needs to know this.',
 cap_mg='Chatil deal ഉറപ്പിക്കുന്നവർ ഇത് കാണുക. Share this video with a friend who starts a business.')

duo('kct101', 'freelance_service', 'B', 'library', '3 കാര്യം:\nഫ്രീലാൻസ് വർക്കിൽ\nകരാർ വേണം.', [('A', 'wide', 'അനൂപേ, സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി പറയണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് എന്തൊക്കെയാണ്?'), ('A', 'A', 'പെയ്മെന്റ് ടേംസ്, പിന്നെ IP.'), ('V', 'wide', 'വർക്കിന്റെ ഉടമസ്ഥത ആർക്കെന്ന് എഴുതണം.')],
 'വ്യക്തമായ കരാർ\nസമാധാനം തരും.', topics.CTAS['contract'][0], theme='tip',
 cap_ml='ഫ്രീലാൻസ് സേവനങ്ങൾ നൽകുമ്പോൾ മൂന്ന് കാര്യങ്ങൾ കരാറിൽ ഉറപ്പാക്കണം. ഈ വീഡിയോ ആർക്കൊക്കെ ഉപകാരപ്പെടും എന്ന് നോക്കൂ.',
 cap_en='Three key things every freelance service agreement must include. Share this with a freelancer friend.',
 cap_mg='Freelance work cheyyumbol 3 karyangal eduthu parayanam. Send this to a freelancer friend.')

duo('kcd105', 'vendor_deal', 'A', 'metro', 'ഇ-സ്റ്റാമ്പിംഗ് എന്നാൽ\nഎന്താണെന്ന് അറിയാമോ?', [('A', 'wide', 'കിരണേ, പഴയ സ്റ്റാമ്പ് പേപ്പർ കിട്ടാനില്ല.'), ('V', 'V', 'അഞ്ജലീ, പിന്നെ എങ്ങനെ ചെയ്യും?'), ('A', 'A', 'ഓൺലൈൻ വഴി വളരെ എളുപ്പത്തിൽ എടുക്കാം.'), ('V', 'wide', 'ഇന്ന് എല്ലാവരും ഇതാണ് ഉപയോഗിക്കുന്നത്.')],
 'സുരക്ഷിതമായി\nഇ-സ്റ്റാമ്പ് എടുക്കൂ.', topics.CTAS['contract'][1], theme='new',
 cap_ml='ബിസിനസ് കരാറുകൾക്കായി ഇ-സ്റ്റാമ്പിംഗ് എങ്ങനെ ഉപയോഗിക്കാം? ഈ അറിവ് ഒരു ബിസിനസ് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='How e-stamping works for business agreements today. Send this to a friend starting a shop.',
 cap_mg='E-stamping egane cheyyam ennu ariyo. Send this to a friend starting a shop.')

toon('kcx14', 'vendor_deal', 'B', {'A': 'ഡെയ്സി', 'B': 'അപ്പൂപ്പൻ', 'C': 'ടോമി'}, 'കരാറിലെ പ്രധാന തെറ്റുകൾ\nഒഴിവാക്കാൻ\nഇത് കാണൂ', [('A', 'അപ്പൂപ്പേ, ഫോൺ കോൾ മാത്രം പോരേ, എന്തിനാണ് എഴുതി തയ്യാറാക്കിയ കരാർ?'), ('B', 'ഡെയ്സി, ഫോൺ കോൾ മാത്രം വെച്ച് ഡീൽ ഉറപ്പിക്കുന്നത് വലിയ തെറ്റാണ്.'), ('A', 'പിന്നെ എന്തൊക്കെയാണ് മറ്റ് പ്രധാന തെറ്റുകൾ?'), ('B', 'സ്റ്റാമ്പ് ഇല്ലാത്ത വെള്ളക്കടലാസ് ഉപയോഗിക്കുന്നതും എക്സിറ്റ് ക്ലോസ് ഇല്ലാത്തതും വലിയ പ്രശ്നമാണ്.')],
 {'title': 'കരാറിലെ തെറ്റുകൾ', 'rows': [('ഫോൺ കോൾ', 'മാത്രം പോരാ'), ('വെള്ളക്കടലാസ്', 'സ്റ്റാമ്പ് ഇല്ലാത്തത് ഒഴിവാക്കുക'), ('എക്സിറ്റ് ക്ലോസ്', 'തീർച്ചയായും വേണം')], 'total': ('ശ്രദ്ധിക്കുക', 'ഒപ്പിട്ട കരാർ സൂക്ഷിക്കുക')},
 ['ഫോൺ കോൾ മാത്രം കരാറായി കണക്കാക്കരുത്.', 'സ്റ്റാമ്പ് ഇല്ലാത്ത വെള്ളക്കടലാസും എക്സിറ്റ് ക്ലോസ് ഇല്ലാത്തതും ഒഴിവാക്കുക.'],
 'കരാറിലെ തെറ്റുകൾ ഒഴിവാക്കി\nബിസിനസ് വളർത്തുക. അടുത്തതായി\nപുതിയൊരു വിഷയവുമായി കാണാം.', topics.CTAS['contract'][1], mentor='B', series='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ', ep=14, next='അടുത്ത അപ്ഡേറ്റുകൾക്കായി ഫോളോ ചെയ്യുക', scene='shop', theme='faq',
 cap_ml='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ, എപ്പിസോഡ് 14: കരാറിലെ പ്രധാന തെറ്റുകൾ എന്തെല്ലാമെന്ന് നോക്കാം. ഫോൺ കോൾ മാത്രം കരാറായി കാണുന്നതും സ്റ്റാമ്പ് ഇല്ലാത്ത പേപ്പറും ഒഴിവാക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് നഷ്ടപ്പെടാൻ പാടില്ലല്ലോ, ഉടൻ ഫോളോ ചെയ്യൂ!',
 cap_en="Daisy's Studio Contracts, episode 14: Let us see the main mistakes in contracts. Avoid treating phone calls as contracts and using plain unstamped paper. What is your doubt on this? Comment below, and we will make a reel for good questions. Follow now so you do not miss the next episode!",
 cap_mg="Daisy's Studio Contracts, episode 14: Contractsile pradhana thettukal engane ozhivaakkaam enn nokkaam. Phone call matram mathiyenn karutharuthu. Ningalkkithil enthu samshayamaanu? Comment cheyyoo, nalla chodyangalkku njangal reel cheyyum. Follow cheyyoo!")

