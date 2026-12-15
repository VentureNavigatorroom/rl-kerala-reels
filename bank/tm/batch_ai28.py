# tm: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd156', 'd2c_brand', 'B', 'office', 'ബ്രാൻഡ് പേര്\nജേണലിൽ വന്നാൽ\nകാര്യം കഴിഞ്ഞോ?', [('A', 'wide', 'രാഹുലേ, ട്രേഡ്മാർക്ക് ജേണലിൽ ബ്രാൻഡ് പേര് വന്നാൽ എല്ലാം സേഫ് ആയി എന്ന് കരുതല്ലേ.'), ('V', 'V', 'നേഹ, അതെന്താ? പേര് പബ്ലിഷ് ചെയ്താൽ പിന്നെ ആർക്കും ഒന്നും ചെയ്യാൻ പറ്റില്ലല്ലോ?'), ('A', 'A', 'ഇല്ല, അടുത്ത നാല് മാസം ആർക്ക് വേണമെങ്കിലും ഇതിനെതിരെ ഓപ്പോസിഷൻ ഫയൽ ചെയ്യാം.'), ('V', 'wide', 'അപ്പോൾ ജേണൽ പബ്ലിക്കേഷൻ കഴിഞ്ഞുള്ള ആ നാല് മാസം വളരെ നിർണ്ണായകമാണ്.')],
 'ജേണലിൽ വന്നാൽ മാത്രം\nപോര, 4 മാസം കാക്കണം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='നിങ്ങളുടെ ബ്രാൻഡ് പേര് ട്രേഡ്മാർക്ക് ജേണലിൽ വന്നാൽ മാത്രം പോരാ. ആർക്കെങ്കിലും എതിർപ്പുണ്ടെങ്കിൽ അത് അറിയിക്കാൻ നിയമം നാല് മാസം സമയം നൽകുന്നുണ്ട്. ഈ കാലയളവിൽ ആരും ഒബ്ജക്റ്റ് ചെയ്തില്ലെങ്കിൽ മാത്രമേ രജിസ്ട്രേഷൻ പൂർത്തിയാകൂ. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാണോ?',
 cap_en='Getting your brand name in the Trademark Journal is not the final step. There is a 4-month window for anyone to file an opposition. Only after this period can the registration be completed. Are you tracking your journal status?',
 cap_mg='Ningalude brand peru Trademark journalil vannal mathram pora. Adutha 4 maasam aarkku venamenkilum opposition file cheyyam. Athu kazhinjale registration poorthiyaku. Ningalude brand safe aano?')

duo('tmd157', 'copied_brand', 'B', 'metro', 'ഒബ്ജക്ഷൻ മറുപടിക്ക്\n30 ദിവസം\nമാത്രം സമയം', [('A', 'wide', 'കിരണേ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ വന്ന കാര്യം അറിഞ്ഞില്ലേ? ഇനി വെറും അഞ്ച് ദിവസം കൂടിയേ ഉള്ളൂ.'), ('V', 'V', 'അഞ്ജലീ, അയ്യോ! നോട്ടീസ് വന്നിട്ട് അധികം ആയില്ലല്ലോ? അപ്പോഴേക്കും സമയം കഴിഞ്ഞോ?'), ('A', 'A', 'ഒബ്ജക്ഷൻ റിപ്പോർട്ട് വന്ന് 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം, ഇല്ലെങ്കിൽ അപ്ലിക്കേഷൻ പോകും.'), ('V', 'wide', 'ഓഫീസ് മെയിൽ ഐഡി ഇടയ്ക്കിടെ ചെക്ക് ചെയ്യുന്നത് അതുകൊണ്ട് നിർബന്ധമാണ്.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസത്തിനുള്ളിൽ മറുപടി', topics.CTAS['tm'][0], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ നിന്ന് ഒബ്ജക്ഷൻ വന്നാൽ കൃത്യസമയത്ത് മറുപടി നൽകണം. 30 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകിയില്ലെങ്കിൽ നിങ്ങളുടെ അപേക്ഷ തള്ളപ്പെടാൻ സാധ്യതയുണ്ട്. നിങ്ങളുടെ സ്റ്റാറ്റസ് ഇടയ്ക്കിടെ പരിശോധിക്കാറുണ്ടോ?',
 cap_en='You only have 30 days to reply to a trademark objection once it is issued. Failing to respond within this timeline can lead to the abandonment of your application. Do you check your application status regularly?',
 cap_mg='Trademark objection vannal 30 divasathinullil marupadi nalkanam. Athu vaikiyal ningalude application povan sadhyathaundu. Status check cheyyarundo?')

duo('tmd158', 'salon_clinic', 'A', 'rooftop', 'TM ചിഹ്നവും\nR ചിഹ്നവും\nതമ്മിലുള്ള വ്യത്യാസം', [('A', 'wide', 'ശ്യാമേ, ക്ലിനിക്കിന്റെ ബോർഡിൽ ആ വലിയ R ചിഹ്നം വെക്കാൻ ഇപ്പോൾ പറ്റില്ല കേട്ടോ.'), ('V', 'V', 'ആര്യേ, അതെന്താ? നമ്മൾ ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്ത പിറ്റേന്ന് തന്നെ അത് വെച്ചതാണല്ലോ?'), ('A', 'A', 'ഫയൽ ചെയ്താൽ TM എന്ന് മാത്രമേ ഉപയോഗിക്കാവൂ, രജിസ്ട്രേഷൻ സർട്ടിഫിക്കറ്റ് കിട്ടിയാലേ R പറ്റൂ.'), ('V', 'wide', 'രജിസ്ട്രേഷൻ തീരുന്നത് വരെ ആ ചെറിയ സർക്കിളിനുള്ളിലെ R ചിഹ്നം ഉപയോഗിക്കരുത്.')],
 'രജിസ്ട്രേഷൻ കിട്ടും വരെ\nTM മാത്രം ഉപയോഗിക്കുക', topics.CTAS['tm'][1], theme='new',
 cap_ml='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്താലുടൻ TM എന്ന ചിഹ്നം ഉപയോഗിക്കാം. എന്നാൽ രജിസ്ട്രേഷൻ നടപടികൾ പൂർത്തിയായി സർട്ടിഫിക്കറ്റ് ലഭിച്ചാൽ മാത്രമേ R എന്ന ചിഹ്നം ഉപയോഗിക്കാൻ പാടുള്ളൂ. ഈ വ്യത്യാസം ശ്രദ്ധിച്ചിരുന്നോ?',
 cap_en='You can use the TM symbol as soon as you file for a trademark. However, the R symbol can only be used after you receive the official registration certificate. Did you know this difference?',
 cap_mg='Trademark file cheythudal TM ennubayogikkam. Pakshe registration certificate kittiyal mathrame R ennubayogikkan padulloo. Ithu ningalkku ariyamayirunno?')

duo('tmd159', 'food_brand', 'A', 'beach', 'അച്ചാറിനും ജ്യൂസിനും\nഒരേ ട്രേഡ്മാർക്ക്\nപോരെന്നോ?', [('A', 'wide', 'നിഖിലേ, ജ്യൂസിന്റെ ട്രേഡ്മാർക്ക് ഉള്ളത് കൊണ്ട് അച്ചാറും അതേ പേരിൽ ഇറക്കാം എന്ന് കരുതല്ലേ.'), ('V', 'V', 'ദിവ്യേ, പേര് ഒന്നല്ലേ? പിന്നെന്തിനാ വേറെ രജിസ്ട്രേഷൻ എടുക്കുന്നത്?'), ('A', 'A', 'ഓരോ ഉൽപ്പന്നവും വ്യത്യസ്ത ക്ലാസ്സുകളിലാണ് വരുന്നത്, ട്രേഡ് ചെയ്യുന്ന ക്ലാസ്സിൽ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ആകെ 45 ക്ലാസ്സുകൾ ഉണ്ട്, ബിസിനസ്സ് ചെയ്യുന്ന എല്ലാറ്റിലും പ്രൊട്ടക്ഷൻ വേണം.')],
 'ഓരോ ഉൽപ്പന്നത്തിനും\nഅതിന്റെ ക്ലാസ്സിൽ സുരക്ഷ', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് നിയമപ്രകാരം ഉൽപ്പന്നങ്ങളെയും സേവനങ്ങളെയും 45 ക്ലാസ്സുകളായി തിരിച്ചിട്ടുണ്ട്. നിങ്ങൾ ബിസിനസ്സ് ചെയ്യുന്ന എല്ലാ കാറ്റഗറിയിലും ബ്രാൻഡ് പേര് സംരക്ഷിക്കപ്പെടേണ്ടതുണ്ട്. നിങ്ങളുടെ എല്ലാ പ്രൊഡക്റ്റുകളും കവർ ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Trademarks are divided into 45 classes based on products and services. You must file in each class where you trade to ensure full brand protection. Are all your business categories covered?',
 cap_mg='Trademarkil 45 classukal undu. Ningal business cheyyunna ella classilum registration venam. Ningalude brand ella categoryilum safe aano?')
