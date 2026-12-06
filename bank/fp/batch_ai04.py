# fp: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd032', 'bank_loan', 'A', 'metro', 'ബാങ്ക് മാനേജർ ചോദിച്ചു\nപ്രൊജക്ഷൻ റിപ്പോർട്ട് എവിടെ?', [('A', 'wide', 'കിരണേ, ബാങ്ക് ലോണിന് അപേക്ഷിക്കാൻ ചെന്നപ്പോൾ പ്രൊജക്ഷൻ ചോദിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, വെറുതെ കുറച്ച് കണക്കുകൾ എഴുതി കൊടുത്താൽ പോരെ?'), ('A', 'A', 'പോരാ, ബാങ്കുകൾ മൂന്ന് വർഷത്തെ കണക്കും മാസ ലാഭവും പരിശോധിക്കും.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ ഇല്ലെങ്കിൽ ലോൺ ഫയൽ നിരസിക്കപ്പെടും.')],
 'ബാങ്ക് ലോണിന്\nപ്രൊജക്ഷൻ നിർബന്ധമാണ്', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണുകൾക്ക് അപേക്ഷിക്കുമ്പോൾ മൂന്ന് വർഷത്തെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ റിപ്പോർട്ട് ആവശ്യമാണ്. ക്യാഷ് ഫ്ലോയും ബ്രേക്ക് ഈവനും കൃത്യമായി കണക്കാക്കണം. നിങ്ങളുടെ പ്രൊജക്ഷൻ റിപ്പോർട്ട് തയ്യാറാണോ?',
 cap_en='Banks ask for a 3-year financial projection report for loan applications. Cash flow and break-even must be accurately calculated. Is your projection report ready?',
 cap_mg='Bank loanukalkku apeshikkumpol 3 varshathe financial projection report avasyamannu. Cash flowum break-evenum krithyamayi kanakakkanam. Njangalute projection report tayarano?')

duo('fpd033', 'grant_application', 'A', 'rooftop', 'ഗ്രാന്റ് അപേക്ഷയിൽ\nഇത് എഴുതിയിട്ടുണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ഗ്രാന്റ് പാനലിന് മുന്നിൽ പ്രൊജക്ഷൻ കൊടുത്തപ്പോൾ അവർ ചോദ്യങ്ങൾ ചോദിച്ചു.'), ('V', 'V', 'ആര്യേ, അനുമാനങ്ങളും ചിലവുകളും വ്യക്തമായി കാണിച്ചിരുന്നോ?'), ('A', 'A', 'എഴുതി തയ്യാറാക്കിയ അനുമാനങ്ങളും ബ്രേക്ക് ഈവനും ഗ്രാന്റ് പാനൽ നോക്കും.'), ('V', 'wide', 'കൃത്യമായ പ്രൊജക്ഷൻ ഇല്ലെങ്കിൽ അപേക്ഷ തള്ളപ്പെടാം.')],
 'ഗ്രാന്റ് കിട്ടാൻ\nകൃത്യമായ അനുമാനങ്ങൾ വേണം', topics.CTAS['fp'][0], theme='new',
 cap_ml='ഗ്രാന്റ് അപേക്ഷകളിൽ പ്രൊജക്ഷനൊപ്പം എഴുതി തയ്യാറാക്കിയ അനുമാനങ്ങളും ബ്രേക്ക് ഈവനും ഉണ്ടായിരിക്കണം. വീർപ്പിച്ച കണക്കുകൾ പാനലിന്റെ വിശ്വാസം കളയും. നിങ്ങളുടെ പ്രൊജക്ഷൻ പരിശോധിച്ചോ?',
 cap_en='Grant applications require written assumptions and break-even along with projections. Inflated numbers lose panel trust. Have you checked your projections?',
 cap_mg='Grant apeshakalil projectionoppam ezhuthi tayarakiya anumanangalum break-evenum undayirikkanam. Veerppicha kanakukal panelinte viswasam kalayum. Ningalute projection parisodhicho?')

duo('fpd034', 'pre_revenue', 'A', 'home', 'ബിസിനസ് തുടങ്ങാൻ\nഇറങ്ങുന്ന സുഹൃത്ത് അറിയാൻ', [('A', 'wide', 'അരുണേ, വരുമാനം തുടങ്ങും മുൻപ് എന്തിനാണ് പ്രൊജക്ഷൻ തയ്യാറാക്കുന്നത്?'), ('V', 'V', 'സ്നേഹേ, ബിസിനസ് തുടങ്ങുന്നതിന് മുൻപ് ഭാവി ചിലവുകൾ അറിയണ്ടേ?'), ('A', 'A', 'ജീവനക്കാരുടെ എണ്ണവും ചിലവുകളും മൂന്ന് വർഷത്തേക്ക് കണക്കാക്കണം.'), ('V', 'wide', 'മുൻകൂട്ടി കണക്കാക്കിയാൽ ബിസിനസ് തകരാതെ കൊണ്ടുപോകാം.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന് അയക്കൂ', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ബിസിനസ് ആരംഭിക്കുന്നതിന് മുൻപ് മൂന്ന് വർഷത്തെ പ്രൊജക്ഷൻ തയ്യാറാക്കുന്നത് ഭാവി ചിലവുകൾ മനസ്സിലാക്കാൻ സഹായിക്കും. ശരിയായ പ്രൊജക്ഷൻ ബിസിനസ് തകർച്ച ഒഴിവാക്കും. ബിസിനസ് തുടങ്ങാൻ പ്ലാൻ ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Preparing a 3-year projection before starting a business helps understand future costs. Proper projections prevent business failure. Send this to a friend planning to start a business.',
 cap_mg='Business thudangunnathin munp 3 varshathe projection tayarakkunnath bhavi chilavukal manassilakkan sahayikkum. Sariyaya projection business thakarcha ozhivakkum. Business thudangan plan cheyyunna suhruthin ithu ayachu kodukkoo.')

duo('fpd035', 'early_revenue', 'A', 'library', 'വരുമാനം വന്നു തുടങ്ങി\nഇനി പ്രൊജക്ഷൻ വേണമെന്നുണ്ടോ?', [('A', 'wide', 'അനൂപേ, ബിസിനസിൽ വരുമാനം വന്നു തുടങ്ങി, ഇനി പ്രൊജക്ഷൻ ആവശ്യമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, നിലവിലുള്ള ഡാറ്റ വെച്ച് ഭാവി പ്രൊജക്ഷൻ ഉണ്ടാക്കണ്ടേ?'), ('A', 'A', 'ട്രാക്ഷൻ വെച്ച് കൃത്യമായ പ്രൊജക്ഷൻ ഉണ്ടാക്കിയാൽ കൂടുതൽ വളരാം.'), ('V', 'wide', 'തെറ്റായ അല്ലെങ്കിൽ വീർപ്പിച്ച കണക്കുകൾ വിശ്വാസ്യത കളയും.')],
 'ട്രാക്ഷൻ ഉള്ള\nപ്രൊജക്ഷൻ വിജയം തരും', topics.CTAS['fp'][0], theme='faq',
 cap_ml='വരുമാനം വന്നു തുടങ്ങിയ ശേഷവും പ്രൊജക്ഷൻ വളരെ പ്രധാനമാണ്. യഥാർത്ഥ ട്രാക്ഷൻ വെച്ച് ഭാവി വരുമാനം കണക്കാക്കുന്നത് വളർച്ചയ്ക്ക് സഹായിക്കും. നിങ്ങളുടെ ബിസിനസ് പ്രൊജക്ഷൻ ശരിയാണോ?',
 cap_en='Projections are crucial even after early revenue starts. Forecasting based on real traction helps business growth. Is your business projection accurate?',
 cap_mg='Varumanam vannu thudangiya seshavum projection valare pradhanamanu. Yadhartha traction vechu bhavi varumanam kanakakkunnath valarchaykku sahayikkum. Ningalute business projection sariyano?')

duo('fpt036', 'investor_pitch', 'B', 'gym', '3 കാര്യം:\nപ്രൊജക്ഷൻ ഉണ്ടാക്കുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ഇൻവെസ്റ്റർ കാണാൻ പ്രൊജക്ഷനിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?'), ('V', 'V', 'റിയാ, മൂന്ന് വർഷത്തെ കണക്കുകൾ മാത്രം പോരെ?'), ('A', 'A', 'ആദ്യ വർഷം മാസം തോറും, പിന്നെ ജീവനക്കാരുടെ ചിലവും ബ്രേക്ക് ഈവനും വേണം.'), ('V', 'wide', 'യാഥാർത്ഥ്യത്തോട് അടുത്ത കണക്കുകൾ ഇൻവെസ്റ്റർക്ക് വിശ്വാസം തരും.')],
 'കൃത്യമായ കണക്ക്\nസ്റ്റാർട്ടപ്പ് വിജയം', topics.CTAS['fp'][0], theme='tip',
 cap_ml='പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ: മൂന്ന് വർഷത്തെ കണക്ക്, ജീവനക്കാരുടെ ചിലവുകൾ, ബ്രേക്ക് ഈവൻ കണക്കാക്കൽ. നിങ്ങളുടെ പ്രൊജക്ഷൻ റിപ്പോർട്ട് തയ്യാറാണോ?',
 cap_en='Three things to remember for projections: 3-year data, hiring costs, and break-even analysis. Is your projection report ready?',
 cap_mg='Projection tayarakkumpol sraddhikkenda 3 karyangal: 3 varshathe kanakku, jeevanakkarute chilavukal, break-even kanakakkal. Ningalute projection report tayarano?')

