# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd032', 'd2c_brand', 'B', 'office', 'ലോഗോ മാറ്റി പിറ്റേന്ന് കേസ് വന്നു', [('A', 'wide', 'രാഹുലേ, കമ്പനി പേര് കിട്ടിയല്ലോ, ബ്രാൻഡും സുരക്ഷിതമല്ലേ?'), ('V', 'V', 'നേഹ, ഇല്ല, കമ്പനി രജിസ്ട്രേഷനും ട്രേഡ്മാർക്കും രണ്ടാണ്.'), ('A', 'A', 'അപ്പൊ ഞങ്ങളുടെ തുണി ബ്രാൻഡിന് ട്രേഡ്മാർക്ക് വേറെ വേണമല്ലേ?'), ('V', 'wide', 'അതെ, ട്രേഡ്മാർക്ക് റജിസ്ട്രിയിൽ ഫയൽ ചെയ്താൽ മാത്രമേ TM ചിഹ്നം ഇടാൻ പറ്റു.')],
 'കമ്പനി പേര് പോര\nട്രേഡ്മാർക്ക് വേറെ വേണം', topics.CTAS['tm'][0], theme='crm',
 cap_ml='കമ്പനി രജിസ്ട്രേഷൻ എടുത്താൽ ബ്രാൻഡ് പേര് സുരക്ഷിതമാകില്ല. ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ വേറെ തന്നെ ഫയൽ ചെയ്യണം. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാണോ?',
 cap_en='Company registration does not protect your brand name. Trademark must be filed separately with the Trade Marks Registry. Is your brand protected?',
 cap_mg='Company registration eduthal brand peru safe aakilla. Trademark vere file cheyyanam. Ningalude brand safe aano?')

duo('tmd034', 'salon_clinic', 'B', 'hospital', 'ഒബ്ജക്ഷൻ മെയിൽ വന്ന് 30 ദിവസം', [('A', 'wide', 'ജോസഫേ, സ്കിൻ ക്ലിനിക്കിന്റെ ട്രേഡ്മാർക്കിന് എന്തോ തടസ്സം വന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം മറുപടി നൽകണം.'), ('A', 'A', 'വൈകിയാൽ അപേക്ഷ റദ്ദാകുമോ?'), ('V', 'wide', 'അതെ, സമയം തെറ്റിയാൽ അപേക്ഷ ഉപേക്ഷിച്ചതായി കണക്കാക്കും.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസത്തിനുള്ളിൽ മറുപടി', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം കൃത്യമായ മറുപടി നൽകണം. സമയം വൈകിയാൽ ഫയൽ റദ്ദാകും. നിങ്ങളുടെ ഒബ്ജക്ഷൻ മറുപടി നൽകിയോ?',
 cap_en='If a trademark objection is raised, a reply must be submitted within 30 days. Delays can reject the application. Have you filed your reply?',
 cap_mg='Objection vanal 30 daysil reply kodukkanam. Ningalude reply file chethithundo?')

duo('tmd035', 'copied_brand', 'A', 'metro', 'ഒരു ട്രേഡ്മാർക്ക് 10 വർഷമോ?', [('A', 'wide', 'കിരണേ, ട്രേഡ്മാർക്ക് ഒരു തവണ എടുത്താൽ ജീവിതകാലം മുഴുവൻ നിൽക്കുമോ?'), ('V', 'V', 'അഞ്ജലീ, ഇല്ല, പത്ത് വർഷമാണ് ഒരു ട്രേഡ്മാർക്കിന്റെ കാലാവധി.'), ('A', 'A', 'അതിനുശേഷം പേര് നഷ്ടപ്പെടുമോ?'), ('V', 'wide', 'ഇല്ല, പത്ത് വർഷം കഴിയുമ്പോൾ പുതുക്കി നൽകിയാൽ മതി.')],
 '10 വർഷമാണ് കാലാവധി\nകൃത്യമായി പുതുക്കുക', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്കിന്റെ കാലാവധി 10 വർഷമാണ്. അതിനുശേഷം പുതുക്കി നൽകിയാൽ ബ്രാൻഡ് പേര് നിലനിൽക്കും. ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='A trademark is valid for 10 years and can be renewed indefinitely. Send this to a friend who is starting a new business.',
 cap_mg='Trademark 10 kollam valid aanu. Kazhinjaal renew cheyyam. Business thudangunna koottukarukarkku ithu ayachu kodukku.')
