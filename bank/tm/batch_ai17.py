# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd095', 'food_brand', 'A', 'office', 'കമ്പനി പേര് കിട്ടി.\nബ്രാൻഡ് സേഫ് അല്ലേ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി പേര് കിട്ടിയത്കൊണ്ട് മാത്രം ബ്രാൻഡ് സേഫ് ആകില്ല.'), ('V', 'V', 'നേഹ, പിന്നെ എന്താണ് ചെയ്യേണ്ടത്?'), ('A', 'A', 'ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ പേര് ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'അപ്പോഴേ ഔദ്യോഗികമായി സംരക്ഷണം കിട്ടു.')],
 'പേര് കിട്ടിയാൽ പോരാ\nട്രേഡ്മാർക്ക് വേണം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='കമ്പനിയുടെ പേര് കിട്ടിയതുകൊണ്ട് മാത്രം നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാകില്ല. ഔദ്യോഗിക സംരക്ഷണത്തിനായി ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യേണ്ടതുണ്ട്. നിങ്ങളുടെ ബ്രാൻഡ് പേര് സുരക്ഷിതമാണോ?',
 cap_en='Getting a company name approval does not protect your brand. You need to file for a trademark for proper protection. Is your brand name secure?',
 cap_mg='Kompaniyude peru kittiyathukondu mathram ningalude brand surakshithamakilla. Oudyogika samrakshanathinu trademark file cheyyendathundu. Ningalude brand peru surakshithamano?')

duo('tmd096', 'app_founder', 'A', 'rooftop', 'ഒബ്ജക്ഷൻ വന്നാൽ\nഎത്ര ദിവസത്തിനകം മറുപടി?', [('A', 'wide', 'ശ്യാമേ, ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ മെയിൽ വന്നു. ഇനി എന്ത് ചെയ്യും?'), ('V', 'V', 'ആര്യേ, പെട്ടെന്ന് നോക്കൂട്ടോ.'), ('A', 'A', 'ഒബ്ജക്ഷൻ വന്നു കഴിഞ്ഞാൽ മുപ്പത് ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'wide', 'സമയം കളയാതെ കൃത്യസമയത്ത് മറുപടി കൊടുക്കുക.')],
 'മുപ്പത് ദിവസമാണ്\nഒബ്ജക്ഷൻ മറുപടി സമയം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് ഒബ്ജക്ഷൻ ലഭിച്ചാൽ കൃത്യമായ സമയപരിധിക്കുള്ളിൽ മറുപടി നൽകേണ്ടതുണ്ട്. അല്ലാത്തപക്ഷം നടപടികൾ തടസ്സപ്പെടാം. ഒബ്ജക്ഷൻ മെയിൽ പരിശോധിക്കാറുണ്ടോ?',
 cap_en='If you receive a trademark objection, you must reply within the specified timeline. Do you regularly check your trademark notices?',
 cap_mg='Trademark objection labhichal kruthyamaya samayaparidhikkullil marupadi nalkendathundu. Allathapaksham nadapadikal thadassappedam. Objection mail parishodhikkarundo?')

duo('tmd097', 'copied_brand', 'B', 'metro', 'ജേണൽ പബ്ലിക്കേഷൻ വന്നാൽ\nഎത്ര നാൾ ശ്രദ്ധിക്കണം?', [('A', 'wide', 'കിരണേ, നമ്മുടെ ബ്രാൻഡ് പേര് ട്രേഡ്മാർക്ക് ജേണലിൽ വന്നു.'), ('V', 'V', 'അഞ്ജലീ, ഇനി കുഴപ്പമില്ലല്ലോ?'), ('A', 'A', 'ജേണലിൽ വന്ന തീയതി മുതൽ നാല് മാസമാണ് എതിർപ്പ് പ്രകടിപ്പിക്കാൻ സമയം.'), ('V', 'wide', 'ആ സമയം വരെ പ്രത്യേകം ശ്രദ്ധിക്കണം.')],
 'നാല് മാസം വരെ\nഎതിർപ്പുകൾ വരാം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ജേണലിൽ പ്രസിദ്ധീകരിച്ച തീയതി മുതൽ നാല് മാസത്തേക്ക് എതിർപ്പുകൾ വരാൻ സാധ്യതയുണ്ട്. ഈ സമയത്ത് ജേണൽ നിരീക്ഷിക്കുന്നത് വളരെ പ്രധാനമാണ്.',
 cap_en='Once a trademark is published in the journal, there is a four-month window for opposition. Keep an eye on journal publications.',
 cap_mg='Trademark journalil prasiddhീകരിച്ച theeyathi mutal nalu masathekku ethirppukal varan sadhyathayundu. Ee samayathu journal nirikshikkunathu valara pradhanamanu.')

duo('tmd098', 'food_brand', 'B', 'hospital', 'ട്രേഡ്മാർക്ക് സർട്ടിഫിക്കറ്റിന്\nഎത്ര കാലം കാലാവധി?', [('A', 'wide', 'ജോസഫേ, ട്രേഡ്മാർക്ക് കിട്ടി കഴിഞ്ഞാൽ പിന്നെ എന്നും അത് നമ്മുടെതാണോ?'), ('V', 'V', 'ലക്ഷ്മീ, അല്ല, കാലാവധി കഴിഞ്ഞാൽ പുതുക്കണം.'), ('A', 'A', 'പത്ത് വർഷമാണ് ട്രേഡ്മാർക്കിന്റെ ഔദ്യോഗിക കാലാവധി.'), ('V', 'wide', 'അതിന് ശേഷം കൃത്യമായി പുതുക്കി എടുക്കണം.')],
 'പത്ത് വർഷം കൂടുമ്പോൾ\nട്രേഡ്മാർക്ക് പുതുക്കണം', topics.CTAS['tm'][1], theme='faq',
 cap_ml='ട്രേഡ്മാർക്ക് രജിസ്ട്രേഷന് പത്ത് വർഷത്തെ കാലാവധിയാണ് ഉള്ളത്. ആ കാലാവധി കഴിയുമ്പോൾ അത് കൃത്യമായി പുതുക്കേണ്ടതുണ്ട്. നിങ്ങളുടെ ബ്രാൻഡ് രജിസ്ട്രേഷൻ കാലാവധി എപ്പോഴാണ്?',
 cap_en='A trademark registration is valid for 10 years and must be renewed periodically. When does your brand registration expire?',
 cap_mg='Trademark registrationu pathu varshathe kalavadhiyanu ullathu. Aa kalavadhi kazhiyumbol athu kruthyamayi puthukkendathundu. Ningalude brand registration kalavadhi eppozhanu?')

duo('tmt099', 'd2c_brand', 'B', 'office', '3 കാര്യം:\nട്രേഡ്മാർക്ക് അറിയാൻ', [('A', 'wide', 'രാഹുലേ, ബ്രാൻഡ് തുടങ്ങുമ്പോൾ ട്രേഡ്മാർക്ക് ചെയ്യുമ്പോൾ പ്രധാനമായും മൂന്ന് കാര്യം അറിയണം.'), ('V', 'V', 'നേഹ, പറയൂ, എന്തൊക്കെയാണ്?'), ('A', 'A', 'ഫയൽ ചെയ്താൽ ടിഎം ഇടാം, രജിസ്ട്രേഷന് ശേഷം ആർ ഇടാം, പത്ത് വർഷം കൂടുമ്പോൾ പുതുക്കണം.'), ('V', 'wide', 'ഈ അടിസ്ഥാന കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുക.')],
 'ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ\nഈ മൂന്ന് കാര്യം ഓർക്കുക', topics.CTAS['tm'][1], theme='tip',
 cap_ml='പുതിയൊരു ബ്രാൻഡ് തുടങ്ങുമ്പോൾ ട്രേഡ്മാർക്കുമായി ബന്ധപ്പെട്ട ഈ മൂന്ന് കാര്യങ്ങൾ അറിഞ്ഞിരിക്കുന്നത് വളരെ ഉപകാരപ്പെടും. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep these three essential trademark rules in mind when building your brand. Send this reel to a friend who is starting a business.',
 cap_mg='Puthiyoru brand thudangumbol trademarkumayi banthappetta ee moonu karyangal arinjirikkunathu valara upakarappedum. Ee vivaram ningalude business suhruthukalkku ayachu kodukku.')

