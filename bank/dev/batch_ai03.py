# dev: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dvd013', 'costly_quote', 'B', 'office', 'ആപ്പ് നിർമ്മാണത്തിന് അഞ്ചു\nലക്ഷത്തിന്റെ കോട്ട് കിട്ടിയോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് നിർമ്മാണത്തിന് അഞ്ചു ലക്ഷത്തിന്റെ കോട്ട് കിട്ടി തലവേദനയായി.'), ('V', 'V', 'നേഹ, തുടക്കത്തിൽ തന്നെ ഇത്രയും വലിയ തുക കൊടുത്തു ചെയ്യണോ?'), ('A', 'A', 'ആദ്യം ആവശ്യമുള്ളത് മാത്രം ചെയ്ത് മാസം പതിനായിരം രൂപയ്ക്ക് ആപ്പ് നിർമ്മിക്കാം.'), ('V', 'wide', 'ബാക്കി തുക മാർക്കറ്റിംഗിന് ഉപയോഗിച്ച് ബിസിനസ്സ് വളർത്താം.')],
 'വലിയ തുക ആദ്യം നൽകരുത്\nബുദ്ധിപരമായി ആപ്പ് നിർമ്മിക്കൂ', topics.CTAS['dev'][0], theme='crm',
 cap_ml='ആപ്പ് നിർമ്മാണത്തിന് തുടക്കത്തിൽ തന്നെ വലിയ തുക ചിലവാക്കേണ്ടതില്ല. ആവശ്യമുള്ള ഫീച്ചറുകൾ മാത്രം ആദ്യം ചെയ്ത് ബിസിനസ്സ് തുടങ്ങാം. സംശയങ്ങൾ അറിയാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="You don't need to spend huge amounts upfront for app development. Start with core features and focus on marketing. Comment BUILD to know more.",
 cap_mg='App nirmaanathinu thudakkathil thanne valiya thuka chilavaakkendathilla. Aavashyamulla features maathram aadyam cheythu business thudangaam. Samshayangal ariyaan BUILD enn comment cheyyu.')

duo('dvd014', 'website_needed', 'A', 'rooftop', 'വെബ്\u200cസൈറ്റ് നിർമ്മാണത്തിന് ലക്ഷങ്ങൾ\nമുൻകൂറായി നൽകേണ്ടതുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, വെബ്\u200cസൈറ്റ് നിർമ്മാണത്തിന് മുഴുവൻ തുകയും മുൻകൂറായി ചോദിക്കുന്നു.'), ('V', 'V', 'ആര്യേ, മുഴുവൻ തുകയും ഒന്നിച്ച് നൽകേണ്ട ആവശ്യമുണ്ടോ?'), ('A', 'A', 'ഡെവലപ്\u200cമെന്റ് നടക്കുന്ന സമയത്ത് മാസം പതിനായിരം രൂപ നൽകിയാൽ മതിയല്ലോ.'), ('V', 'wide', 'കസ്റ്റമർക്ക് വേണ്ട കാര്യങ്ങൾ ആദ്യം ചെയ്ത് സൈറ്റ് ലൈവാക്കാം.')],
 'മുൻകൂർ തുക നൽകരുത്\nആവശ്യത്തിന് മാത്രം നൽകൂ', topics.CTAS['dev'][0], theme='faq',
 cap_ml='വെബ്\u200cസൈറ്റ് നിർമ്മിക്കുമ്പോൾ മുഴുവൻ തുകയും മുൻകൂറായി നൽകി റിസ്ക് എടുക്കരുത്. മാസം പതിനായിരം രൂപ നിരക്കിൽ സേവനം ലഭ്യമാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Avoid paying the full amount upfront for website development. Get your site built at ten thousand rupees per month. Comment BUILD for details.',
 cap_mg='Website nirmaanathinu muzhuvan thukayum munkoorayi nalki risk edukkaruth. Maasam pathinaayiram roopa nirakkil sevanam labhyamaan. Kooduthal vivarangalkk BUILD enn comment cheyyu.')

duo('dvd015', 'stuck_project', 'A', 'library', 'സോഫ്റ്റ്\u200cവെയർ നിർമ്മാണം പകുതിക്ക്\nവെച്ച് മുടങ്ങിപ്പോയോ?', [('A', 'wide', 'അനൂപേ, സോഫ്റ്റ്\u200cവെയർ നിർമ്മാണം പകുതി വഴിയിൽ മുടങ്ങിപ്പോയി കിടക്കുകയാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി ഇത് മുഴുവൻ പുതിയതായി ചെയ്ത് പണം കളയണോ?'), ('A', 'A', 'അത്യാവശ്യ ഫീച്ചറുകൾ മാത്രം ചെയ്ത് മാസം പതിനായിരം രൂപയ്ക്ക് ഇത് തീർക്കാം.'), ('V', 'wide', 'മാർക്കറ്റിംഗിന് പണം മാറ്റിവെച്ച് ബിസിനസ്സ് വേഗത്തിൽ തുടങ്ങാം.')],
 'പണം വെറുതെ കളയരുത്\nവേഗത്തിൽ ലൈവാക്കൂ', topics.CTAS['dev'][0], theme='new',
 cap_ml='മുടങ്ങിപ്പോയ സോഫ്റ്റ്\u200cവെയർ പ്രോജക്റ്റുകൾ കുറഞ്ഞ ചെലവിൽ പൂർത്തിയാക്കാം. മാർക്കറ്റിംഗിന് കൂടി പണം മാറ്റിവെച്ച് ബിസിനസ്സ് വിജയിപ്പിക്കൂ. വിശദമായി അറിയാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Complete your stuck software projects easily. Save your budget for marketing and launch faster. Comment BUILD to connect with us.',
 cap_mg='Mudangippoya software projectukal kuranja chelavil poorthiyaakkaam. Marketinginn koodi panam maattivetch business vijayippikkoo. Vishadamaayi ariyaan BUILD enn comment cheyyu.')

duo('dvd016', 'app_idea', 'A', 'metro', 'ആപ്പ് ഐഡിയ ഉണ്ട് പക്ഷെ ബജറ്റ്\nകുറവാണോ?', [('A', 'wide', 'കിരണേ, ബിസിനസ്സിന് പുതിയൊരു ആപ്പ് ഐഡിയ ഉണ്ട് പക്ഷെ ബജറ്റ് കുറവാണ്.'), ('V', 'V', 'അഞ്ജലീ, എന്നാൽ പിന്നെ ആപ്പ് ഐഡിയ മാറ്റി വെക്കുകയാണോ?'), ('A', 'A', 'വലിയ തുക ഇല്ലാതെ മാസം പതിനായിരം രൂപയ്ക്ക് ആപ്പ് നിർമ്മിച്ച് തുടങ്ങാം.'), ('V', 'wide', 'ആദ്യ ഘട്ടത്തിൽ കുറഞ്ഞ ഫീച്ചറുകൾ മാത്രം ചെയ്ത് മാർക്കറ്റിൽ ഇറക്കാം.')],
 'ഐഡിയ മാറ്റിവെക്കേണ്ട\nഉടൻ തട്ടകത്തിൽ ഇറങ്ങൂ', topics.CTAS['dev'][0], theme='crm',
 cap_ml='നല്ലൊരു ആപ്പ് ഐഡിയ ഉണ്ടെങ്കിൽ ബജറ്റ് ഓർത്ത വിഷമിക്കേണ്ട. മാസം പതിനായിരം രൂപയ്ക്ക് ഡെവലപ്\u200cമെന്റ് നടക്കാം. കൂടുതൽ അറിയാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Got a great app idea but low on budget? Build your app for ten thousand rupees per month during development. Comment BUILD to know more.',
 cap_mg='Nalloru app idea undengil budget oorthu vishamikkenda. Maasam pathinaayiram roopaykk development nadakkaam. Kooduthal ariyaan BUILD enn comment cheyyu.')

duo('dvd017', 'costly_quote', 'A', 'beach', 'സോഫ്റ്റ്\u200cവെയർ നിർമ്മാണത്തിൽ വലിയ തുക\nനഷ്ടപ്പെടുന്നുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, സോഫ്റ്റ്\u200cവെയർ നിർമ്മാണത്തിന് വലിയ തുക നൽകി ഫണ്ട് തീർന്നുപോയി.'), ('V', 'V', 'ദിവ്യേ, ഇനി മാർക്കറ്റിംഗ് എങ്ങനെ ചെയ്യും എന്ന് ഒരു പിടിയില്ല അല്ലേ?'), ('A', 'A', 'ഡെവലപ്\u200cമെന്റിന് മാസം പതിനായിരം രൂപ നൽകി ബാക്കി പണം സൂക്ഷിക്കാം.'), ('V', 'wide', 'ആദ്യം കസ്റ്റമർക്ക് വേണ്ടത് മാത്രം ചെയ്ത് വിപണിയിൽ എത്താം.')],
 'ഫണ്ട് സൂക്ഷിച്ച് ഉപയോഗിക്കൂ\nമാർക്കറ്റിംഗ് പ്രധാനം', topics.CTAS['dev'][0], theme='new',
 cap_ml='സോഫ്റ്റ്\u200cവെയർ ഡെവലപ്\u200cമെന്റിൽ പണം മുഴുവൻ തീർക്കരുത്. മാസം പതിനായിരം രൂപ നിരക്കിൽ ആപ്പ് അല്ലെങ്കിൽ വെബ്\u200cസൈറ്റ് നിർമ്മിക്കാം. കൂടുതൽ അറിയാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en="Don't exhaust your business funds entirely on software building. Keep money for sales and marketing. Comment BUILD to reach us. What questions do you have? Comment below!",
 cap_mg='Software development-il panam muzhuvan theerkaruth. Maasam pathinaayiram roopa nirakkil app allenkil website nirmaakkaam. Kooduthal ariyaan BUILD enn comment cheyyu. Ningalkk ithil enth samshayamaan? Comment cheyyu!')

duo('dvt018', 'app_idea', 'B', 'gym', '3 കാര്യം: ആപ്പ് നിർമ്മാണം\nതുടങ്ങുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ആപ്പ് നിർമ്മാണം തുടങ്ങുമ്പോൾ എന്തൊക്കെ കാര്യങ്ങളാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('V', 'V', 'റിയാ, വലിയ തുക ആദ്യം തന്നെ കൊടുത്ത് അമളി പറ്റാതിരിക്കാൻ വഴിയുണ്ടോ?'), ('A', 'A', 'പ്രധാന ഫീച്ചറുകൾ മാത്രം ആദ്യം ചെയ്യുക, മാസം പതിനായിരം രൂപയിൽ തുടക്കം കുറിക്കുക.'), ('V', 'wide', 'മാർക്കറ്റിംഗിന് തുക മാറ്റി വെച്ച് ഉപഭോക്താക്കളെ വേഗത്തിൽ കണ്ടെത്തുക.')],
 'ഫീച്ചറുകൾ കുറച്ച് തുടങ്ങൂ\nമാർക്കറ്റിംഗിൽ ശ്രദ്ധിക്കൂ', topics.CTAS['dev'][0], theme='tip',
 cap_ml='ആപ്പ് നിർമ്മിക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ മറക്കരുത്. വലിയ ഫണ്ട് ആദ്യം തന്നെ ചെലവാക്കാതെ ബിസിനസ്സ് സ്മാർട്ടായി ചെയ്യാം. വിവരങ്ങൾക്ക് BUILD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Keep these 3 tips in mind before starting your app development. Save your capital for business growth. Comment BUILD for more information.',
 cap_mg='App nirmaakkumbol ee moonnu kaaryangal marakkaruth. Valiya fund aadyam thanne chelavaakkaathe business smart-aayi cheyyaam. Vivarangalkk BUILD enn comment cheyyu.')

desk('dvk002', 'app_idea', 'A', 'ആപ്പ് ഉണ്ടാക്കാൻ മുഴുവൻ തുകയും\nആദ്യം നൽകേണ്ടി വരുമോ?', [('W', 'wide', 'ആപ്പ് വികസിപ്പിക്കാൻ വലിയ തുക ആദ്യം നൽകേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷെ നീ ആവശ്യമുള്ള ഭാഗം ആദ്യം ചെയ്തു നോക്കൂ.'), ('W', 'close', 'ആദ്യം വലിയ തുക കൊടുത്താൽ എന്താണ് പ്രശ്നം?'), ('K', 'panel:shop', 'സതീശൻ വലിയ തുക നൽകി ആപ്പ് ഉണ്ടാക്കി മാർക്കറ്റിംഗിന് പണമില്ലാതെയായി.'), ('W', 'think:laptop', 'അപ്പോൾ ആവശ്യമായ ഫീച്ചറുകൾ മാത്രം ആദ്യം ചെയ്താൽ മതിയോ?'), ('K', 'panel:growth', 'അതെ. ഉപഭോക്താവിന് വേണ്ടത് മാത്രം ചെയ്ത് വേഗത്തിൽ ലോഞ്ച് ചെയ്യാം.'), ('K', 'panel:phone', 'ഞങ്ങൾ മാസം പതിനായിരം രൂപ നിരക്കിലാണ് ബിസിനസുകൾക്ക് ആപ്പ് നൽകുന്നത്.'), ('K', 'panel:tick', 'ഡെവലപ്മെന്റ് നടക്കുന്നത്രയും കാലം മാത്രം ഈ തുക നൽകിയാൽ മതിയാകും.'), ('W', 'gag:papers', 'ഇത് കേട്ടപ്പോൾ വലിയൊരു ആശ്വാസം തോന്നി!'), ('K', 'react:laugh', 'ബാക്കി തുക പരസ്യത്തിനും മാർക്കറ്റിംഗിനുമായി മാറ്റിവെക്കാം.'), ('W', 'close', 'ഇനി ബിസിനസ് ധൈര്യമായി തുടങ്ങാം!')],
 'ആവശ്യമുള്ളത് ആദ്യം ചെയ്യൂ\nപണം കരുതൂ', topics.CTAS['dev'][0], example='സതീശൻ', theme='crm', opener='idea',
 cap_ml='ആപ്പ് നിർമ്മാണത്തിന് വലിയ തുക മുൻകൂറായി നൽകേണ്ടതില്ല. ബിസിനസിന് ആവശ്യമുള്ള പ്രധാന ഫീച്ചറുകൾ മാത്രം ആദ്യം ചെയ്ത് വേഗത്തിൽ വിപണിയിൽ ഇറങ്ങാം. മാസം പതിനായിരം രൂപ നിരക്കിൽ ആപ്പ് നിർമ്മിക്കാൻ BUILD എന്ന് കമന്റ് ചെയ്യൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ് ഉള്ളത്? കമന്റ് ചെയ്യൂ.',
 cap_en='No need to spend a huge amount upfront for app development. Build core features first, launch quickly, and keep money for marketing. Comment BUILD to connect with us. What questions do you have about this? Comment below.',
 cap_mg='App nirmaanathinu valiya thuka munkooraayi nalkendathilla. Masam Pathinaayiram roopa nirakkil app nirmaanathinu BUILD ennu comment cheyyu. Ningalkku ithil enth samshayam aanullath? Comment cheyyu.')

