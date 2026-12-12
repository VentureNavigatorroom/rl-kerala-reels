# tm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('tmd100', 'copied_brand', 'B', 'gym', 'നോട്ടീസ് വന്ന്\nഒരു മാസമായി', [('A', 'wide', 'ജസ്റ്റിനേ, രജിസ്ട്രിയിൽ നിന്ന് ഒബ്ജക്ഷൻ ലെറ്റർ വന്നിട്ട് കുറെ ദിവസമായി.'), ('V', 'V', 'റിയാ, മറുപടി കൊടുക്കാൻ ഇനിയും സമയം ഉണ്ടോ?'), ('A', 'A', 'ഒബ്ജക്ഷൻ ലെറ്റർ കിട്ടി 30 ദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'wide', 'സമയം തെറ്റിയാൽ അപേക്ഷ ഉപേക്ഷിക്കപ്പെട്ടതായി കണക്കാക്കും.')],
 'ഒബ്ജക്ഷൻ വന്നാൽ\n30 ദിവസം മാത്രം', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് അപേക്ഷയിൽ ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം കൃത്യമായ മറുപടി നൽകണം. സമയം വൈകിയാൽ അപേക്ഷ തള്ളിപ്പോകാൻ സാധ്യതയുണ്ട്. ഒബ്ജക്ഷൻ മറുപടി നൽകിയോ?',
 cap_en='If an objection is raised for your trademark application, a reply must be submitted within 30 days. Delaying it can lead to abandonment of the application. Have you replied to your trademark objection?',
 cap_mg='Trademark apekshayil objection vannaal 30 divasathinakom marupadi nalkanam. Samayam vaikiyal apeksha thallippokam. Objection marupadi nalkiyo?')

duo('tmd102', 'salon_clinic', 'A', 'hospital', 'പത്തു കൊല്ലമായി\nനടത്തുന്ന സ്ഥാപനം', [('A', 'wide', 'ജോസഫേ, പത്തു വർഷം മുമ്പ് എടുത്ത ട്രേഡ്മാർക്ക് ഇപ്പോഴും ഉണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, കാലാവധി കഴിഞ്ഞാൽ പേര് പോവുമോ?'), ('A', 'A', 'ട്രേഡ്മാർക്ക് കാലാവധി 10 വർഷമാണ്, പുതുക്കാവുന്നതാണ്.'), ('V', 'wide', 'സമയം കഴിഞ്ഞ് പുതുക്കാൻ മറന്നാൽ ബ്രാൻഡ് സുരക്ഷിതമല്ല.')],
 'ബ്രാൻഡ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['tm'][1], theme='faq',
 cap_ml='രജിസ്റ്റർ ചെയ്ത ട്രേഡ്മാർക്കിന് 10 വർഷത്തെ കാലാവധിയുണ്ട്. കാലാവധി കഴിയുമ്പോൾ സമയബന്ധിതമായി പുതുക്കിയാൽ ബ്രാൻഡ് സംരക്ഷണം തുടരും. പുതിയ ബ്രാൻഡ് തുടങ്ങുന്ന കൂട്ടുകാരന് ഇത് അയച്ചുകൊടുക്കൂ.',
 cap_en='A registered trademark is valid for 10 years and can be renewed indefinitely. Timely renewal ensures continuous protection for your business. Send this to a friend starting a brand.',
 cap_mg='Register cheytha trademarku 10 varshathe kalavadhiyundu. Samayabandhithamayi renew cheythaal brand samrakshanam thudarum. Puthiya brand thudangunna koottukaranu ithu ayakkus.')

duo('tmd103', 'app_founder', 'B', 'rooftop', 'കമ്പനി പേര് കിട്ടി\nബ്രാൻഡ് സുരക്ഷിതമോ?', [('A', 'wide', 'ശ്യാമേ, MCA വഴി കമ്പനി പേര് അനുവദിച്ചു കിട്ടി.'), ('V', 'V', 'ആര്യേ, ഇനി ബ്രാൻഡ് പേരിന് വേറെ രജിസ്ട്രേഷൻ വേണമെന്നുണ്ടോ?'), ('A', 'A', 'കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് ബ്രാൻഡ് പേരിന് സംരക്ഷണം കിട്ടില്ല.'), ('V', 'wide', 'ബ്രാൻഡിന് ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ വേറെ തന്നെ ഫയൽ ചെയ്യണം.')],
 'കമ്പനി പേറല്ല\nട്രേഡ്മാർക്ക് സംരക്ഷണം', topics.CTAS['tm'][0], theme='new',
 cap_ml='MCA വഴി കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം നിങ്ങളുടെ ബ്രാൻഡ് പേരിന് സംരക്ഷണം ലഭിക്കില്ല. ലോഗോയും ബ്രാൻഡ് പേരും സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്ക് തന്നെ ഫയൽ ചെയ്യണം. കമ്പനി പേരും ബ്രാൻഡ് പേരും ഒന്നാണോ?',
 cap_en='Getting company name approval from MCA does not automatically protect your brand name. You must file for a trademark separately with the Trade Marks Registry. Is your brand name trademarked?',
 cap_mg='MCA vazhi company name kittiyathukondu mathram brand name safe aakilla. Logo-um brand name-um samrakshikkan trademark file cheyyanam. Company name-um brand name-um onnano?')

duo('tmd104', 'd2c_brand', 'B', 'metro', 'റെഡിമേഡ് വസ്ത്രത്തിന്\nകിട്ടിയ പേര് ചെരിപ്പിന്?', [('A', 'wide', 'കിരണേ, വസ്ത്രത്തിന്റെ അതേ പേരിൽ ചെരിപ്പ് ഇറക്കാൻ പ്ലാനുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഒരേ ബ്രാൻഡ് പേര് രണ്ടു ബിസിനസിനും ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ആകെ 45 ക്ലാസുകൾ ഉണ്ട്, കച്ചവടം ചെയ്യുന്ന ക്ലാസുകളിൽ ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ചെരിപ്പിന്റെ ക്ലാസിൽ കൂടി ഫയൽ ചെയ്താൽ മാത്രമേ സംരക്ഷണം കിട്ടൂ.')],
 'ചെയ്യുന്ന ബിസിനസിന്റെ\nക്ലാസിൽ ഫയൽ ചെയ്യൂ', topics.CTAS['tm'][1], theme='crm',
 cap_ml='ട്രേഡ്മാർക്ക് ആകെ 45 ക്ലാസുകളിലായാണ് തരംതിരിച്ചിരിക്കുന്നത്. നിങ്ങൾ കച്ചവടം ചെയ്യുന്ന കൃത്യമായ ക്ലാസുകളിൽ അപേക്ഷിച്ചാൽ മാത്രമേ നിയമപരമായ സംരക്ഷണം ലഭിക്കൂ. നിങ്ങളുടെ ക്ലാസ് ഏതാണെന്ന് അറിയാമോ?',
 cap_en='Trademarks are divided into 45 different classes. You must file under the specific classes in which you conduct business to ensure protection. Do you know your trademark class?',
 cap_mg='Trademark aake 45 classukalil aanu tharamthirichittullathu. Ningal kachavadam cheyyunna classukalil apekshichaale samrakshanam kittu. Ningalude class ethaannu ariyamayirunno?')

duo('tmt105', 'food_brand', 'B', 'beach', '3 കാര്യം:\nട്രേഡ്മാർക്ക് ബോധം', [('A', 'wide', 'നിഖിലേ, സ്വന്തം ബ്രാൻഡ് പേര് മറ്റൊരാൾ എടുക്കാതിരിക്കാൻ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ദിവ്യേ, ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('A', 'A', 'ചെയ്യേണ്ട ക്ലാസിൽ ഫയൽ ചെയ്യുക, ടിഎം ചിഹ്നം വെക്കുക.'), ('V', 'wide', 'ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം കൃത്യമായി മറുപടി നൽകുക.')],
 'നിയമം അറിയുക\nബ്രാൻഡ് വളർത്തുക', topics.CTAS['tm'][0], theme='tip',
 cap_ml='ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ കൃത്യമായ ക്ലാസുകളിൽ ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യുക. ഫയൽ ചെയ്ത ശേഷം TM ചിഹ്നം ഉപയോഗിക്കുക, ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം മറുപടി നൽകുക. ഈ വിവരങ്ങൾ ഉപകാരപ്പെട്ടോ?',
 cap_en='Protect your brand by filing under the right classes, using the TM symbol after filing, and replying to objections within 30 days. Was this tip helpful?',
 cap_mg='Brand safe aakkan sarikkulla classil trademark file cheyyuka. File cheytha sesham TM symbol upayogikkuka, objection vannaal 30 divasathinakom marupadi nalkuka. Ee karyangalkku sahayam veno?')

desk('tmk004', 'copied_brand', 'A', 'ഒബ്ജക്ഷൻ ലെറ്റർ വന്നു!\nബ്രാൻഡ് പേര് നഷ്ടപ്പെടുമോ?', [('W', 'wide', 'സത്യം പറ, നോട്ടീസ് കിട്ടിയാൽ ബ്രാൻഡ് പേര് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ സമയത്തിന് മറുപടി കൊടുത്താൽ നീ രക്ഷപ്പെടും.'), ('W', 'close', 'എന്നാൽ ഉദയന് രജിസ്ട്രിയിൽ നിന്ന് കത്ത് വന്നപ്പോൾ എന്ത് ചെയ്തു?'), ('K', 'panel:notice', 'അവൻ ഒബ്ജക്ഷൻ വന്നപ്പോൾ മുപ്പത് ദിവസത്തിനകം വ്യക്തമായ മറുപടി നൽകി.'), ('K', 'panel:calendar', 'ജേണലിൽ വന്നാൽ നാല് മാസത്തിനകം ഓപ്പോസിഷൻ വരാൻ സാധ്യതയുണ്ട്.'), ('W', 'think:docs', 'കമ്പനി പേര് അപ്രൂവ് ആയാൽ ബ്രാൻഡ് സുരക്ഷിതമല്ലേ?'), ('K', 'panel:shield', 'അല്ല. കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡിന് സംരക്ഷണം കിട്ടില്ല.'), ('K', 'panel:approved', 'ട്രേഡ് മാർക്ക് രജിസ്ട്രിയിൽ ഫയൽ ചെയ്താൽ പത്ത് വർഷത്തേക്ക് കാലാവധിയുണ്ട്.'), ('W', 'gag:papers', 'പേപ്പറുകൾ കണ്ട് തല കറങ്ങുന്നു, ഞാൻ വേഗം മറുപടി അയക്കാം!'), ('K', 'react:laugh', 'കൃത്യസമയത്ത് മറുപടി നൽകിയാൽ പേര് സുരക്ഷിതമായിരിക്കും.')],
 'നോട്ടീസ് കണ്ടാൽ പേടിക്കരുത്.\nകൃത്യസമയത്ത് മറുപടി നൽകൂ!', topics.CTAS['tm'][1], example='ഉദയൻ', theme='faq', opener='notice',
 cap_ml='ട്രേഡ് മാർക്ക് ഒബ്ജക്ഷൻ വന്നാൽ 30 ദിവസത്തിനകം മറുപടി നൽകണം. കമ്പനി പേര് അംഗീകരിച്ചു എന്നത് ബ്രാൻഡ് സംരക്ഷണമല്ല. രജിസ്റ്റർ ചെയ്ത ട്രേഡ് മാർക്കിന് 10 വർഷത്തെ കാലാവധിയുണ്ട്. നിങ്ങളുടെ അപേക്ഷയിൽ ഒബ്ജക്ഷൻ ഉണ്ടോ?',
 cap_en='File an objection reply within 30 days of notice. A company name approval does not protect your brand name. Registered trademarks are valid for 10 years and renewable. Have you replied to notices?',
 cap_mg='Trademark objection objection reply time and company name difference ariyamo?')

