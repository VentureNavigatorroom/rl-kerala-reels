# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gt208', 'trader', 'B', 'classroom', '3 കാര്യം: ജി.എസ്.ടി എടുക്കേണ്ട കടമ്പകൾ', [('A', 'wide', 'ആദർശേ, ആദ്യം ടേൺഓവർ പരിധി കൃത്യമായി മനസ്സിലാക്കുക.'), ('V', 'V', 'നിമ്മീ, രണ്ടാമത് ഓൺലൈൻ വിൽപ്പനയിലെ പ്രത്യേക നിയമങ്ങൾ.'), ('A', 'A', 'മൂന്നാമത് വാടകക്കരാർ അടക്കമുള്ള രേഖകൾ റെഡിയാക്കുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ അറിഞ്ഞാൽ അപേക്ഷ എളുപ്പമാകും.')],
 'ശരിയായ രേഖകൾ നൽകിയാൽ\nഅപേക്ഷ പെട്ടെന്ന് ശരിയാകും.', topics.CTAS['gst'][1], theme='tip',
 cap_ml='ജി.എസ്.ടി രജിസ്ട്രേഷൻ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ടേൺഓവർ പരിധി, ഓൺലൈൻ ചട്ടങ്ങൾ, ആവശ്യമായ രേഖകൾ. LIMIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Three key things for GST registration: turnover limits, online rules, and correct documents. Comment LIMIT for details.',
 cap_mg='ജി.എസ്.ടി രജിസ്ട്രേഷന് അറിഞ്ഞിരിക്കേണ്ട 3 പ്രധാന കാര്യങ്ങൾ. കൂടുതൽ അറിയാൻ LIMIT എന്ന് കമന്റ് ചെയ്യൂ.')

toon('gx17', 'online_seller', 'B', {'A': 'അമൽ', 'B': 'അപ്പൂപ്പൻ', 'C': 'ആരതി'}, 'ഓൺലൈനിൽ വിൽക്കാൻ\nGST നിർബന്ധമാണോ?', [('A', 'അപ്പൂപ്പൻ പറഞ്ഞത് പോലെ എനിക്ക് തമിഴ്\u200cനാട്ടിൽ നിന്ന് ഒരു ഓർഡർ വന്നു. ഇനി GST വേണോ?'), ('B', 'അമലിന് കേരളത്തിന് പുറത്തേക്ക് സാധനങ്ങൾ അയക്കാൻ GST നിർബന്ധമാണ്.'), ('C', 'പക്ഷേ കേരളത്തിൽ മാത്രം വിൽക്കുന്നവർക്ക് PAN ഉപയോഗിച്ച് എൻറോൾമെന്റ് നമ്പർ മതിയല്ലോ?'), ('B', 'അതെ, ലിമിറ്റിന് താഴെയുള്ളവർക്ക് കേരളത്തിനുള്ളിൽ മാത്രം വിൽക്കാൻ PAN നമ്പർ മതിയാകും.')],
 {'title': 'ഓൺലൈൻ കച്ചവടവും GSTയും', 'rows': [('മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക്', 'നിർബന്ധം'), ('കേരളത്തിനുള്ളിൽ മാത്രം', 'PAN എൻറോൾമെന്റ്'), ('എൻറോൾമെന്റ് നമ്പർ', 'ലിമിറ്റിന് താഴെ')], 'total': ('അന്തർസംസ്ഥാന കച്ചവടം', 'GST വേണം')},
 ['മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സാധനങ്ങൾ വിൽക്കാൻ ആദ്യ കച്ചവടം മുതൽ GST വേണം.', 'ലിമിറ്റിന് താഴെയുള്ളവർക്ക് കേരളത്തിനുള്ളിൽ മാത്രം വിൽക്കാൻ PAN എൻറോൾമെന്റ് മതിയാകും.'],
 'ഓൺലൈൻ വിപണി വലുതാകുമ്പോൾ\nനിയമങ്ങളും ശ്രദ്ധിക്കണം.', topics.CTAS['gst'][0], mentor='B', series='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്', ep=15, next='രജിസ്റ്റർ ചെയ്യാൻ എന്തൊക്കെ വേണം?', scene='teashop', theme='faq',
 cap_ml='അമലിന്റെ ഓൺലൈൻ ഷോപ്പ്, എപ്പിസോഡ് 15: ഓൺലൈനിൽ സാധനങ്ങൾ വിൽക്കുമ്പോൾ GST എപ്പോഴാണ് വേണ്ടത്? കേരളത്തിന് പുറത്തേക്ക് അയക്കാൻ രജിസ്\u200cട്രേഷൻ നിർബന്ധമാണോ? കൂടുതൽ അറിയാൻ വായിക്കൂ. പിന്തുടരാൻ മറക്കരുത്!',
 cap_en="Amal's Online Shop, episode 15: Is GST mandatory for online selling? Learn when a PAN-based enrolment is enough and when GST is required. Follow for more!",
 cap_mg='Amalinte Online Shop, episode 15: Online businessinu GST eppozhanu vendath? Kerala thinnu purathekku goods ayakkan GST nirbandhamano? Follow cheyyan marakkaruthe!')

