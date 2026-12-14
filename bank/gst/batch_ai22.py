# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd210', 'trader', 'A', 'rooftop', 'വാടകക്കരാറിന് ഓണറുടെ എൻ.ഒ.സി വേണോ?', [('A', 'wide', 'ശ്യാമേ, കടയുടെ വാടകക്കരാർ ജി.എസ്.ടി രജിസ്ട്രേഷന് നൽകണം.'), ('V', 'V', 'ആര്യേ, ഉടമസ്ഥന്റെ എൻ.ഒ.സി നിർബന്ധമാണോ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും.'), ('V', 'wide', 'പുതിയ നിയമപ്രകാരം എൻ.ഒ.സി ആവശ്യമേയില്ല.')],
 'വാടകക്കരാർ മാത്രം\nമതിയാകും', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ജി.എസ്.ടി രജിസ്ട്രേഷന് രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മതിയാകും. ഓണറുടെ എൻ.ഒ.സി ഇനി ചോദിക്കില്ല.\nGST എന്ന് കമന്റ് ചെയ്യൂ',
 cap_en='A registered rent agreement alone is enough proof for GST registration. No owner NOC is required.\nComment GST',
 cap_mg='GST registrationnu registered vaadakakaraar mathram mathiyakum. Ownerde NOC ini chodikkilla.\nComment GST')

toon('gx18', 'online_seller', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'ഓൺലൈനിൽ സാധനങ്ങൾ വിൽക്കുമ്പോൾ\nGST ഇല്ലാതെ പറ്റുമോ?', [('A', 'ഓൺലൈനിൽ സാധനങ്ങൾ വിൽക്കുമ്പോൾ GST ഇല്ലാതെ പറ്റുമോ അപ്പൂപ്പനെ?'), ('B', 'അമ്ലേ, മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കാൻ ആദ്യ കച്ചവടം മുതൽ GST വേണം.'), ('A', 'കേരളത്തിനുള്ളിൽ മാത്രമാണെങ്കിലോ?'), ('B', 'ലിമിറ്റിന് താഴെയുള്ളവർക്ക് കേരളത്തിനുള്ളിൽ മാത്രം വിൽക്കാൻ PAN എൻറോൾമെന്റ് മതിയാകും.')],
 {'title': 'ജി.എസ്.ടി നിയമങ്ങൾ', 'rows': [('മറ്റ് സംസ്ഥാനം', 'ആദ്യ വിൽപ്പന മുതൽ'), ('കേരളത്തിനുള്ളിൽ', 'ലിമിറ്റിന് താഴെ PAN മതി'), ('ഇന്റർനെറ്റ് സെയിൽ', 'ശ്രദ്ധിക്കുക')], 'total': ('നിയമം', 'പാലിക്കുക')},
 ['മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കാൻ ആദ്യ കച്ചവടം മുതൽ GST വേണം.', 'ലിമിറ്റിന് താഴെയുള്ളവർക്ക് കേരളത്തിനുള്ളിൽ മാത്രം വിൽക്കാൻ PAN എൻറോൾമെന്റ് മതിയാകും.'],
 'ഓൺലൈൻ കച്ചവടത്തിൽ ശ്രദ്ധിക്കുക\nനിയമങ്ങൾ പാലിച്ചു മുന്നേറൂ', topics.CTAS['gst'][1], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=16, next='രജിസ്ട്രേഷൻ ചെയ്യുമ്പോൾ എന്തൊക്കെ വേണം?', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 16: ഓൺലൈനിൽ സാധനങ്ങൾ വിൽക്കുമ്പോൾ മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് ആദ്യ കച്ചവടം മുതൽ ജി.എസ്.ടി വേണം. കേരളത്തിനുള്ളിൽ ലിമിറ്റിന് താഴെയാണെങ്കിൽ PAN എൻറോൾമെന്റ് മതിയോ? അടുത്ത എപ്പിസോഡ് കാണാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Amalinte Online Shop, episode 16: Online goods selling requires GST from day one for inter-state. For within Kerala below limit, PAN enrolment is enough. Follow so you don't miss the next episode.",
 cap_mg='Amalinte Online Shop, episode 16: Online vilkkumbol inter-state gst venam. Kerala uḷḷil PAN enrolment mathiyo? Follow cheyyoo.')

toon('gx19', 'online_seller', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'രജിസ്റ്റർ ചെയ്യാൻ\nഎന്തൊക്കെ രേഖകൾ വേണം?', [('A', 'GST രജിസ്റ്റർ ചെയ്യാൻ എന്തൊക്കെ രേഖകൾ വേണം അപ്പൂപ്പനെ?'), ('B', 'അമ്ലേ, പാൻ, ആധാർ, ഫോട്ടോ, പിന്നെ ബിസിനസ് മേൽവിലാസത്തിനുള്ള രേഖകൾ വേണം.'), ('A', 'വാടകക്കെട്ടിടമാണെങ്കിലോ?'), ('B', 'വാടകക്കരാർ മാത്രം മതിയാകും, ഓണറുടെ NOC ആവശ്യമില്ല.')],
 {'title': 'ആവശ്യമായ രേഖകൾ', 'rows': [('തിരിച്ചറിയൽ', 'പാൻ, ആധാർ'), ('വിലാസം', 'വാടകക്കരാർ മാത്രം മതി'), ('ബാങ്ക്', 'പാസ്ബുക്ക് അല്ലെങ്കിൽ സ്റ്റേറ്റ്\u200cമെന്റ്')], 'total': ('രേഖകൾ', 'ശരിയായി നൽകുക')},
 ['പാൻ, ആധാർ, ഫോട്ടോ, വിലാസ തെളിവ് എന്നിവ നൽകണം.', 'വാടകക്കരാർ മാത്രം മതിയാകും, ഓണറുടെ NOC ആവശ്യമില്ല.'],
 'രേഖകൾ കൃത്യമായി നൽകുക\nഎളുപ്പത്തിൽ രജിസ്റ്റർ ചെയ്യാം', topics.CTAS['gst'][0], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=17, next='അടുത്ത ചോദ്യങ്ങൾക്ക് എന്തുചെയ്യണം?', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 17: ജി.എസ്.ടി രജിസ്ട്രേഷന് പാൻ, ആധാർ, വാടകക്കരാർ എന്നിവ മതിയാകും. വാടകക്കെട്ടിടത്തിന് ഓണറുടെ NOC ആവശ്യമില്ല. അടുത്ത എപ്പിസോഡ് കാണാൻ ഫോളോ ചെയ്യൂ.',
 cap_en="Amalinte Online Shop, episode 17: GST registration needs PAN, Aadhaar and rent agreement. No owner NOC needed for rented place. Follow so you don't miss the next episode.",
 cap_mg='Amalinte Online Shop, episode 17: GST registrationinu pan aadhar rent agreement mathi. Owner noc thevathilla. Follow cheyyoo.')

