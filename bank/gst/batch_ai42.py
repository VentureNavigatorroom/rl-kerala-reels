# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd316', 'nri_business', 'A', 'home', 'റിട്ടേൺ അടച്ചില്ലെങ്കിൽ GST പോർട്ടൽ\nബ്ലോക്കാകുമോ?', [('A', 'wide', 'അരുണേ, പഴയ റിട്ടേൺ അടയ്ക്കാത്തതുകൊണ്ട് GST പോർട്ടൽ ബ്ലോക്കായി.'), ('V', 'V', 'സ്നേഹേ, മൂന്ന് വർഷം കഴിഞ്ഞതാണോ? ഇനി റിട്ടേൺ ഫയൽ ചെയ്യാൻ പറ്റില്ലേ?'), ('A', 'A', 'സേവനങ്ങളിൽ അൺബാറിംഗ് ഓപ്ഷൻ വഴി ഓഫീസർക്ക് അപേക്ഷ നൽകാം.'), ('V', 'wide', 'പോർട്ടൽ ബ്ലോക്കായാലും വഴി തുറക്കാം, പെട്ടെന്ന് ചെയ്യൂ.')],
 'പഴയ റിട്ടേൺ തടസ്സമായാൽ\nഅൺബാറിംഗ് വഴി അപേക്ഷിക്കൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ജി.എസ്.ടി റിട്ടേൺ വൈകിയാൽ പോർട്ടലിൽ അൺബാറിംഗ് വഴി അപേക്ഷ നൽകാം. ഇത് ഓഫീസറുടെ തീരുമാനത്തിന് വിധേയമാണ്. നിങ്ങളുടെ ബിസിനസിൽ ഇത്തരം പ്രശ്നം നേരിട്ടിട്ടുണ്ടോ?',
 cap_en='GST portal unbarring option helps clear old pending returns. Decision rests with the officer. Have you faced this issue?',
 cap_mg='GST return vaikiyaal portal-il unbarring vazhi apeksha nalkaam. Ithekurichu enthaanu ningalude abhiprayam?')

duo('gd318', 'online_seller', 'A', 'classroom', 'ഓൺലൈൻ കച്ചവടത്തിന് ജി.എസ്.ടി\nനിർബന്ധമാണോ?', [('A', 'wide', 'ആദർശേ, കേരളത്തിനുള്ളിൽ മാത്രം ഓൺലൈനായി സാധനം വിൽക്കുകയാണ്.'), ('V', 'V', 'നിമ്മീ, പാൻ നമ്പർ വെച്ച് പോർട്ടലിൽ രജിസ്റ്റർ ചെയ്തിട്ടുണ്ടോ?'), ('A', 'A', 'അതിർത്തി കടക്കാത്ത ബിസിനസിന് ലിമിറ്റ് വരെ ജി.എസ്.ടി വേണ്ട.'), ('V', 'wide', 'കേരളത്തിൽ മാത്രമാണെങ്കിൽ ലിമിറ്റ് വരെ പേടിക്കേണ്ട.')],
 'സംസ്ഥാനത്തിനുള്ളിലെ\nവിൽപ്പനയ്ക്ക് പരിധി വരെ\nജി.എസ്.ടി വേണ്ട', topics.CTAS['gst'][1], theme='new',
 cap_ml='കേരളത്തിൽ മാത്രം ഓൺലൈൻ കച്ചവടം നടത്തുന്നവർക്ക് ലിമിറ്റ് വരെ ജി.എസ്.ടി ഇല്ലാതെ പ്രവർത്തിക്കാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Intra-state online sellers can operate up to the limit without GST. Comment your questions below.',
 cap_mg='Keralathil maathram online kachavadam nadathunnavarkku limit vare GST venda. Ningalude samshayam comment cheyyoo.')

duo('gd319', 'service_pro', 'B', 'library', 'മറ്റ് സംസ്ഥാനത്തെ ക്ലയന്റിന്\nജി.എസ്.ടി വേണോ?', [('A', 'wide', 'അനൂപേ, മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സേവനം നൽകാൻ ജി.എസ്.ടി വേണമെന്നുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, വർഷത്തിൽ 20 ലക്ഷം രൂപയുടെ പരിധി കഴിഞ്ഞതാണോ?'), ('A', 'A', 'ഇല്ല, സേവനങ്ങൾക്ക് 20 ലക്ഷം വരെ ജി.എസ്.ടി നിർബന്ധമില്ല.'), ('V', 'wide', 'സേവനങ്ങൾ നൽകുന്നവർക്ക് 20 ലക്ഷം വരെ ഒഴിവാക്കാം.')],
 'സേവനങ്ങൾക്ക് 20 ലക്ഷം\nവരെ ജി.എസ്.ടി വേണ്ട', topics.CTAS['gst'][1], theme='faq',
 cap_ml='മറ്റു സംസ്ഥാനങ്ങളിലേക്ക് സേവനം നൽകുന്നവർക്ക് 20 ലക്ഷം രൂപ വരെ ജി.എസ്.ടി ബാധ്യതയില്ല. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Inter-state service providers are exempt up to 20 lakh turnover. Drop your thoughts in comments.',
 cap_mg='Mattu samsthanangalilekku service nalkunnavarkku 20 lakh vare GST venda. Samshayangal comment cheyyoo.')

duo('gd320', 'new_company', 'A', 'rooftop', 'ജി.എസ്.ടി അപേക്ഷയിൽ തിരുത്തൽ\nനോട്ടീസ് വന്നാൽ?', [('A', 'wide', 'ശ്യാമേ, ജി.എസ്.ടി അപേക്ഷയിൽ ചോദ്യവുമായി നോട്ടീസ് വന്നു.'), ('V', 'V', 'ആര്യേ, REG-03 ലെ ചോദ്യത്തിന് മറുപടി തയ്യാറാക്കിയോ?'), ('A', 'A', 'ഏഴ് ദിവസത്തിനകം REG-04 വഴി കൃത്യമായ ഉത്തരം നൽകണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് മറുപടി നൽകിയാൽ കാര്യങ്ങൾ എളുപ്പമാകും.')],
 'നോട്ടീസ് വന്നാൽ ഏഴ്\nദിവസത്തിനകം REG-04 വഴി മറുപടി\nനൽകൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ജി.എസ്.ടി അപേക്ഷയിൽ ചോദ്യങ്ങൾ വന്നാൽ ഏഴ് പ്രവൃത്തി ദിവസത്തിനകം മറുപടി നൽകണം. നിങ്ങളുടെ അനുഭവങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Reply to GST query in FORM REG-04 within 7 working days. What has been your experience?',
 cap_mg='GST apekshayil chothyam vannaal 7 divasathinakam marupadi nalkanam. Ningalude anubhavangal parayoo.')

duo('gd321', 'trader', 'B', 'metro', 'കച്ചവടമില്ലാത്ത മാസങ്ങളിൽ ജി.എസ്.ടി\nറിട്ടേൺ വേണോ?', [('A', 'wide', 'കിരണേ, ഈ മാസം കടയിൽ കച്ചവടമൊന്നും നടന്നിട്ടില്ല.'), ('V', 'V', 'അഞ്ജലീ, എന്നാലും റിട്ടേൺ സമർപ്പിക്കാതിരിക്കരുത്, വൈകിയാൽ പിഴ വരും.'), ('A', 'A', 'കച്ചവടമില്ലെങ്കിലും നിൽ റിട്ടേൺ സമയത്ത് സമർപ്പിക്കണം.'), ('V', 'wide', 'കച്ചവടമില്ലെങ്കിലും റിട്ടേൺ കൃത്യമായി ചെയ്യണം.')],
 'കച്ചവടമില്ലെങ്കിലും നിൽ\nറിട്ടേൺ കൃത്യമായി സമർപ്പിക്കണം', topics.CTAS['gst'][0], theme='new',
 cap_ml='സെയിൽസ് ಇಲ್ಲാത്ത മാസങ്ങളിലും നിൽ റിട്ടേൺ സമർപ്പിച്ചില്ലെങ്കിൽ പിഴ വരും. നിങ്ങളുടെ സംശയങ്ങൾ ഇവിടെ കുറിക്കൂ.',
 cap_en='Nil returns must be filed even with zero turnover to avoid late fees. Tell us your doubts in comments.',
 cap_mg='Sales illatha maasangalilum nil return file cheyyanam. Ningalude samshayangal comment cheyyoo.')

duo('gt322', 'trader', 'B', 'beach', '3 കാര്യം: ജി.എസ്.ടി രജിസ്ട്രേഷൻ\nതെറ്റുകൾ ഒഴിവാക്കാം', [('A', 'wide', 'നിഖിലേ, ജി.എസ്.ടി എടുക്കുമ്പോൾ ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക.'), ('V', 'V', 'ദിവ്യേ, ഉടമയുടെ NOC നിർബന്ധമാണെന്ന് കരുതരുത്, കരാർ മതി.'), ('A', 'A', 'ചോദ്യങ്ങൾ വന്നാൽ 7 ദിവസത്തിനുള്ളിൽ മറുപടി നൽകുക.'), ('V', 'wide', 'തെറ്റുകൾ ഒഴിവാക്കിയാൽ രജിസ്ട്രേഷൻ വേഗത്തിലാകും.')],
 'ശരിയായ രേഖകൾ നൽകൂ\nജി.എസ്.ടി വേഗത്തിൽ നേടൂ', topics.CTAS['gst'][0], theme='tip',
 cap_ml='ജി.എസ്.ടി എടുക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ അറിയാം. ഈ ബിസിനസ് വിവരങ്ങൾ മറ്റുള്ളവർക്കും ഉപകാരപ്പെടും. കൂടുതൽ ചോദ്യങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Three key things to keep in mind for GST registration. Comment below if you have any questions.',
 cap_mg='GST edukkumbol dhyanikkendathaya 3 kaaryangal. Ningalkku enthaanu samshayam? Comment cheyyoo.')
