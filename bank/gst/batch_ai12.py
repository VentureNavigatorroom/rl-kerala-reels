# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd159', 'online_seller', 'A', 'home', 'വീട്ടിലിരുന്ന് ഓൺലൈൻ വൽപ്പന? GST നിർബന്ധമാണോ?', [('A', 'wide', 'അരുണേ, കേരളത്തിന് പുറത്തേക്ക് ഓൺലൈനായി സാധനങ്ങൾ വിറ്റാൽ ആദ്യ വിൽപ്പന മുതൽ GST വേണ്ടേ?'), ('V', 'V', 'സ്നേഹേ, അതെ, എന്നാൽ കേരളത്തിനകത്ത് മാത്രം വിൽക്കുന്ന ചെറിയ വ്യാപാരികൾക്ക് ഇളവുണ്ട്.'), ('A', 'A', 'ലിമിറ്റിന് താഴെയാണെങ്കിൽ PAN നമ്പർ വെച്ച് എൻറോൾ ചെയ്യാം.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി മനസ്സിലാക്കി ബിസിനസ് തുടങ്ങൂ.')],
 'നിയമം അറിഞ്ഞ്\nബിസിനസ് ചെയ്യൂ', topics.CTAS['gst'][0], theme='new',
 cap_ml='കേരളത്തിനുള്ളിൽ മാത്രം ഓൺലൈൻ വഴി സാധനങ്ങൾ വിൽക്കുന്ന ചെറിയ വ്യാപാരികൾക്ക് ജിഎസ്ടി ഇളവുണ്ട്. പാന് അധിഷ്ഠിത എന്രോള്മെന്റ് നമ്പര് ഉപയോഗിച്ച് ഇ-കോമേഴ്സ് പോര്ട്ടലുകളിൽ രജിസ്റ്റർ ചെയ്യാം. കൂടുതൽ വിവരങ്ങൾക്ക് പോസ്റ്റ് കാണൂ.',
 cap_en='Small online sellers operating only within Kerala can use PAN-based enrolment without full GST registration if below the threshold limit. Learn the rules before starting your e-commerce journey.',
 cap_mg='Keralathinullil mathram online vazhi sadhanangal vilkkunna cheriya vyaparikalkku GST ilavundu. PAN based enrolment number use cheyyam. Kooduthal vivarangalkku post kanoo.')

duo('gd160', 'trader', 'A', 'office', 'വാടകക്കരാറുണ്ടോ? ജി.എസ്.ടിക്ക് ഓണറുടെ NOC വേണ്ട!', [('A', 'wide', 'രാഹുലേ, വാടകക്കടയ്ക്ക് GST അപേക്ഷിച്ചപ്പോൾ ഓണറുടെ NOC വേണമെന്ന് ഉദ്യോഗസ്ഥൻ പറഞ്ഞു.'), ('V', 'V', 'നേഹ, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ NOC ചോദിക്കാൻ ഉദ്യോഗസ്ഥർക്ക് അധികാരമില്ല.'), ('A', 'A', 'വൃത്താകൃതിയിലുള്ള പുതിയ ഉത്തരവ് പ്രകാരം നിർദ്ദിഷ്ട രേഖകൾ മാത്രം നൽകിയാൽ മതി.'), ('V', 'wide', 'അനാവശ്യ രേഖകൾ നൽകി സമയം കളയാതിരിക്കൂ.')],
 'കൃത്യമായ രേഖകൾ\nവേഗത്തിൽ അപ്രൂവൽ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='വാടകക്കെട്ടിടത്തിൽ ബിസിനസ് നടത്തുന്നവർക്ക് രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും. കെട്ടിട ഉടമയുടെ NOC പ്രത്യേകം നൽകേണ്ടതില്ലെന്ന് സിബിഐസി വ്യക്തമാക്കിയിട്ടുണ്ട്. ജിഎസ്ടി സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ.',
 cap_en='As per recent official circulars, a registered rent agreement is sufficient proof of business address for GST registration without needing a separate landlord NOC. Comment for details.',
 cap_mg='Vadakkakettidathil business nadathunnavarkku registered rent agreement mathram mathi. Landlord NOC venda. GST samsayangalkku comment cheyyu.')

toon('gx15', 'trader', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'വാടകക്കടയ്ക്ക് GST അപേക്ഷിക്കണം.\nഓണറുടെ NOC വേണോ?', [('A', 'അപ്പൂപ്പൂ, വാടകക്കരാർ രജിസ്റ്റർ ചെയ്തു. പക്ഷെ ഓണർ NOC തരുന്നില്ല.'), ('B', 'അമൽ, രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ ഓണറുടെ NOC ആവശ്യമില്ല.'), ('A', 'ഓഫീസർ വേറെ രേഖകൾ ചോദിച്ചാലോ അപ്പൂപ്പൂ?'), ('B', 'അംഗീകൃത ലിസ്റ്റിന് പുറത്തുള്ള രേഖകളോ NOCയോ ചോദിക്കാൻ നിയമമില്ല.')],
 {'title': 'വാടകക്കടയിലെ GST അപേക്ഷ', 'rows': [('പ്രധാന രേഖ', 'രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ'), ('NOC ആവശ്യമുണ്ടോ', 'ആവശ്യമില്ല'), ('ഓഫീസറുടെ പരിധി', 'ലിസ്റ്റിലെ രേഖകൾ മാത്രം')], 'total': ('അനാവശ്യ രേഖകൾ', 'ചോദിക്കാൻ പാടില്ല')},
 ['രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ ഉണ്ടെങ്കിൽ ഓണറുടെ NOC ആവശ്യമില്ല.', 'നിശ്ചിത ലിസ്റ്റിന് പുറത്തുള്ള രേഖകൾ ആവശ്യപ്പെടാൻ ഉദ്യോഗസ്ഥർക്ക് അധികാരമില്ല.'],
 'ശരിയായ രേഖകളോടെ അപേക്ഷിക്കാം.\nബിസിനസ് എളുപ്പത്തിൽ മുന്നോട്ട് കൊണ്ടുപോകാം!', topics.CTAS['gst'][0], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=15, next='അടുത്തത്: കോമ്പോസിഷൻ സ്കീം ആർക്കൊക്കെ ഉപയോഗിക്കാം?', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 15: വാടകക്കെട്ടിടത്തിൽ കട തുടങ്ങുമ്പോൾ അനാവശ്യ പേപ്പറുകൾക്കായി അലയേണ്ടതില്ല. രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രമുണ്ടെങ്കിൽ GST അപേക്ഷ എളുപ്പത്തിൽ പൂർത്തിയാക്കാം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ. കൂടുതൽ വിവരങ്ങൾക്ക് ഇപ്പോൾ തന്നെ ഫോളോ ചെയ്യൂ!',
 cap_en="Amal's Online Shop, episode 15: If you have a registered rent agreement, you do not need a landlord NOC for GST registration. Officers cannot ask for extra documents outside the rules. Comment your queries below. Follow us so you don't miss the next episode!",
 cap_mg='Amalinte Online Shop, episode 15: Vadakakkadakk GST edukkumbol registered rent agreement mathram mathi. Landlord NOC aavashyamilla. Samshayangalkk thazhe comment cheyyoo. Adutha episode kanaanaayi ippol thanne follow cheyyoo!')

toon('gx16', 'online_seller', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'കച്ചവടം കൂട്ടാൻ കോമ്പോസിഷൻ സ്കീം.\nആർക്കൊക്കെ തിരഞ്ഞെടുക്കാം?', [('C', 'അമൽ, വർഷത്തിൽ കച്ചവടം കൂടുമ്പോൾ എളുപ്പമുള്ള സ്കീം ഉണ്ടോ?'), ('B', 'ഉണ്ട് ആരതി, സാധനങ്ങൾ വിൽക്കുന്നവർക്ക് ഒന്നര കോടി വരെ കോമ്പോസിഷൻ സ്കീം നോക്കാം.'), ('A', 'സർവീസുകൾ ചെയ്യുന്നവർക്കോ അപ്പൂപ്പൂ?'), ('B', 'സർവീസ് മേഖലയിലുള്ളവർക്ക് അമ്പത് ലക്ഷം വരെയാണ് ഇതിന്റെ പരിധി.')],
 {'title': 'കോമ്പോസിഷൻ സ്കീം പരിധി', 'rows': [('സാധനങ്ങൾ വിൽക്കുന്നവർ', 'ഒന്നര കോടി വരെ'), ('സർവീസ് മേഖല', 'അമ്പത് ലക്ഷം വരെ'), ('പ്രത്യേകത', 'ലളിതമായ കണക്കുകൾ')], 'total': ('ചെറുകിടക്കാർക്ക്', 'എളുപ്പമുള്ള സ്കീം')},
 ['സാധനങ്ങൾ വിൽക്കുന്നവർക്ക് ഒന്നര കോടി രൂപ വരെ കോമ്പോസിഷൻ സ്കീം തിരഞ്ഞെടുക്കാം.', 'സർവീസ് മേഖലയിലുള്ളവർക്ക് അമ്പത് ലക്ഷം രൂപ വരെയാണ് പരിധി.'],
 'കൃത്യമായ സ്കീം തിരഞ്ഞെടുക്കൂ.\nകണക്കുകൾ ലളിതമായി സൂക്ഷിക്കൂ!', topics.CTAS['gst'][1], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=16, next='അടുത്തത്: വിൽപനയില്ലാത്ത മാസങ്ങളിൽ റിട്ടേൺ കൊടുക്കണമോ?', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 16: ചെറുകിട സംരംഭകർക്ക് ലളിതമായ രീതിയിൽ GST കണക്കുകൾ ചെയ്യാൻ കോമ്പോസിഷൻ സ്കീം സഹായിക്കും. നിശ്ചിത ടേണോവർ പരിധിക്കുള്ളിൽ നിന്നുകൊണ്ട് ഇത് തിരഞ്ഞെടുക്കാം. കൂടുതൽ അറിയാൻ LIMIT എന്ന് കമന്റ് ചെയ്യൂ. പുതിയ എപ്പിസോഡുകൾക്കായി പേജ് ഫോളോ ചെയ്യൂ!',
 cap_en="Amal's Online Shop, episode 16: The composition scheme offers a simpler tax compliance route for small businesses up to eligible turnover limits. Comment LIMIT to learn more. Follow us so you don't miss the next episode!",
 cap_mg='Amalinte Online Shop, episode 16: Cherukida vyapari kalkk composition scheme vazhi GST kanakkukal eluppathil aakkam. Kooduthal ariyan LIMIT enn comment cheyyoo. Adutha episode kaananayi follow cheyyoo!')

