# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd214', 'angel', 'A', 'rooftop', 'ടേം ഷീറ്റിൽ ഒപ്പിട്ടാൽ ബാധകമാകുന്നത്\nഎന്തൊക്കെ?', [('A', 'wide', 'ശ്യാമേ, ടേം ഷീറ്റിലെ എല്ലാ കാര്യങ്ങളും ഒപ്പുവെച്ച ഉടൻ നിയമപരമായി ബാധകമാണോ?'), ('V', 'V', 'ആര്യേ, അല്ല, ഇതിലെ മിക്ക വ്യവസ്ഥകളും നിയമപരമായി ബാധകമല്ല.'), ('A', 'A', 'പിന്നെ ഏവയാണ് ഒപ്പിട്ട ഉടൻ പാലിക്കേണ്ടത്?'), ('V', 'wide', 'രഹസ്യസ്വഭാവം, പ്രത്യേക അനുമതി എന്നിവ മാത്രമാണ് ഒപ്പിട്ട ഉടൻ ബാധകമാകുന്നത്.')],
 'ടേം ഷീറ്റ്\nമുഴുവൻ ബാധകമല്ല', topics.CTAS['inv'][1], theme='faq',
 cap_ml='ടേം ഷീറ്റിലെ എല്ലാ നിബന്ധനകളും ഒപ്പുവെച്ച ഉടൻ ബാധകമാകില്ല. രഹസ്യസ്വഭാവം പോലെയുള്ള ചില കാര്യങ്ങൾ മാത്രമാണ് ഉടൻ ബാധകമാകുന്നത്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Not all terms in a term sheet are legally binding upon signing. Only specific clauses like confidentiality apply immediately. Share this with your friends.',
 cap_mg='Term sheet-ile ellam terms ottum binding alla. Confidentiality matramaanu binding. Friend-in send cheyyu.')

duo('vd215', 'cofounder_split', 'A', 'library', 'ഷെയർഹോൾഡേഴ്സ് കരാറിലെ അവകാശങ്ങൾ\nകമ്പനിയെ ബാധിക്കുമോ?', [('A', 'wide', 'അനൂപേ, ഷെയർഹോൾഡേഴ്സ് കരാറിലെ പ്രത്യേക അവകാശങ്ങൾ കമ്പനിയെ ബാധിക്കുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ എഴുതിയതുകൊണ്ട് മാത്രം കമ്പനിക്ക് അത് ബാധകമാകില്ല.'), ('A', 'A', 'പിന്നെ എന്ത് ചെയ്യുമ്പോഴാണ് ഇത് കമ്പനിക്ക് ബാധകമാകുന്നത്?'), ('V', 'wide', 'ഇവ ആർട്ടിക്കിൾസ് ഓഫ് അസോസിയേഷനിൽ ഉൾപ്പെടുത്തിയാൽ മാത്രമേ കമ്പനിക്ക് ബാധകമാകൂ.')],
 'കരാർ മാത്രം\nപോരാ വ്യവസ്ഥ വേണം', topics.CTAS['inv'][1], theme='new',
 cap_ml='ഷെയർഹോൾഡേഴ്സ് കരാറിലെ കാര്യങ്ങൾ കമ്പനിയെ ബാധിക്കണമെങ്കിൽ അവ ആർട്ടിക്കിൾസിൽ എഴുതി ചേർക്കണം. ബിസിനസ്സ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en="Shareholders' agreement rights bind the company only if included in the Articles of Association. Send this video to someone building a business.",
 cap_mg='SHA rights company-kku baadhakam aaganam-engil AoA-il ezhuthanam. Business cheyyunna friend-in send cheyyu.')

duo('vd216', 'family_money', 'B', 'home', 'കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങിയാൽ\nമതിയാകുമോ?', [('A', 'wide', 'അരുണേ, ബന്ധുക്കളിൽ നിന്ന് പണം വാങ്ങുമ്പോൾ ഏതെങ്കിലും പേപ്പറുകൾ വേണോ?'), ('V', 'V', 'സ്നേഹേ, കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങുന്നതും ഒരു നിക്ഷേപം തന്നെയാണ്.'), ('A', 'A', 'അപ്പോൾ ഇതിനും രേഖകൾ ആവശ്യമുണ്ടോ?'), ('V', 'wide', 'തീർച്ചയായും, ഷെയറുകളും കൃത്യമായ കരാറുകളും ഫയലിംഗുകളും ഇതിനും വേണം.')],
 'ബന്ധുക്കളുടെ പണവും\nനിക്ഷേപമാണ് നിയമം വേണം', topics.CTAS['inv'][0], theme='crm',
 cap_ml='കുടുംബത്തിൽ നിന്നും സുഹൃത്തുക്കളിൽ നിന്നും പണം വാങ്ങുമ്പോൾ ഔദ്യോഗികമായ രേഖകളും കരാറുകളും ആവശ്യമാണ്. ഈ വിവരം നിങ്ങളുടെ കൂട്ടുകാർക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Money from family and friends is also an investment requiring proper agreements and filings. Share this important tip with your business friends.',
 cap_mg='Family-il ninnu panam vangumpozhum agreementsum filingsum venam. Friend-in send cheyyu.')

duo('vd217', 'nri_investor', 'A', 'metro', 'വിദേശ നിക്ഷേപത്തിന് എഫ്സി ജിപിആർ\nറിപ്പോർട്ട് ചെയ്യണോ?', [('A', 'wide', 'കിരണേ, വിദേശ നിക്ഷേപകൻ പണം തന്നാൽ റിസർവ് ബാങ്കിൽ അറിയിക്കണോ?'), ('V', 'V', 'അഞ്ജലീ, റിപ്പോർട്ട് ചെയ്യേണ്ടത് ഷെയർ അലോട്ട് ചെയ്ത് മുപ്പത് ദിവസത്തിനകമാണ്.'), ('A', 'A', 'ഏത് നിക്ഷേപത്തിനാണ് ഈ റിപ്പോർട്ട് നൽകേണ്ടത്?'), ('V', 'wide', 'റീപാട്രിയേഷൻ അടിസ്ഥാനത്തിലുള്ള വിദേശ നിക്ഷേപത്തിന് ഇത് നിർബന്ധമാണ്.')],
 'വിദേശ നിക്ഷേപത്തിന്\nറിപ്പോർട്ട് നിർബന്ധം', topics.CTAS['inv'][1], theme='faq',
 cap_ml='വിദേശത്തുനിന്നുള്ള നിക്ഷേപങ്ങൾക്ക് മുപ്പത് ദിവസത്തിനകം ആർബിഐയിൽ റിപ്പോർട്ട് നൽകേണ്ടതുണ്ട്. ഈ വിവരം പ്രവാസികളായ സുഹൃത്തുക്കൾക്ക് അയച്ചുകൊടുക്കൂ.',
 cap_en='Foreign investments on a repatriation basis require reporting to the RBI within thirty days. Send this helpful video to your NRI friends.',
 cap_mg='Foreign investment-nu RBI-yil report cheyyuka vendathu 30 days-il aanu. NRI friend-in send cheyyu.')

duo('vd218', 'founder_raising', 'A', 'classroom', 'നിക്ഷേപകന്റെ പണം ഉടൻ ചെലവാക്കാൻ\nപറ്റുമോ?', [('A', 'wide', 'ആദർശേ, നിക്ഷേപകനിൽ നിന്ന് അക്കൗണ്ടിൽ പണം വന്നാൽ ഉടൻ അത് ചെലവാക്കാമോ?'), ('V', 'V', 'നിമ്മീ, ഇല്ല, പാസ് ത്രീ ഫയൽ ചെയ്യുന്നത് വരെ പണം ഉപയോഗിക്കാൻ പാടില്ല.'), ('A', 'A', 'എപ്പോഴാണ് ഈ പാസ് ത്രീ ഫയൽ ചെയ്യേണ്ടത്?'), ('V', 'wide', 'പണം ലഭിച്ച് നിശ്ചിത ദിവസത്തിനകം അലോട്ട്മെന്റ് നടത്തി ഇത് ഫയൽ ചെയ്യണം.')],
 'പാസ് ത്രീക്ക് ശേഷം\nമാത്രമേ പണം എടുക്കൂ', topics.CTAS['inv'][0], theme='new',
 cap_ml='നിക്ഷേപകരിൽ നിന്ന് പണം ലഭിച്ചാൽ പാസ് ത്രീ ഫയൽ ചെയ്തതിന് ശേഷം മാത്രമേ അത് ഉപയോഗിക്കാൻ പാടൂ. ഈ വിവരം സംരംഭകരായ കൂട്ടുകാർക്ക് പങ്കുവെക്കൂ.',
 cap_en='Money received from investors cannot be used until the PAS-3 form is successfully filed. Share this essential compliance rule with your peers.',
 cap_mg='Investor-il ninnu kittiya panam PAS-3 file cheyyunnathu vare use cheyyaruthu. Startup friend-in send cheyyu.')

desk('vk013', 'founder_raising', 'A', 'നിക്ഷേപ പണം\nഉടൻ ചെലവാക്കാമോ?', [('W', 'wide', 'സത്യം പറ, നിക്ഷേപ തുക കിട്ടിയ ഉടൻ ചെലവാക്കിയാൽ കമ്പനി പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ PAS-3 ഫയൽ ചെയ്യും മുൻപ് നീ ആ പണം തൊടാൻ പാടില്ല.'), ('W', 'close', 'അക്കൗണ്ടിൽ പണം വന്നില്ലേ പിന്നെ എന്താണ് തടസ്സം?'), ('K', 'panel:docs', 'നേഹ തുക കിട്ടിയ ഉടൻ തന്നെ ചിലവുകൾക്കായി എടുത്തു തുടങ്ങി.'), ('K', 'panel:warning', 'എന്നാൽ നിയമപ്രകാരം രേഖകൾ സമർപ്പിക്കാൻ വൈകി.'), ('W', 'think:calendar', 'രേഖകൾ സമർപ്പിക്കുന്നത് വരെ പണം അനക്കാൻ പാടില്ലെന്നാണോ നിയമം?'), ('K', 'panel:clock', 'അതെ, അലോട്ട്മെന്റ് നടത്തി PAS-3 ഫയൽ ചെയ്ത ശേഷമേ പണം ഉപയോഗിക്കാവൂ.'), ('K', 'panel:shield', 'അത് വരെ ആ നിക്ഷേപ തുക ബിസിനസ്സിനായി ഉപയോഗിക്കാൻ നിയമമില്ല.'), ('W', 'gag:shake', 'ഇതറിയാതെ പണം എടുത്താൽ വലിയ കുഴപ്പത്തിൽ ചാടുമല്ലോ!'), ('K', 'react:laugh', 'നിയമവശങ്ങൾ അറിഞ്ഞു മാത്രം അടുത്ത ഘട്ടത്തിലേക്ക് കടക്കുക.'), ('W', 'close', 'തീർച്ചയായും, ഇനി മുതൽ എല്ലാ നിയമങ്ങളും പാലിക്കാം.')],
 'പണം ഉപയോഗിക്കും മുൻപ്\nPAS-3 ഫയൽ ചെയ്യുക.', topics.CTAS['inv'][1], example='നേഹ', theme='faq', opener='bank',
 cap_ml='നിക്ഷേപ തുക കിട്ടിയാൽ PAS-3 ഫയൽ ചെയ്യുന്നത് വരെ ആ പണം ചെലവാക്കാൻ പാടില്ല.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Do not use investment funds until PAS-3 form is filed.',
 cap_mg='Do not use investment funds until PAS-3 form is filed.')

