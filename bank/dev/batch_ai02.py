# dev: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dvd006', 'app_idea', 'A', 'office', 'ആപ്പിന്റെ ബജറ്റ് പത്തു ലക്ഷം കവിഞ്ഞു', [('A', 'wide', 'രാഹുലേ, ആപ്പ് നിർമ്മിക്കാൻ വലിയ തുക ചോദിക്കുന്നു.'), ('V', 'V', 'നേഹ, തുടക്കത്തിൽ തന്നെ ലക്ഷങ്ങൾ മുടക്കണോ?'), ('A', 'A', 'ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം ആദ്യം ചെയ്യാം.'), ('V', 'wide', 'ചെലവ് കുറച്ച് ആപ്പ് വിപണിയിൽ ഇറക്കൂ.')],
 'കുറഞ്ഞ ചെലവിൽ\nതുടങ്ങാം ഇപ്പോൾ', topics.CTAS['dev'][0], theme='crm',
 cap_ml='ആപ്പ് നിർമ്മാണത്തിൽ വലിയ തുക മുടക്കുന്നതിന് പകരം പ്രാരംഭ പതിപ്പ് തയ്യാറാക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ബിൽഡ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Instead of spending heavily on app development, build an MVP first. Comment BUILD to know more about our development support.',
 cap_mg='App nirmaanathil valiya thuka mudakkunnathinu pakaram adyam MVP thayaaraakku. Kooduthal விவரങ്ങൾക്ക് BUILD ennu comment cheyyoo.')

duo('dvd007', 'costly_quote', 'B', 'library', 'സോഫ്റ്റ്\u200cവെയർ കോട്ട് കണ്ട്\nഞെട്ടിപ്പോയി', [('A', 'wide', 'അനൂപേ, ആപ്പ് കോട്ട് കണ്ട് പ്രോജക്റ്റ് മാറ്റി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത്രയധികം തുക എങ്ങനെ നൽകും?'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നൽകി ചെയ്യാം.'), ('V', 'wide', 'വലിയ മുൻകൂർ പണം നൽകേണ്ടതില്ലല്ലോ.')],
 'മാസം പതിനായിരം രൂപ\nമാത്രം നൽകുക', topics.CTAS['dev'][0], theme='faq',
 cap_ml='വലിയ മുൻകൂർ പണം നൽകി ആപ്പുകൾ നിർമ്മിക്കേണ്ടതില്ല. മാസം പതിനായിരം രൂപ നിരക്കിൽ സേവനം ലഭ്യമാണ്. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='No need to pay huge upfront money for apps. We build at ten thousand rupees a month. Comment BUILD.',
 cap_mg='Valiya munkoor panam nalki appukal nirmmikkendathilla. Maasam pathinaayiram rupa nirakkil sevanam labhyamaan. BUILD ennu comment cheyyoo.')

duo('dvd008', 'website_needed', 'B', 'rooftop', 'വെബ്\u200cസൈറ്റ് തുക മുഴുവൻ മുൻകൂറായി\nചോദിക്കുന്നു', [('A', 'wide', 'ശ്യാമേ, മുഴുകുടുംബ തുക ആദ്യമേ നൽകണം.'), ('V', 'V', 'ആര്യേ, ഇത് ബിസിനസിനെ ബാധിക്കില്ലേ?'), ('A', 'A', 'ആവശ്യമായ ഭാഗങ്ങൾ ഘട്ടമായി ചെയ്യാം.'), ('V', 'wide', 'മാർക്കറ്റിംഗിന് കൂടി പണം ബാക്കി വയ്ക്കൂ.')],
 'വിപണനത്തിന് പണം\nകരുതി വെക്കൂ', topics.CTAS['dev'][0], theme='new',
 cap_ml='മുൻകൂറായി വലിയ തുക നൽകിയാൽ പിന്നീട് മാർക്കറ്റിംഗിന് പണം ഉണ്ടാകില്ല. സാവധാനം ഘട്ടങ്ങളായി നിർമ്മാണം പൂർത്തിയാക്കൂ. BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Paying all upfront leaves no money for marketing. Build step by step. Comment BUILD.',
 cap_mg='Munkoorayi valiya thuka nalkiyaal pinnod marketingnu panam undaakilla. Saavadhanam ghattangalaayi nirmaanam poorthiyaakku. BUILD ennu comment cheyyoo.')

duo('dvd009', 'stuck_project', 'A', 'classroom', 'മുടങ്ങിപ്പോയ ആപ്പ് പ്രോജക്റ്റ് എന്ത്\nചെയ്യും', [('A', 'wide', 'ആദർശേ, പാതി വഴിയിൽ പണി മുടങ്ങി.'), ('V', 'V', 'നിമ്മീ, ഇനി ഇത് എങ്ങനെ ശരിയാക്കും?'), ('A', 'A', 'ആവശ്യമായവ മാത്രം ആദ്യം പൂർത്തിയാക്കാം.'), ('V', 'wide', 'ഉപഭോക്താക്കൾക്ക് ആവശ്യമുള്ളത് ആദ്യം ചെയ്യാം.')],
 'ആദ്യം ആവശ്യമുള്ളത്\nപൂർത്തിയാക്കുക', topics.CTAS['dev'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ മുടങ്ങിപ്പോയ പ്രോജക്റ്റ് വീണ്ടും എളുപ്പത്തിൽ മുന്നോട്ട് കൊണ്ടുപോകാം. വിശദാംശങ്ങൾക്ക് BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Restart your stuck app project easily with right planning. Comment BUILD for details.',
 cap_mg='Ningalude mudangippoya project veendum eluppathil munnott kondupokaam. Visadamsangalkku BUILD ennu comment cheyyoo.')

duo('dvd010', 'app_idea', 'A', 'metro', 'ആപ്പ് ഐഡിയ ഉണ്ട് പക്ഷെ ഫണ്ട് ഇല്ല', [('A', 'wide', 'കിരണേ, ആപ്പ് തുടങ്ങാൻ വലിയ തുക വേണം.'), ('V', 'V', 'അഞ്ജലീ, ഇത് എന്ത് ചെയ്യും എന്ന് അറിയാമോ?'), ('A', 'A', 'ആദ്യം ലളിതമായ രൂപം പുറത്തിറക്കൂ.'), ('V', 'wide', 'വിപണിയിലെ പ്രതികരണം അറിയാമല്ലോ.')],
 'ലളിതമായ രൂപത്തിൽ\nതുടങ്ങി നോക്കൂ', topics.CTAS['dev'][0], theme='faq',
 cap_ml='ആപ്പ് ആശയങ്ങൾ വലിയ ബജറ്റ് ഇല്ലാതെ തന്നെ വിപണിയിൽ എത്തിക്കാം. കൂടുതൽ അറിയാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Bring your app idea to market without a huge budget. Comment BUILD to know more.',
 cap_mg='App aashayangal valiya budget illaathe thanne vipaniyil ethikkaam. Kooduthal ariyaan BUILD ennu comment cheyyoo.')

duo('dvt011', 'costly_quote', 'A', 'home', '3 കാര്യം: സോഫ്റ്റ്\u200cവെയർ\nനിർമ്മാണത്തിൽ ശ്രദ്ധിക്കുക', [('A', 'wide', 'അരുണേ, ചെലവ് മുൻകൂട്ടി കണക്കാക്കണം.'), ('V', 'V', 'സ്നേഹേ, ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'മാർക്കറ്റിംഗിനുള്ള തുക മാറ്റിവെക്കുക.'), ('V', 'wide', 'ഘട്ടങ്ങളായി മാത്രം പണം നൽകുക.')],
 'പണം ബുദ്ധിപൂർവ്വം\nചെലവഴിക്കുക', topics.CTAS['dev'][0], theme='tip',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ നിർമ്മാണ സമയത്ത് ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ അറിയുക. സഹായത്തിനായി BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Key things to remember while building software. Comment BUILD for support.',
 cap_mg='Software nirmaana samayathu shraddhikkenda pradhaana karyangal ariyaanaam. Sahaayathinaayi BUILD ennu comment cheyyoo.')

duo('dvd012', 'website_needed', 'A', 'office', 'സ്റ്റാർട്ടപ്പ് വെബ്\u200cസൈറ്റ് ചെലവ്\nകുറയ്ക്കാം', [('A', 'wide', 'രാഹുലേ, വെബ്\u200cസൈറ്റ് നിർമ്മാണത്തിന് വൻ തുകയാകും.'), ('V', 'V', 'നേഹ, ഇത് ചെറിയ സംരംഭങ്ങൾക്ക് ബുദ്ധിമുട്ടല്ലേ?'), ('A', 'A', 'മാസം പതിനായിരം രൂപ നൽകി ചെയ്യാം.'), ('V', 'wide', 'മുൻകൂർ വലിയ തുക നൽകേണ്ടതില്ല.')],
 'വലിയ തുക\nനൽകേണ്ടതില്ല', topics.CTAS['dev'][0], theme='new',
 cap_ml='സ്റ്റാർട്ടപ്പുകൾക്ക് കുറഞ്ഞ ചെലവിൽ വെബ്\u200cസൈറ്റും ആപ്പും നിർമ്മിക്കാൻ സഹായിക്കാം. ഈ റീൽ പുതിയ സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Build websites and apps at affordable rates for startups. Send this reel to a friend starting a new business.',
 cap_mg='Startuppukalkku kuranja chilavil websitem appum nirmaanikkaam. Send this reel to your friend starting a new shop.')

desk('dvk001', 'costly_quote', 'A', 'ആപ്പ് ഡെവലപ്\u200cമെന്റിൽ ലക്ഷങ്ങൾ\nആദ്യം മുടക്കണോ?', [('W', 'wide', 'സത്യം പറ, പുതിയ ആപ്പ് ഡെവലപ്\u200cമെന്റിന് ലക്ഷങ്ങൾ ആദ്യം നൽകേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ബിസിനസ് അറിയാവുന്നവരെ പോലെ നീ ബുദ്ധിപരമായി പ്ലാൻ ചെയ്യണം.'), ('W', 'close', 'അതെങ്ങനെയാ? വലിയ തുക മുൻകൂറായി ചോദിച്ചാൽ എന്ത് ചെയ്യും?'), ('K', 'panel:idea', 'ആകാശ് ചെയ്തത് പോലെ ആദ്യം കസ്റ്റമർക്ക് വേണ്ട പ്രധാന ഫീച്ചർ മാത്രം ചെയ്യുക.'), ('K', 'panel:growth', 'തുടക്കത്തിൽ വലിയ തുക ഡെവലപ്\u200cമെന്റിൽ കളയാതെ സെയിൽസിന് മാറ്റി വെക്കണം.'), ('W', 'think:phone', 'എന്നാൽ ബാക്കി തുക മാർക്കറ്റിംഗിന് ഉപയോഗിക്കാൻ കഴിയുമല്ലോ!'), ('K', 'panel:approved', 'ഞങ്ങൾ മാസം പതിനായിരം രൂപ നിരക്കിലാണ് ആപ്പുകളും വെബ്\u200cസൈറ്റുകളും ചെയ്യുന്നത്.'), ('K', 'panel:calendar', 'ഡെവലപ്\u200cമെന്റ് നടക്കുന്ന സമയത്തേക്ക് മാത്രം ഈ തുക നൽകിയാൽ മതിയാകും.'), ('W', 'gag:papers', 'അയ്യോ! ഇത്രയും നാൾ വലിയ ബജറ്റ് ഓർത്ത് പേടിച്ചിരിക്കുകയായിരുന്നു!'), ('K', 'react:laugh', 'നിങ്ങളുടെ ഐഡിയ സ്റ്റാർട്ട് ചെയ്യാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ.')],
 'വലിയ തുക ആദ്യം വേണ്ട\nഡെവലപ്\u200cമെന്റ് തുടങ്ങാം', topics.CTAS['dev'][0], example='ആകാശ്', theme='crm', opener='laptop',
 cap_ml='ആപ്പ് ഡെവലപ്\u200cമെന്റിൽ വലിയ തുക മുൻകൂറായി നൽകി മാർക്കറ്റിംഗ് ബജറ്റ് കളയരുത്. മാസം പതിനായിരം രൂപ നിരക്കിൽ ഡെവലപ്\u200cമെന്റ് സമയത്ത് മാത്രം പണം നൽകി നിങ്ങളുടെ പ്രോജക്റ്റ് ചെയ്യാം. ബിസിനസ് ഐഡിയകൾ വേഗത്തിൽ വിപണിയിൽ എത്തിക്കൂ. കൂടുതൽ വിവരങ്ങൾക്ക് BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Don't spend all your budget upfront on app development. Build step by step at 10,000 rupees a month only during development. Keep your funds for marketing and sales. Comment BUILD to get started.",
 cap_mg='App development-nu valiya thukaa aadhayam mudakkenda. Maasam 10,000 rupees nirakkil project thudangaam. More details-nu BUILD enn comment cheyyu.')
