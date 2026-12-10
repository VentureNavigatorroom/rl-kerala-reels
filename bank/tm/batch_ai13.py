# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd078', 'd2c_brand', 'A', 'home', 'ഫയൽ ചെയ്ത പിറ്റേന്ന് ലേബലിൽ R.', [('A', 'wide', 'അരുണേ, പുതിയ സോപ്പ് പാക്കറ്റിൽ R ചിഹ്നം അടിച്ചു.'), ('V', 'V', 'സ്നേഹേ, അത് രജിസ്റ്റർ ചെയ്ത ശേഷമല്ലേ?'), ('A', 'A', 'ഫയൽ ചെയ്ത ഉടൻ R ഇടാൻ പറ്റില്ല.'), ('V', 'wide', 'റജിസ്ട്രേഷൻ കിട്ടിയാൽ മാത്രമേ R ഇടാവൂ.')],
 'ഫയൽ ചെയ്യുമ്പോൾ TM ചിഹ്നം\nകിട്ടിയാൽ മാത്രമേ R ചിഹ്നം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='അപേക്ഷ നൽകിയ ഉടൻ R ചിഹ്നം ഉപയോഗിക്കുന്നത് തെറ്റാണ്. രജിസ്ട്രേഷൻ പൂർത്തിയാകണം. ഈ നിയമം ശ്രദ്ധിച്ചോ?',
 cap_en='Using the R symbol right after filing is wrong. Registration must be complete. Did you know this rule?',
 cap_mg='Apeksha nalkiya udan R chihnam upayogikkuthu thettaanu. Registration poorthiyaakanam. Ee niyamam shraddhicho?')

desk('tmk003', 'food_brand', 'A', 'ഫയൽ ചെയ്തു.\nപേര് സേഫ് ആണോ?', [('W', 'wide', 'സത്യം പറ, ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത സ്ഥിതിക്ക് പേര് സുരക്ഷിതമായോ?'), ('K', 'react:shock', 'ഇല്ല. ഫയൽ ചെയ്ത് കഴിഞ്ഞ് വരുന്ന നോട്ടീസുകൾ ശ്രദ്ധിക്കണം.'), ('W', 'close', 'അതെന്താ, ഫയൽ ചെയ്താൽ കാര്യം കഴിഞ്ഞില്ലേ?'), ('K', 'panel:notice', 'നേഹ ഫയൽ ചെയ്ത് മിണ്ടാതിരുന്നു. ഒബ്ജക്ഷൻ വന്നത് അറിഞ്ഞില്ല.'), ('K', 'panel:clock', 'മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം എന്ന് അവൾ അറിഞ്ഞത് വൈകിയാണ്.'), ('W', 'think:calendar', 'അപ്പോൾ ഫയൽ ചെയ്ത ശേഷവും കലണ്ടറിൽ തീയതി നോക്കണോ?'), ('K', 'panel:search', 'ഒബ്ജക്ഷൻ വന്നാൽ മുപ്പത് ദിവസത്തിനകം കൃത്യമായ മറുപടി കൊടുക്കണം.'), ('K', 'panel:calendar', 'ജേണലിൽ വന്നാൽ നാല് മാസത്തിനകം മറ്റുള്ളവർക്ക് ഓപ്പോസിഷൻ നൽകാം.'), ('K', 'panel:shield', 'രജിസ്ട്രേഷൻ കിട്ടിയാൽ പത്ത് വർഷത്തേക്ക് കാലാവധിയുണ്ട്, പുതുക്കുകയും ചെയ്യാം.'), ('W', 'gag:papers', 'അയ്യോ, ഫയൽ ചെയ്ത് കഴിഞ്ഞും ഇത്രയും നിരീക്ഷണം വേണമായിരുന്നോ!'), ('K', 'react:laugh', 'സമയപരിധി തെറ്റിക്കാതെ നോക്കിയാൽ ബ്രാൻഡ് പത്ത് കൊല്ലം ഭദ്രം.')],
 'മുപ്പത് ദിവസം മറുപടി സമയം.\nനിരീക്ഷണമാണ് പ്രധാനം.', topics.CTAS['tm'][1], example='നേഹ', theme='faq', opener='notice',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ശേഷവും കൃത്യമായ നിരീക്ഷണം വേണം. ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം മറുപടി നൽകണം. ജേണൽ പ്രസിദ്ധീകരണത്തിന് ശേഷം 4 മാസമാണ് ഓപ്പോസിഷൻ സമയം. ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷൻ 10 വർഷത്തേക്ക് സാധുവാണ്.',
 cap_en='Filing a trademark is just the start. Objection replies must be submitted within 30 days. Opposition period is 4 months after journal publication. Registration is valid for 10 years and renewable. How closely do you track your trademark application?',
 cap_mg='Trademark file cheythaal maathram aayailla. Objection vannaal 30 divasathinakam reply kodukkanam. Journal publication kazhinjal 4 months opposition time und. Ningalude trademark status check cheyyaarundoch?')

