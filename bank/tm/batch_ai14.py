# tm: written by a free AI (openrouter / meta/muse-ember-1.1:free) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk


duo('tmd080', 'app_founder', 'A', 'office', 'ഫയൽ ചെയ്തു. ലേബലിൽ R വച്ചോ?', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ലോഞ്ച് കഴിഞ്ഞു, ലേബലിൽ ആർ ചിഹ്നം വച്ചു. കുഴപ്പമില്ലല്ലോ?'), ('V', 'V', 'നേഹ, ഫയൽ ചെയ്താൽ ടി എം മാത്രം. ആർ രജിസ്റ്റർ ചെയ്ത ശേഷം മാത്രം.'), ('A', 'A', 'ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ശേഷം ടി എം ചിഹ്നം ഉപയോഗിക്കാം, ആർ അല്ല.'), ('V', 'wide', 'ഫയൽ ചെയ്താൽ ടി എം, രജിസ്ട്രേഷൻ കഴിഞ്ഞാലേ ആർ.')],
 'ഫയൽ ചെയ്താൽ ടി എം\nരജിസ്ട്രേഷനേ ആർ', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത ഉടനെ പലരും ലേബലിൽ ആർ ചിഹ്നം വയ്ക്കുന്നു. ഫയൽ ചെയ്ത ശേഷം ഉപയോഗിക്കേണ്ടത് ടി എം ചിഹ്നമാണ്. നിങ്ങൾ ഫയൽ ചെയ്ത ഉടനെ ആർ ചിഹ്നം വച്ചിട്ടുണ്ടോ?',
 cap_en='Many people put the R symbol on labels right after filing a trademark. After filing, the symbol to use is TM. Did you put the R symbol immediately after filing?',
 cap_mg='Trademark file cheytha udane palarum labelil R chihnam vaykkunnu. File cheytha shesham upayogikkendathu TM chihnam aanu. Ningal file cheytha udane R chihnam vachittundo?')

duo('tmd081', 'food_brand', 'B', 'home', '30 ദിവസം. ഒബ്ജക്ഷൻ മറുപടി താമസിച്ചാൽ?', [('A', 'wide', 'അരുണേ, എന്റെ ഫുഡ് ബ്രാൻഡിന് ഒബ്ജക്ഷൻ വന്നു, മെയിൽ നാളെ നോക്കിയാൽ മതിയോ?'), ('V', 'V', 'സ്നേഹേ, ഒബ്ജക്ഷന് മറുപടി നൽകാൻ 30 ദിവസം മാത്രം ഉള്ളൂ.'), ('A', 'A', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ നിന്ന് ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'wide', 'ഒബ്ജക്ഷൻ വന്നാൽ കലണ്ടറിൽ തീയതി ഇടൂ.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസം കലണ്ടറിൽ', topics.CTAS['tm'][0], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ മറുപടി നൽകാൻ 30 ദിവസം മാത്രമാണുള്ളത്. മെയിൽ വൈകി കണ്ടാൽ ആ തീയതി നഷ്ടമാകാം. നിങ്ങളുടെ ബ്രാൻഡിന് ഒബ്ജക്ഷൻ വന്നാൽ ആ തീയതി ആദ്യം കുറിച്ചുവയ്ക്കുമോ?',
 cap_en='A trademark objection has to be replied to within 30 days. If the mail is seen late, that date can be missed. Will you mark that date first if your brand gets an objection?',
 cap_mg='Trademark objection vannal marupadi nalkan 30 divasam mathram aanullathu. Mail vaiki kandhal aa theeyathi nashtam akum. Ningalude brandinu objection vannal aa theeyathi adhyam kurichuvaykkumo?')

duo('tmd082', 'salon_clinic', 'A', 'hospital', 'ജേണലിൽ വന്നു. 4 മാസം ഉണ്ടല്ലോ?', [('A', 'wide', 'ജോസഫേ, എന്റെ ക്ലിനിക്കിന്റെ പേര് ജേണലിൽ വന്നു, ഇനി സേഫ് ആയി എന്നല്ലേ?'), ('V', 'V', 'ലക്ഷ്മീ, അല്ല, ജേണലിൽ വന്ന ശേഷം 4 മാസത്തിനകം എതിർപ്പ് വരാം.'), ('A', 'A', 'ജേണൽ പ്രസിദ്ധീകരിച്ച ശേഷം 4 മാസത്തിനകം ആർക്കും ഓപ്പോസിഷൻ നൽകാം.'), ('V', 'wide', 'ജേണലിൽ വന്നാൽ കലണ്ടർ തുടങ്ങൂ.')],
 'ജേണലിൽ വന്നാൽ\n4 മാസം ഓപ്പോസിഷൻ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പേര് വന്നാൽ ഉടനെ സേഫ് ആകില്ല. ജേണൽ പ്രസിദ്ധീകരിച്ച ശേഷം 4 മാസത്തിനകം ഓപ്പോസിഷൻ വരാം. നിങ്ങൾ ജേണലിൽ പേര് വന്ന ഉടനെ സേഫ് ആയി എന്ന് കരുതിയിട്ടുണ്ടോ?',
 cap_en='A name appearing in the trademark journal does not mean immediate safety. An opposition can come within 4 months of journal publication. Did you think journal publication meant you were safe right away?',
 cap_mg='Trademark journalil peru vannal udane safe akilla. Journal prasidhikaricha shesham 4 masathinakam opposition varum. Ningal journalil peru vannu udane safe ayi ennu karuthiyittundo?')

duo('tmd083', 'd2c_brand', 'A', 'office', '10 വർഷം കഴിഞ്ഞാൽ ബ്രാൻഡ് പോകുമോ?', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്ക് 10 വർഷം കഴിഞ്ഞാൽ തീരുമോ, വീണ്ടും പുതിയത് വേണോ?'), ('V', 'V', 'നേഹ, 10 വർഷം കഴിഞ്ഞാലും പുതുക്കാം, അതാണ് വാലിഡിറ്റി.'), ('A', 'A', 'ട്രേഡ്മാർക്ക് 10 വർഷം വാലിഡ് ആണ്, പുതുക്കി നിലനിർത്താം.'), ('V', 'wide', '10 വർഷം കഴിഞ്ഞാൽ പുതുക്കൽ മറക്കരുത്.')],
 '10 വർഷം വാലിഡ്\nപുതുക്കൽ ഓർമ്മിക്കൂ', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് 10 വർഷം വാലിഡ് ആണ്, കാലാവധി കഴിഞ്ഞാൽ പുതുക്കാം. പുതുക്കൽ മറന്നാൽ ബ്രാൻഡ് സംരക്ഷണം നഷ്ടമാകാം. നിങ്ങൾ 10 വർഷത്തിന് ശേഷമുള്ള പുതുക്കൽ ഓർമ്മിച്ചുവയ്ക്കുമോ?',
 cap_en='A trademark is valid for 10 years and can be renewed after expiry. Forgetting renewal can lose brand protection. Will you remember the renewal after 10 years?',
 cap_mg='Trademark 10 varsham valid aanu, kalavadhi kazhinjal puthukkam. Puthukkal marannal brand samrakshanam nashtam akum. Ningal 10 varshathinu sheshamulla puthukkal ormmichuvaykkumo?')

duo('tmd084', 'food_brand', 'A', 'beach', 'ഗൾഫിലെ സഹോദരന് ഈ പേര് അയച്ചു കൊടൂ', [('A', 'wide', 'നിഖിലേ, നാട്ടിൽ ഷോപ്പ് തുടങ്ങുന്ന എന്റെ അനിയന് ബ്രാൻഡ് പേര് വേണം, എന്താണ് തെറ്റ്?'), ('V', 'V', 'ദിവ്യേ, അവൻ കമ്പനി പേരുമായി ട്രേഡ്മാർക്ക് നിർത്തിയാൽ പേര് പോകും.'), ('A', 'A', 'കമ്പനി നാമം അംഗീകാരം ബ്രാൻഡിനെ സംരക്ഷിക്കില്ല, ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടൂ.')],
 'ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഇത് അയച്ചു കൊടൂ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='നാട്ടിൽ ഷോപ്പ് തുടങ്ങുന്ന സുഹൃത്തിന് കമ്പനി പേര് കിട്ടിയാൽ ബ്രാൻഡ് സേഫ് ആയി എന്ന് തെറ്റിദ്ധരിക്കാം. ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യാത്ത പേര് നേരത്തെ ഉപയോഗിച്ച ആൾക്ക് നഷ്ടമാകാം. ഷോപ്പ് തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='A friend starting a shop in Kerala may think company name approval makes the brand safe. A name without a trademark filing can be lost to an earlier user. Send this to your friend who is starting a shop.',
 cap_mg='Nattil shop thudanguna suhruthinu company peru kittiyal brand safe ayi ennu thettidhharikkum. Trademark file cheyyatha peru nerathe upayogicha aalkku nashtam akum. Shop thudanguna ningalude suhruthinu ithu ayachu kodukku.')


