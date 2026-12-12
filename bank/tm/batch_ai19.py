# tm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd108', 'salon_clinic', 'A', 'office', 'ബ്രാൻഡ് ഫയൽ ചെയ്തു. \nജേണലിൽ എതിർപ്പ് വന്നാൽ?', [('A', 'wide', 'രാഹുലേ, ട്രേഡ് മാർക്ക് ജേണലിൽ പബ്ലിഷ് ചെയ്തു, ഇനി പേടിക്കാനില്ലല്ലോ?'), ('V', 'V', 'നേഹ, അല്ല, ഇനി നാല് മാസം ആർക്കും എതിർപ്പറിയിക്കാൻ സമയമുണ്ട്.'), ('A', 'A', 'അതിനെയാണ് ഓപ്പോസിഷൻ എന്ന് പറയുന്നത്, അത് വന്നാൽ മറുപടി നൽകണം.'), ('V', 'wide', 'ജേണലിൽ വന്നാലും നാല് മാസം ജാഗ്രത വേണമെന്ന് ചുരുക്കം.')],
 'ജേണലിൽ വന്നാൽ \nനാല് മാസം കാത്തിരിക്കണം', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ് മാർക്ക് ജേണലിൽ പബ്ലിഷ് ചെയ്താലും 4 മാസത്തേക്ക് ആർക്കും എതിർപ്പ് (Opposition) അറിയിക്കാം. ഈ സമയം കഴിഞ്ഞാൽ മാത്രമേ രജിസ്ട്രേഷൻ പൂർത്തിയാകൂ. നിങ്ങളുടെ ആപ്ലിക്കേഷൻ സ്റ്റാറ്റസ് ഇടയ്ക്കിടെ പരിശോധിക്കാറുണ്ടോ?',
 cap_en='Even after journal publication, there is a 4-month window for anyone to file an opposition. Only after this period can the registration be finalized. Are you tracking your application status?',
 cap_mg='Journal-il publish cheythalum 4 maasam opposition vahan samayamundu. Athu kazhinjale registration poorthiyakkoo. Ningalude trademark status check cheyyaarundo?')

duo('tmd110', 'd2c_brand', 'B', 'beach', 'ബ്രാൻഡ് പേര് ഉണ്ടല്ലോ. \nഎല്ലാത്തിനും അത് മതിയോ?', [('A', 'wide', 'നിഖിലേ, ഞാൻ ഡ്രസ്സിന് വേണ്ടി എടുത്ത പേരിൽ സോപ്പും ഇറക്കാൻ പോവുകയാണ്.'), ('V', 'V', 'ദിവ്യേ, അത് പറ്റില്ല, നിങ്ങൾ ട്രേഡ് മാർക്ക് എടുത്ത ക്ലാസ്സിൽ മാത്രമേ സംരക്ഷണം ഉള്ളൂ.'), ('A', 'A', 'നാൽപ്പത്തിയഞ്ച് ക്ലാസ്സുകൾ ഉണ്ട്, നിങ്ങൾ കച്ചവടം ചെയ്യുന്ന ക്ലാസ്സിൽ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'പുതിയ പ്രോഡക്റ്റ് ഇറക്കുമ്പോൾ ആ ക്ലാസ്സിലും ഫയൽ ചെയ്യേണ്ടി വരും.')],
 'ബിസിനസ് ക്ലാസ്സ് മാറി \nബ്രാൻഡും മാറണം', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ് മാർക്ക് 45 ക്ലാസ്സുകളിലായാണ് ഉള്ളത്. നിങ്ങൾ ഏത് വിഭാഗത്തിലാണോ കച്ചവടം ചെയ്യുന്നത് ആ ക്ലാസ്സിൽ തന്നെ രജിസ്റ്റർ ചെയ്യണം. ഒരു ക്ലാസ്സിലെ രജിസ്ട്രേഷൻ മറ്റൊരു വിഭാഗത്തിന് ബാധകമല്ല. നിങ്ങളുടെ ബിസിനസ് ഏത് ക്ലാസ്സിലാണെന്ന് അറിയാമോ?',
 cap_en="Trademarks are divided into 45 classes. Protection in one class doesn't cover products in another. Ensure you file in the classes relevant to your trade. Do you know which class your business belongs to?",
 cap_mg='Trademark 45 class-ukalilaayi thirichittundu. Ningal kachavadam cheyyunna class-il thanne file cheyanam. Ningalude business ethu class-ilaanennu ariyamoo?')

duo('tmd111', 'copied_brand', 'A', 'library', 'ബ്രാൻഡ് കൈവിട്ടു പോകും. \nഈ കാര്യം ശ്രദ്ധിച്ചില്ലെങ്കിൽ!', [('A', 'wide', 'അനൂപേ, പത്ത് വർഷം മുമ്പ് എടുത്ത ട്രേഡ് മാർക്ക് ആണ്, ഇപ്പോഴും പേര് സേഫ് ആണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ട്രേഡ് മാർക്ക് കാലാവധി പത്ത് വർഷമാണ്, അത് പുതുക്കിയോ?'), ('A', 'A', 'ഇല്ല, പത്ത് വർഷം കഴിയുമ്പോൾ റിന്യൂവൽ ചെയ്യണം എന്ന് അറിഞ്ഞില്ല.'), ('V', 'wide', 'ഉടനെ റിന്യൂവൽ ചെയ്തില്ലെങ്കിൽ നിങ്ങളുടെ പേര് മറ്റാരെങ്കിലും കൊണ്ടുപോകും.')],
 'ഗൾഫിലുള്ള ആ സുഹൃത്തിന് \nഇതയച്ചു കൊടുക്കൂ', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ട്രേഡ് മാർക്കിന്റെ കാലാവധി 10 വർഷമാണ്. അത് കഴിഞ്ഞാൽ പുതുക്കിയില്ലെങ്കിൽ നിങ്ങളുടെ ബ്രാൻഡ് പേര് നഷ്ടപ്പെടും. സ്വന്തമായി ബിസിനസ് ചെയ്യുന്ന പ്രവാസികൾ ഇതൊന്നും ശ്രദ്ധിക്കാറില്ല. ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന പ്രവാസിയായ ആ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='A trademark is valid for 10 years and must be renewed. Failing to renew means losing ownership of your brand. Send this to a friend in the Gulf who is running or starting a business.',
 cap_mg='Trademark kaalavadhi 10 varsham aanu. Athu kazhinjal renew cheyyanam. Business thudangan aagrahikkunna Gulf-ilulla aa suhruthinu ithu ayachu kodukkoo.')

duo('tmt112', 'app_founder', 'A', 'office', '3 കാര്യം: \nബ്രാൻഡ് തുടങ്ങും മുമ്പ്', [('A', 'wide', 'രാഹുലേ, പുതിയ ആപ്പിന് പേരിടുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നേഹ, ആദ്യം ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ ഈ പേര് ഉണ്ടോ എന്ന് നോക്കണം.'), ('A', 'A', 'പിന്നെ പബ്ലിഷ് ചെയ്ത ജേണലിൽ സമാനമായ പേരുകൾ ഇല്ലെന്ന് ഉറപ്പാക്കണം.'), ('V', 'wide', 'ബിസിനസ് ചെയ്യുന്ന കൃത്യമായ ക്ലാസ്സ് നോക്കി വേണം ഫയൽ ചെയ്യാൻ.')],
 'പേരിടും മുമ്പ് \nഒന്ന് തിരയുക', topics.CTAS['tm'][1], theme='tip',
 cap_ml='പുതിയ ബ്രാൻഡ് പേര് തീരുമാനിക്കുന്നതിന് മുമ്പ് ട്രേഡ് മാർക്ക് സർച്ച് നടത്തുന്നത് പണം ലാഭിക്കാൻ സഹായിക്കും. സമാനമായ പേരുകൾ ഉണ്ടോ എന്ന് പരിശോധിച്ച ശേഷം മാത്രം മുന്നോട്ട് പോവുക. നിങ്ങളുടെ ബ്രാൻഡ് പേര് ഇതുവരെ തിരഞ്ഞു നോക്കിയോ?',
 cap_en='Searching the Trademark Registry before naming your brand can save you from future legal issues. Check for similar names and select the right class before filing. Have you searched for your brand name yet?',
 cap_mg='Puthiya brand peru idum munbe trademark search cheyyunnath nallathaanu. Samanamaaya perukal undo ennu check cheytho? Ningalude brand peru search cheytho?')

desk('tmk005', 'food_brand', 'A', 'ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നു!\nബ്രാൻഡ് പോകുമോ?', [('W', 'wide', 'സത്യം പറ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ ലെറ്റർ വന്നു. ഇനി ബ്രാൻഡ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('W', 'close', 'ഇത് ട്രേഡ് മാർക്ക് രജിസ്ട്രിയുടെ ഓഫീസിൽ നിന്നാണോ വന്നത്?'), ('K', 'panel:docs', 'ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ ഫയൽ ചെയ്യുമ്പോൾ തന്നെ കാര്യങ്ങൾ ശ്രദ്ധിക്കണം.'), ('K', 'panel:tick', 'പ്രശാന്ത് കൃത്യസമയത്ത് ഒബ്ജക്ഷൻ മറുപടി നൽകി മുന്നോട്ട് പോയി.'), ('W', 'think:clock', 'ജേണലിൽ പ്രസിദ്ധീകരിച്ചാൽ പിന്നെ എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('K', 'panel:shield', 'ജേണലിൽ പ്രസിദ്ധീകരിച്ച് നാല് മാസത്തിനകം ആർക്കെങ്കിലും എതിർപ്പ് അറിയിക്കാം.'), ('K', 'panel:certificate', 'പത്ത് വർഷമാണ് ഇതിന്റെ കാലാവധി. അതിനുശേഷം പുതുക്കാം.'), ('W', 'gag:shake', 'ഇതൊക്കെ കൃത്യമായി നോക്കിയില്ലെങ്കിൽ വലിയ പണിയാകുമല്ലോ.'), ('K', 'wide', 'ഭയപ്പെടേണ്ട, നിയമങ്ങൾ കൃത്യമായി പാലിച്ചാൽ ട്രേഡ്മാർക്ക് സ്വന്തമാക്കാം.')],
 'ഒബ്ജക്ഷൻ മറുപടിക്ക്\nമുപ്പത് ദിവസമുണ്ട്', topics.CTAS['tm'][1], example='പ്രശാന്ത്', theme='faq', opener='notice',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ എന്ത് ചെയ്യണം? സമയപരിധിയും നിയമങ്ങളും അറിയാം.',
 cap_en='Got a trademark objection? Know the deadlines and steps to reply on time.',
 cap_mg='നിങ്ങൾ ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തിട്ടുണ്ടോ?')

