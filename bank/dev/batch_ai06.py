# dev: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('dvd031', 'app_idea', 'B', 'office', 'ആപ്പ് ഐഡിയ ഉണ്ട്\nപക്ഷെ തുടക്കം എങ്ങനെയെന്ന്\nആശങ്കയുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ ആശയവുമായി ഇറങ്ങുമ്പോൾ ആർക്കൊക്കെയാണ് ഡെവലപ്\u200cമെന്റ് ചെയ്യാൻ അറിയുക എന്ന് ആലോചിച്ച് നിൽക്കാറുണ്ട്.'), ('V', 'V', 'നേഹ, തുടക്കക്കാർ എല്ലാവരും വലിയ തുക ആദ്യം മുടക്കണമെന്നാണ് കരുതാറുള്ളത്.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ആവശ്യത്തിന് മാത്രം നിർമ്മാണം നടത്തിയാൽ വലിയ തുക നഷ്ടപ്പെടില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ആദ്യം ആവശ്യമായത് മാത്രം\nചെയ്യുക, ബാക്കി പിന്നീട്\nചേർക്കുക.', topics.CTAS['dev'][0], theme='crm',
 cap_ml='ആപ്പ് ആശയങ്ങൾ യാഥാർത്ഥ്യമാക്കാൻ ബുദ്ധിമുട്ടുന്നുണ്ടോ? മാസം പതിനായിരം രൂപ നിരക്കിൽ ഞങ്ങൾ സഹായിക്കാം. കൂടുതൽ അറിയാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Struggling to build your app idea without spending a fortune? Build with us at ten thousand rupees a month. Comment BUILD to know more.',
 cap_mg='App ideas yatharthyamakkan budhimuttundallo? Maasam pathinayiram roopa nirakkil njangal sahayam cheyyam. Kooduthal ariyan BUILD ennu comment cheyoo.')

duo('dvd032', 'costly_quote', 'B', 'library', 'സോഫ്റ്റ്\u200cവെയർ ഉണ്ടാക്കാൻ\nവലിയ തുക ആവശ്യമാണോ?', [('A', 'wide', 'അനൂപേ, പല ഡെവലപ്\u200cമെന്റ് ഏജൻസികളും വലിയ തുക മുൻകൂറായി ആവശ്യപ്പെടാറുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, മുൻകൂറായി മുഴുവൻ തുകയും നൽകിയാൽ പിന്നീട് മാർക്കറ്റിംഗിന് പണം ഇല്ലാതാകും.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ഡെവലപ്\u200cമെന്റ് ചെയ്യുമ്പോൾ കയ്യിലുള്ള പണം മാർക്കറ്റിംഗിന് ഉപയോഗിക്കാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'മുൻകൂറായി വലിയ തുക നൽകാതെ,\nഘട്ടം ഘട്ടമായി ചെയ്യുക.', topics.CTAS['dev'][0], theme='faq',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ നിർമ്മാണത്തിന് വലിയ തുക മുൻകൂറായി നൽകേണ്ടി വരുന്നുണ്ടോ? മാസം പതിനായിരം രൂപ നിരക്കിൽ ഞങ്ങൾ സഹായിക്കാം. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Worried about paying a huge amount upfront for software development? We help founders build at ten thousand rupees a month. Comment BUILD.',
 cap_mg='Software nirmanathinu valiya thuka munkoorayi nalkendi varunundallo? Maasam pathinayiram roopa nirakkil njangal sahayam cheyyam. BUILD ennu comment cheyoo.')

duo('dvd033', 'website_needed', 'A', 'rooftop', 'ബിസിനസിനായി വെബ്\u200cസൈറ്റ്\nതുടങ്ങാൻ ആഗ്രഹമുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, നല്ലൊരു വെബ്\u200cസൈറ്റ് വേണമെന്ന് ആഗ്രഹമുണ്ടെങ്കിലും എവിടെ തുടങ്ങണം എന്ന് പലർക്കും സംശയമുണ്ട്.'), ('V', 'V', 'ആര്യേ, ആദ്യം തന്നെ വലിയ ബജറ്റിൽ വെബ്\u200cസൈറ്റ് ഉണ്ടാക്കേണ്ടതുണ്ടോ?'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ബിസിനസിന് ആവശ്യമായ പ്രധാന ഫീച്ചറുകൾ മാത്രം ആദ്യം തയ്യാറാക്കാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ആവശ്യമായ ഫീച്ചറുകൾ ആദ്യം\nചെയ്യുക, വളർച്ചയ്ക്ക്\nഅനുസരിച്ച് മാറ്റുക.', topics.CTAS['dev'][0], theme='new',
 cap_ml='ബിസിനസിനായി വെബ്\u200cസൈറ്റ് വേണോ? മാസം പതിനായിരം രൂപ നിരക്കിൽ ഞങ്ങൾ നിർമ്മിച്ച് നൽകാം. കൂടുതൽ വിവരങ്ങൾക്ക് BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Need a website for your business? Build it with us at ten thousand rupees a month. Comment BUILD for details.',
 cap_mg='Business-ayi website veno? Maasam pathinayiram roopa nirakkil njangal nirmichu nalkam. Kooduthal விவரങ്ങൾക്ക് BUILD ennu comment cheyoo.')

duo('dvd034', 'stuck_project', 'A', 'metro', 'മുടങ്ങിപ്പോയ പ്രോജക്റ്റ്\nവീണ്ടും തുടങ്ങാൻ ബുദ്ധിമുട്ടാണോ?', [('A', 'wide', 'കിരണേ, പകുതി വഴിയിൽ നിർത്തിവെച്ച സോഫ്റ്റ്\u200cവെയർ പ്രോജക്റ്റുകൾ വീണ്ടും മുന്നോട്ട് കൊണ്ടുപോകാൻ പലരും വിഷമിക്കാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, തുടക്കത്തിൽ തന്നെ മുഴുവൻ തുകയും ചെലവായത് കാരണം പലർക്കും ബാക്കി പണി തുടരാൻ സാധിക്കാറില്ല.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ബാക്കി ജോലികൾ പൂർത്തിയാക്കാൻ ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'മുടങ്ങിയ പ്രോജക്റ്റുകൾ ശരിയായ\nരീതിയിൽ വീണ്ടും ആരംഭിക്കാം.', topics.CTAS['dev'][0], theme='crm',
 cap_ml='പാതി വഴിയിൽ മുടങ്ങിയ പ്രോജക്റ്റുകൾ വീണ്ടും തുടങ്ങാൻ ആഗ്രഹിക്കുന്നുണ്ടോ? മാസം പതിനായിരം രൂപ നിരക്കിൽ ഞങ്ങൾ സഹായിക്കാം. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Stuck with an incomplete software project? We can help you resume development at ten thousand rupees a month. Comment BUILD.',
 cap_mg='Pathi vazhiyil mudangiya projects veendum thudangan agrahikkundallo? Maasam pathinayiram roopa nirakkil njangal sahayam cheyyam. BUILD ennu comment cheyoo.')

duo('dvd035', 'app_idea', 'B', 'hospital', 'ആപ്പ് നിർമ്മാണത്തിൽ\nപണം പാഴാകുന്നുണ്ടോ?', [('A', 'wide', 'ജോസഫേ, ആശയങ്ങൾ നടപ്പിലാക്കുമ്പോൾ പലതരം ഫീച്ചറുകൾ ചേർത്ത് ബജറ്റ് കൈവിട്ടുപോകാറുണ്ട്.'), ('V', 'V', 'ലക്ഷ്മീ, ആവശ്യമുള്ളത് എന്താണെന്ന് തിരിച്ചറിയാതെ കൂടുതൽ കാര്യങ്ങൾ ചെയ്യുമ്പോഴാണ് പണം നഷ്ടപ്പെടുന്നത്.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ആവശ്യത്തിന് മാത്രം നിർമ്മാണം നടത്തിയാൽ ഈ പ്രശ്നം ഒഴിവാക്കാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം\nആദ്യം നടപ്പിലാക്കുക.', topics.CTAS['dev'][0], theme='faq',
 cap_ml='ആപ്പ് ഡെവലപ്\u200cമെന്റിൽ പണം നഷ്ടപ്പെടുന്നുണ്ടോ? മാസം പതിനായിരം രൂപ നിരക്കിൽ ഞങ്ങൾ സഹായിക്കാം. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Are you spending too much on app development without a clear plan? We help founders build at ten thousand rupees a month. Comment BUILD.',
 cap_mg='App development-il panam nashtappadundallo? Maasam pathinayiram roopa nirakkil njangal sahayam cheyyam. BUILD ennu comment cheyoo.')

duo('dvd036', 'costly_quote', 'A', 'classroom', 'ആപ്പ് ഡെവലപ്\u200cമെന്റ് ചെലവ്\nആകുലപ്പെടുത്തുന്നുണ്ടോ?', [('A', 'wide', 'ആദർശേ, ഒരു പുതിയ ആപ്പ് നിർമ്മിക്കാൻ തുടങ്ങുമ്പോൾ ഏജൻസി നൽകുന്ന വലിയ തുക കണ്ട് പലരും പിന്മാറാറുണ്ട്.'), ('V', 'V', 'നിമ്മീ, വലിയ തുക ആദ്യം നൽകാതെ ബിസിനസ് വളർച്ചയ്ക്ക് അനുസരിച്ച് മുന്നോട്ട് പോകാനാണ് പലരും ആഗ്രഹിക്കുന്നത്.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ഡെവലപ്\u200cമെന്റ് സേവനം ലഭ്യമാണ്.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വലിയ തുക മുൻകൂറായി നൽകാതെ\nബിസിനസ് വളർത്തുക.', topics.CTAS['dev'][0], theme='new',
 cap_ml='ആപ്പ് നിർമ്മാണ ചെലവ് ഓർത്ത് വിഷമിക്കുന്നുണ്ടോ? മാസം പതിനായിരം രൂപ നിരക്കിൽ ഞങ്ങൾ സഹായിക്കാം. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Worried about high app development costs? Build with us at ten thousand rupees a month. Comment BUILD.',
 cap_mg='App nirmana celav orthu vishamikkundallo? Maasam pathinayiram roopa nirakkil njangal sahayam cheyyam. BUILD ennu comment cheyoo.')

duo('dvt037', 'website_needed', 'B', 'home', '3 കാര്യം:\nവെബ്\u200cസൈറ്റ് നിർമ്മിക്കുമ്പോൾ', [('A', 'wide', 'അരുണേ, വെബ്\u200cസൈറ്റ് നിർമ്മിക്കാൻ തുടങ്ങുമ്പോൾ പലരും മുഴുവൻ തുകയും മുൻകൂറായി നൽകി ബുദ്ധിമുട്ടാറുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ആദ്യ ഘട്ടത്തിൽ ആവശ്യമുള്ള ഫീച്ചറുകൾ മാത്രം തയ്യാറാക്കുക എന്നതാണ് പ്രധാനപ്പെട്ട ഒരു കാര്യം.'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നിരക്കിൽ ആവശ്യത്തിന് മാത്രം നിർമ്മാണം നടത്തിയാൽ സാമ്പത്തിക ഭാരം കുറയ്ക്കാം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം\nആദ്യം തയ്യാറാക്കുക.', topics.CTAS['dev'][0], theme='tip',
 cap_ml='വെബ്\u200cസൈറ്റ് നിർമ്മാണത്തിൽ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? മാസം പതിനായിരം രൂപ നിരക്കിൽ ഞങ്ങൾ സഹായിക്കാം. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Key things to keep in mind while building a website for your startup. Comment BUILD to know more about our services.',
 cap_mg='Website nirmanathil sraddhikenda pradhana karyangal entokkeyanu? Maasam pathinayiram roopa nirakkil njangal sahayam cheyyam. BUILD ennu comment cheyoo.')

desk('dvk004', 'stuck_project', 'A', 'സോഫ്റ്റ്\u200cവെയർ പണി\nപാതി വഴിയിൽ മുടങ്ങിയോ?', [('W', 'wide', 'സത്യം പറ, പ്രോജക്റ്റ് മുടങ്ങിപ്പോയാൽ ഞാൻ എന്തു ചെയ്യും?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ധന്യ ചെയ്തതുപോലെ ചെയ്യുക.'), ('W', 'close', 'മുഴുവൻ തുകയും നഷ്ടപ്പെട്ടാൽ പിന്നെന്ത് വഴി?'), ('K', 'panel:laptop', 'അവൾ പ്രോജക്റ്റ് ഘട്ടങ്ങളായി തിരിച്ച് നിർമ്മിക്കാൻ തുടങ്ങി.'), ('K', 'panel:tick', 'ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം ആദ്യം ലൈവ് ചെയ്തു.'), ('W', 'think:phone', 'എങ്ങനെയാണ് ഇത്രയും കുറഞ്ഞ ചെലവിൽ ഇത് ചെയ്തത്?'), ('K', 'panel:growth', 'മാസം പതിനായിരം രൂപ വെച്ച് ഡെവലപ്മെന്റ് ചെയ്തു.'), ('K', 'panel:handshake', 'കൂടുതൽ പണം മാർക്കറ്റിംഗിനും സെയിൽസിനും മാറ്റിവെച്ചു.'), ('W', 'gag:shake', 'ഇത് എന്റെ പ്രോജക്റ്റിലും നടപ്പാക്കാൻ പറ്റുമോ?'), ('K', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'മുടങ്ങിയ പ്രോജക്റ്റ് തീർക്കാം\nവാട്സാപ്പ് ചെയ്യൂ', topics.CTAS['dev'][0], example='ധന്യ', theme='faq', opener='warning',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ പ്രോജക്റ്റ് പാതി വഴിയിൽ മുടങ്ങിപ്പോയോ? മാസം പതിനായിരം രൂപ നിരക്കിൽ ബാക്കി പണികൾ പൂർത്തിയാക്കാം.',
 cap_en='Is your software project stuck? Complete development with flexible monthly payments as it grows.',
 cap_mg='സോഫ്റ്റ്\u200cവെയർ പണികൾ പാതി വഴിയിൽ മുടങ്ങിപ്പോയോ? എങ്ങനെ ഈ പ്രശ്നം പരിഹരിക്കാം എന്ന് നോക്കാം.')

