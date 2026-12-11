# hacks: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd017', 'student_founder', 'A', 'library', 'എൻക്വയറി മറക്കുമ്പോൾ?', [('A', 'wide', 'അനൂപേ, എന്റെ കസ്റ്റമർ മെസ്സേജ് വന്നു, മറുപടി വൈകി.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്തു കാരണത്താലാണ് ഇതു?'), ('A', 'A', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ 2011 പഠനം പറയുന്നു, ഒരു മണിക്കൂറിൽ മറുപടി 7 മടങ്ങ് സാധ്യത.'), ('V', 'wide', 'വേഗത്തിൽ മറുപടി, വിറ്റുമാറും.')],
 'വേഗം = വിജയം\nമറുപടി ഒരു മണിക്കൂർ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='കോച്ചിയിലെ ഒരു ഹോം ബേക്കർ ദിനംപ്രതി 5 ഓർഡർ ലഭിക്കുന്നു. ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ 2011 പഠനം പറയുന്നത്, ഒരു മണിക്കൂറിൽ മറുപടി നൽകുന്നത് 7 മടങ്ങ് വിജയ സാധ്യത നൽകുന്നു. നിങ്ങൾക്കും വേഗത്തിൽ മറുപടി നൽകാൻ ശ്രമിക്കാമോ?',
 cap_en='A home baker in Kochi gets about five orders daily. A Harvard Business Review 2011 study shows replying within an hour makes leads 7 times more likely to convert. Will you try responding faster?',
 cap_mg='Kochi home baker daily 5 orders. Harvard Business Review 2011 study says reply within hour gives 7x chance. Ninne reply fast aakan try cheyyumo?')

duo('hkd018', 'women_founder', 'B', 'home', 'ഉൽപ്പന്നം തുടങ്ങാൻ മുൻപായി?', [('A', 'wide', 'അരുണേ, പുതിയ സ്നാക്ക് റെസിപി ഉണ്ടാക്കി, സ്റ്റോക്ക് നിറച്ചു.'), ('V', 'V', 'സ്നേഹേ, വിപണി ആവശ്യമുണ്ടോ?'), ('A', 'A', 'CB ഇൻസൈറ്റ്സ് 2014 പഠനം പറയുന്നു, മാർക്കറ്റ് ആവശ്യമില്ലാതെ 42% സ്റ്റാർട്ടപ്പുകൾ വീഴുന്നു.'), ('V', 'wide', 'വില്പനയ്ക്ക് മുമ്പേ പരിശോധിക്കുക, വിജയമാകും.')],
 'വില്പനയ്ക്ക് മുൻപേ പരിശോധിക്കുക\nവാസ്തവം മാത്രം', topics.CTAS['hacks'][0], theme='new',
 cap_ml='ഒരു വീട്ടിൽ സ്നാക്ക് ബിസിനസ് തുടങ്ങുന്നവൾക്ക്, ആദ്യം ഉപഭോക്താക്കളുമായി സംസാരിക്കുന്നത് പ്രധാനമാണ്. CB ഇൻസൈറ്റ്സ് 2014 പഠനം കാണിക്കുന്നു, മാർക്കറ്റ് ആവശ്യമില്ലാതെ 42% സ്റ്റാർട്ടപ്പുകൾ പരാജയപ്പെടുന്നു. നിങ്ങളുടെ ഉൽപ്പന്നം ആദ്യം പരിശോധിക്കുമോ?',
 cap_en='For a home-based snack entrepreneur, talking to real customers first is crucial. CB Insights 2014 study shows 42% of startups fail due to no market need. Will you test your product first?',
 cap_mg='Home snack startup-innu real customers koodi samsarikkuka important. CB Insights 2014 study 42% fail market need illa. Ninte product test cheyyumo?')

duo('hkd019', 'freelancer', 'B', 'metro', 'കാഷ് ഇല്ലാതെ ബിസിനസ്?', [('A', 'wide', 'കിരണേ, ഫ്രീലാൻസ് പ്രോജക്റ്റുകൾക്ക് പണം വരാത്തതുകൊണ്ട് ആശങ്ക.'), ('V', 'V', 'അഞ്ജലീ, എന്തു ചെയ്യാം?'), ('A', 'A', 'ജെപി മോർഗൺ ചേസ് ഇൻസ്റ്റിറ്റ്യൂട്ട് 2016 കണ്ടെത്തി, 27 ദിവസത്തെ കാഷ് ബഫർ ആവശ്യമാണ്.'), ('V', 'wide', 'ആഴ്ചതോറും കാഷ് നോക്കുക, ബഫർ സൃഷ്ടിക്കുക.')],
 'കാഷ് നോക്കുക, ജീവിതം\nബഫർ ഉണ്ടാക്കൂ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='ഗോൾഫ്\u200cയിൽ നിന്നുള്ള ഒരു ഫ്രീലാൻസറിന്, ആഴ്ചതോറും കാഷ് സ്ഥിതി പരിശോധിക്കുന്നത് സുരക്ഷിതമാണ്. JPMorgan Chase Institute 2016 കണ്ടെത്തിയത്, ചെറിയ ബിസിനസുകൾക്ക് ശരാശരി 27 ദിവസത്തെ ബഫർ വേണമെന്ന്. നിങ്ങൾക്ക് കാഷ് ബഫർ ഉണ്ടാക്കാൻ ശ്രമിക്കുമോ?',
 cap_en='A freelancer from the Gulf should monitor cash weekly for safety. JPMorgan Chase Institute 2016 found small businesses need about a 27‑day cash buffer. Will you build a cash buffer?',
 cap_mg='Gulf freelancer cash weekly check cheyyuka safe aanu. JPMorgan Chase Institute 2016 says 27 days buffer needed. Ninte cash buffer create cheyyumo?')

duo('hkd020', 'proprietor', 'A', 'library', 'കസ്റ്റമർ പോയാൽ ബിസിനസ്?', [('A', 'wide', 'അനൂപേ, പുതിയ ഉപഭോക്താക്കളെ തേടി, പഴയവർ പോയി.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്തു ചെയ്യണം?'), ('A', 'A', 'ബെയ്ൻ ആൻഡ് കമ്പനി പഠനം പറയുന്നു, 5% റിട്ടെൻഷൻ വർദ്ധന 25%-95% ലാഭം കൂട്ടുന്നു.'), ('V', 'wide', 'പഴയവർ നിലനിർത്താൻ മുൻഗണന നൽകൂ.')],
 'പഴയവരെ നിലനിർത്തൂ\nലാഭം സ്വാഭാവികം', topics.CTAS['hacks'][0], theme='new',
 cap_ml='കൊച്ചിയിലെ ഒരു കട ഉടമ, പഴയ ഉപഭോക്താക്കളെ നിലനിർത്താൻ ശ്രമിക്കുന്നു. Bain & Company പഠനം കാണിക്കുന്നു, 5% റിട്ടെൻഷൻ വർദ്ധന 25%‑95% ലാഭം കൂട്ടുന്നു. നിങ്ങളുടെ പഴയ ഉപഭോക്താക്കളെ കൂടുതൽ വിലമതിക്കുമോ?',
 cap_en='A shop owner in Kochi wants to retain old customers. Bain & Company research shows a 5% retention boost can raise profits by 25%‑95%. Will you value your existing customers more?',
 cap_mg='Kochi shop owner old customers retain cheyyan try cheyyunnu. Bain & Company research 5% retention boost profit 25%-95% increase. Ninte old customers value cheyyumo?')

duo('hkd021', 'returnee', 'A', 'rooftop', 'പേയ്മെന്റ് വൈകി?', [('A', 'wide', 'ശ്യാമേ, ഗൾഫിൽ നിന്ന് മടക്കിയപ്പോൾ പേയ്മെന്റ് വൈകി.'), ('V', 'V', 'ആര്യേ, ഇത് നിയമപരമോ?'), ('A', 'A', 'MSMED ആക്റ്റ് 2006 പ്രകാരം, 45 ദിവസത്തിനുള്ളിൽ പേയ്മെന്റ് വേണം.'), ('V', 'wide', 'പെയ്മെന്റ് എഴുത്തിൽ ഉറപ്പാക്കുക, സമയം പാലിക്കുക.')],
 'പെയ്മെന്റ് എഴുത്തിൽ\nഗൾഫിലെ സഹോദരന്\u200d ഇത് അയക്കൂ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='ഗൾഫിലെ ഒരു സുഹൃത്ത്\u200cക്ക് പേയ്മെന്റ് വൈകി. MSMED ആക്റ്റ് 2006 പ്രകാരം, 45 ദിവസത്തിനുള്ളിൽ പേയ്മെന്റ് ചെയ്യണം. ഈ വിവരങ്ങൾ ഗൾഫിലെ സഹോദരന്\u200d അയക്കൂ.',
 cap_en='A friend in the Gulf faced delayed payment. The MSMED Act 2006 mandates payment within 45 days. Send this to your brother in the Gulf.',
 cap_mg='Gulf friend payment delay. MSMED Act 2006 says 45 days max. Gulf brother-kk send cheyyu.')

duo('hkt022', 'student_founder', 'A', 'home', '3 കാര്യം: ബിസിനസ് അക്കൗണ്ട്', [('A', 'wide', 'അരുണേ, വ്യക്തിഗത അക്കൗണ്ടിൽ ബിസിനസ് പണം ചേർക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് കുഴപ്പമോ?'), ('A', 'A', 'ബാങ്കുകൾ ശുപാർശ ചെയ്യുന്നു, വേർപിരിയുന്ന അക്കൗണ്ട് നികുതി സമയത്ത് രേഖകൾ ശുദ്ധമാക്കുന്നു.'), ('V', 'wide', 'വേർ അക്കൗണ്ട്, സുതാര്യത.')],
 'വേർ അക്കൗണ്ട്, ശാന്തി\nറേഖകൾ സുതരം', topics.CTAS['hacks'][1], theme='tip',
 cap_ml='ഒരു വിദ്യാർത്ഥി സംരംഭകൻ, വ്യക്തിഗത അക്കൗണ്ടിൽ ബിസിനസ് പണം ഇടുന്നു. ബാങ്കുകൾ ശുപാർശ ചെയ്യുന്നത്, വേർപിരിയുന്ന അക്കൗണ്ട് നികുതി സമയത്ത് രേഖകൾ സുതാര്യമാക്കുന്നു. നിങ്ങൾക്കും വേർ അക്കൗണ്ട് തുറക്കുമോ?',
 cap_en='A student entrepreneur mixes personal and business money. Banks recommend a separate account to keep records clean at tax time. Will you open a separate business account?',
 cap_mg='Student entrepreneur personal business money mix cheyyunnu. Banks recommend separate account for clean records at tax time. Ninte separate business account open cheyyumo?')

