# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd069', 'proprietor', 'A', 'office', '12 ഇൻക്വയറി വന്നപ്പോൾ മറുപടി നൽകാൻ\nഒരു ദിവസം വൈകി', [('A', 'wide', 'രാഹുലേ, ഫോണിൽ വന്ന എൻക്വയറിക്ക് മറുപടി നൽകാൻ വൈകിയോ?'), ('V', 'V', 'നേഹ, അത് സാരമില്ലെന്നാണോ വിചാരിക്കുന്നത്?'), ('A', 'A', 'ഒരു പഠനപ്രകാരം ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകിയാൽ സാധ്യത ഏഴിരട്ടിയാണ്.'), ('V', 'wide', 'സമയം കളയാതെ ഉടൻ തന്നെ മറുപടി നൽകുക.')],
 'വൈകിയാൽ അവസരം നഷ്ടമാകും\nവേഗം മറുപടി നൽകുക', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ബിസിനസ് എൻക്വയറികൾക്ക് വേഗത്തിൽ മറുപടി നൽകുന്നത് വലിയ മാറ്റമുണ്ടാക്കും. ഒരു മണിക്കൂറിനുള്ളിൽ മറുപടി നൽകിയാൽ ലീഡ് ക്വാളിഫൈ ചെയ്യാനുള്ള സാധ്യത വളരെ കൂടുതലാണെന്ന് പഠനങ്ങൾ പറയുന്നു. നിങ്ങളുടെ ബിസിനസിൽ ഇത് പാലിക്കാറുണ്ടോ?',
 cap_en='Responding quickly to business enquiries can drastically improve your conversion rates. Studies show that replying within the hour increases your chances significantly. Do you follow this practice in your business?',
 cap_mg='Enquiries-inu vegam marupadi nalkunathu business-il romba mukhyamanu. Oru manikoorinnullil marupadi nalkiyalulla sadhyatha kurichu ariyamo?')

duo('hkd071', 'freelancer', 'A', 'home', '27 ദിവസത്തെ ക്യാഷ് ബഫർ കയ്യിലുണ്ടോ?', [('A', 'wide', 'അരുണേ, കയ്യിലെ പണം പെട്ടെന്ന് തീർന്നു പോകുന്നുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, ഇത് പല സ്ഥാപനങ്ങളെയും ബാധിക്കാറുണ്ട്.'), ('A', 'A', 'ചെറുകിട സ്ഥാപനങ്ങളിൽ ഭൂരിഭാഗത്തിനും കുറഞ്ഞ ദിവസത്തെ പണം മാത്രമാണ് കരുതലുള്ളത്.'), ('V', 'wide', 'സുരക്ഷിതമായി മുന്നോട്ട് പോകാൻ കരുതൽ ധനം വേണം.')],
 'കയ്യിൽ കരുതൽ ധനം വേണം\nപ്രതിസന്ധികളെ നേരിടാൻ\nതയ്യാറാവുക', topics.CTAS['hacks'][1], theme='new',
 cap_ml='ബിസിനസിൽ എപ്പോഴും ഒരു ക്യാഷ് ബഫർ സൂക്ഷിക്കുന്നത് അത്യാവശ്യമാണ്. പല സ്ഥാപനങ്ങളും കുറഞ്ഞ ദിവസത്തെ പ്രവർത്തന മൂലധനം മാത്രമാണ് കയ്യിൽ കരുതുന്നത്. നിങ്ങളുടെ ബിസിനസിൽ സാമ്പത്തിക സുരക്ഷിതത്വം ഉറപ്പാക്കാറുണ്ടോ?',
 cap_en='Maintaining a cash buffer is crucial for any business to survive unexpected rough patches. Many small businesses operate with very limited cash reserves. How do you manage your business cash flow?',
 cap_mg='Business-il cash buffer sookshikkunnathu apakidangalil ninnu rakshane nalkum. Ningalude kayyil ethra divasathe cash undu?')

duo('hkd072', 'women_founder', 'A', 'library', 'കസ്റ്റമർ മാറിയാൽ ബിസിനസ് ലാഭം\nകുറയുമോ?', [('A', 'wide', 'അനൂപേ, ഉള്ള കസ്റ്റമർമാരെ നിലനിർത്താൻ ശ്രദ്ധിക്കാറുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പുതിയവരെ കിട്ടുന്നതിനേക്കാൾ പ്രധാനമാണ് പഴയവരെ നിലനിർത്തുന്നത്.'), ('A', 'A', 'നിലവിലുള്ള കസ്റ്റമർമാരെ നിലനിർത്തിയാൽ ലാഭം ഇരട്ടിയാകും.'), ('V', 'wide', 'കസ്റ്റമർ റിലേഷൻഷിപ്പിൽ ശ്രദ്ധ കേന്ദ്രീകരിക്കുക.')],
 'പഴയ കസ്റ്റമർമാരെ നിലനിർത്തുക\nലാഭം വർദ്ധിപ്പിക്കാം', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='കസ്റ്റമർമാരെ നിലനിർത്തുന്നത് ബിസിനസിന്റെ ലാഭക്ഷമത വർദ്ധിപ്പിക്കാൻ സഹായിക്കും. നിലവിലുള്ള ഉപഭോക്താക്കളെ സംതൃപ്തരായി വെച്ചാൽ ബിസിനസ് വളർച്ച എളുപ്പമാകും. ഈ കാര്യം നിങ്ങളുടെ ബിസിനസിൽ ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Retaining existing customers can significantly boost your overall business profitability. Keeping them happy is often more cost-effective than finding new ones. How do you handle customer retention?',
 cap_mg='Customer retention romba mukhyamanu. Ullakustamarkkalude viswasam samparthikkunnathu labham koottum.')
