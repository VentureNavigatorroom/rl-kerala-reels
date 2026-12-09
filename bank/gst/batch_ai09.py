# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd148', 'online_seller', 'B', 'home', 'വീട്ടിലിരുന്ന് ഡ്രസ് വിൽപന.\nGST വേണമെന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, കേരളത്തിന് പുറത്തേക്ക് ഡ്രസ്സ് അയച്ചു തുടങ്ങി. GST എടുക്കേണ്ടേ?'), ('V', 'V', 'സ്നേഹേ, ടേൺഓവർ വളരെ കുറവല്ലേ, അത് നിർബന്ധമാണോ?'), ('A', 'A', 'മറ്റ് സംസ്ഥാനത്തേക്ക് ചരക്ക് അയച്ചാൽ ഒന്നാമത്തെ ഓർഡറിന് തന്നെ GST വേണം.'), ('V', 'wide', 'സംസ്ഥാനത്തിന് പുറത്തേക്ക് കച്ചവടം നടത്തുമ്പോൾ പരിധി ഇല്ലാതെ GST വേണം.')],
 'ഇന്റർസ്റ്റേറ്റ് ചരക്ക് വിൽപനക്ക്\nGST നിർബന്ധമാണ്', topics.CTAS['gst'][1], theme='new',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കുമ്പോൾ ടേൺഓവർ പരിധി ബാധകമല്ല. ആദ്യ വിൽപനയ്ക്ക് തന്നെ GST വേണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='When selling goods across state borders, turnover limits do not apply. GST is required right from the first sale. Comment your questions below.',
 cap_mg='Mattu samsthanangalilekk sadhanangal vilkkumbol turnover paridhi badhakamalla. Adhya vilpanakku thanne GST venam. Ningalude samsayangal comment cheyyu.')

duo('gd150', 'service_pro', 'A', 'library', 'മറ്റ് സംസ്ഥാനത്തേക്ക് സർവീസ്.\n20 ലക്ഷത്തിന് താഴെ GST?', [('A', 'wide', 'അനൂപേ, ബെംഗളൂരുവിലെ കമ്പനിക്ക് വെബ്സൈറ്റ് ഡിസൈൻ ചെയ്തു. GST വേണോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, വർഷത്തെ ആകെ വരുമാനം 20 ലക്ഷത്തിന് മുകളിലാണോ?'), ('A', 'A', 'അല്ല, 15 ലക്ഷമേ ഉള്ളൂ. സേവനങ്ങൾക്ക് 20 ലക്ഷം വരെ ഇളവുണ്ട്.'), ('V', 'wide', 'സേവനങ്ങൾ നൽകുന്നവർക്ക് 20 ലക്ഷം വരെ ഇന്റർസ്റ്റേറ്റ് ഇളവുണ്ട്.')],
 'സേവനങ്ങൾ നൽകുന്നവർക്ക്\n20 ലക്ഷം വരെ ഇളവ്', topics.CTAS['gst'][1], theme='faq',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സേവനം നൽകുന്നവർക്ക് വർഷത്തിൽ 20 ലക്ഷം രൂപ വരെ GST രജിസ്ട്രേഷൻ ഇളവുണ്ട്. നിങ്ങളുടെ സംശയം കമന്റ് ചെയ്യൂ.',
 cap_en='Service providers delivering services across state lines are exempt from GST up to 20 lakh turnover. Comment below with your queries.',
 cap_mg='Mattu samsthanangalilekk service nalkunnavarkku 20 lakh vare GST ilavundu. Ningalude samsayam comment cheyyu.')

duo('gd151', 'nri_business', 'A', 'rooftop', 'ഗൾഫിൽ നിന്ന് നാട്ടിലെ ബിസിനസ്.\nഅപ്രൂവൽ എത്ര ദിവസത്തിനുള്ളിൽ?', [('A', 'wide', 'ശ്യാമേ, നാട്ടിൽ പുതിയ ബിസിനസ് തുടങ്ങാൻ അപേക്ഷ കൊടുത്തു. എന്ന് അപ്രൂവൽ കിട്ടും?'), ('V', 'V', 'ആര്യേ, രേഖകളെല്ലാം കൃത്യമായി കൊടുത്തിട്ടുണ്ടോ?'), ('A', 'A', 'അതെ, കുറഞ്ഞ റിസ്കുള്ള അപേക്ഷകൾക്ക് 3 പ്രവൃത്തിദിവസത്തിനകം സ്വയം അപ്രൂവലാകും.'), ('V', 'wide', 'കൃത്യമായ രേഖകൾ നൽകിയാൽ വേഗത്തിൽ അപ്രൂവൽ ലഭിക്കും.')],
 'കൃത്യമായ അപേക്ഷകൾക്ക്\n3 ദിവസത്തിനുള്ളിൽ അപ്രൂവൽ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='കുറഞ്ഞ റിസ്കുള്ള അപേക്ഷകളിൽ വിവരങ്ങൾ കൃത്യമാണെങ്കിൽ 3 പ്രവൃത്തിദിവസത്തിനുള്ളിൽ ഓട്ടോ അപ്രൂവൽ ലഭിക്കും. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Low-risk GST applications with proper documentation can be auto-approved within 3 working days. Comment GST for details.',
 cap_mg='Kuranja risk ulla GST apekshakal 3 working daysil auto approve aakum. Kooduthal vivarangalkkayi comment cheyyu.')

duo('gd153', 'trader', 'A', 'metro', 'GST നോട്ടീസ് ലഭിച്ചാൽ\nമറുപടിക്ക് എത്ര സമയം?', [('A', 'wide', 'കിരണേ, അപേക്ഷയിൽ വ്യക്തത ചോദിച്ച് നോട്ടീസ് വന്നു. ഇനി എന്താണ് വഴി?'), ('V', 'V', 'അഞ്ജലീ, ഫോം GST REG-03 നോട്ടീസിനാണോ മറുപടി കൊടുക്കേണ്ടത്?'), ('A', 'A', 'അതെ, ഫോം GST REG-04 വഴി 7 പ്രവൃത്തിദിവസത്തിനകം മറുപടി നൽകണം.'), ('V', 'wide', 'നോട്ടീസുകൾക്ക് കൃത്യസമയത്ത് മറുപടി നൽകാൻ ശ്രദ്ധിക്കുക.')],
 'നോട്ടീസിന് 7 ദിവസത്തിനകം\nമറുപടി നൽകണം', topics.CTAS['gst'][0], theme='new',
 cap_ml='അപേക്ഷയിൽ ചോദ്യങ്ങൾ വന്ന് REG-03 നോട്ടീസ് ലഭിച്ചാൽ 7 പ്രവൃത്തിദിവസത്തിനകം REG-04 വഴി മറുപടി നൽകണം. കൂടുതൽ വിവരങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='If you get a GST query notice in Form REG-03, reply via Form REG-04 within 7 working days. Comment below for more information.',
 cap_mg='Applicationil REG-03 notice kittiyal 7 working daysil REG-04 vazhi marupadi nalkanam. Kooduthal vivarangalkkayi comment cheyyu.')

duo('gt154', 'trader', 'B', 'beach', '3 കാര്യങ്ങൾ:\nകച്ചവടക്കാർ അറിയേണ്ട GST റൂൾസ്', [('A', 'wide', 'നിഖിലേ, സാധനങ്ങൾ വിൽക്കുന്നവർക്ക് എപ്പോഴാണ് GST നിർബന്ധമാകുന്നത്?'), ('V', 'V', 'ദിവ്യേ, വർഷത്തെ ടേൺഓവർ 40 ലക്ഷം കഴിയുമ്പോൾ എടുക്കണം.'), ('A', 'A', 'മറ്റ് സംസ്ഥാനത്തേക്ക് വിൽക്കുമ്പോൾ തുക നോക്കാതെ വേണം.'), ('V', 'wide', 'ശരിയായ വിവരങ്ങൾ അറിഞ്ഞ് ബിസിനസ് സുരക്ഷിതമാക്കൂ.')],
 'നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കി\nബിസിനസ് ചെയ്യാം', topics.CTAS['gst'][1], theme='tip',
 cap_ml='ചരക്ക് കച്ചവടക്കാർക്കുള്ള പ്രധാന നിർദ്ദേശങ്ങൾ അറിയുക. സമയബന്ധിതമായി കാര്യങ്ങൾ പൂർത്തിയാക്കൂ. കൂടുതൽ സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='Essential GST guidelines for goods traders in Kerala. Stay compliant and avoid unnecessary penalties. Comment LIMIT to know more.',
 cap_mg='Charakku kachavadakkarkkulla pradhana GST nirdhesangal ariyu. Kooduthal vivarangalkkayi LIMIT enn comment cheyyu.')
