# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd189', 'online_seller', 'A', 'home', 'വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ കൊടുക്കണോ?', [('A', 'wide', 'അരുണേ, ഈ മാസം കച്ചവടം തീരെ ഇല്ലായിരുന്നു.'), ('V', 'V', 'സ്നേഹേ, എന്നിട്ടും ജി.എസ്.ടി റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('A', 'A', 'തീർച്ചയായും, വിൽപ്പന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ വേണം.'), ('V', 'wide', 'വൈകിയാൽ പിഴ വരാൻ സാധ്യതയുണ്ട്.')],
 'വിൽപന ഇല്ലെങ്കിലും\nനিল റിട്ടേൺ വേണം', topics.CTAS['gst'][1], theme='faq',
 cap_ml='വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ കൊടുക്കണോ? അതെ, നിൽ റിട്ടേൺ ഫയൽ ചെയ്തിരിക്കണം. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Need to file returns with zero sales? Yes, nil returns are mandatory. Comment LIMIT for details.',
 cap_mg='Vilpana illengilum return kodukkano? Yes, nil return thevayanu. Comment LIMIT for details.')

duo('gd190', 'nri_business', 'A', 'metro', 'മറുനാട്ടിൽ നിന്നും ഓർഡർ വന്നാൽ?', [('A', 'wide', 'കിരണേ, മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് ഓൺലൈൻ ഓർഡർ വന്നു.'), ('V', 'V', 'അഞ്ജലീ, ചെറിയ കച്ചവടമല്ലേ, ജി.എസ്.ടി വേണോ?'), ('A', 'A', 'ഇന്റർസ്റ്റേറ്റ് വിൽപ്പനയ്ക്ക് പരിധി ബാധകമല്ല.'), ('V', 'wide', 'ആദ്യ വിൽപ്പന മുതൽ ജി.എസ്.ടി നിർബന്ധമാണ്.')],
 'മറ്റ് സംസ്ഥാനത്തേക്ക് വിറ്റാൽ\nആദ്യ വിൽപ്പനയിലും വേണം', topics.CTAS['gst'][0], theme='crm',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിൽ നിന്ന് ഓർഡർ വന്നാൽ ജി.എസ്.ടി വേണോ? അതെ, ആദ്യ വിൽപ്പന മുതൽ വേണം. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Inter-state supply needs GST from the first sale. Comment GST for details.',
 cap_mg='Inter-state supply vendi varumbol GST venam. Comment GST for details.')

duo('gd191', 'new_company', 'B', 'hospital', 'രജിസ്ട്രേഷൻ വൈകിയാൽ പിഴ എത്ര?', [('A', 'wide', 'ജോസഫേ, സമയം കഴിഞ്ഞിട്ടും ജി.എസ്.ടി എടുത്തട്ടില്ല.'), ('V', 'V', 'ലക്ഷ്മീ, വലിയ തുക പിഴ വരുമോ?'), ('A', 'A', 'പതിനായിരം രൂപ അല്ലെങ്കിൽ പത്ത് ശതമാനം നികുതി.'), ('V', 'wide', 'ഏതാണോ കൂടുതൽ അത് പിഴയായി അടയ്ക്കണം.')],
 'വൈകിയാൽ വലിയ പിഴ\nനികുതിയും പലിശയും അടയ്ക്കണം', topics.CTAS['gst'][0], theme='new',
 cap_ml='രജിസ്ട്രേഷൻ വൈകിയാൽ പിഴ എത്ര വരും? പത്ത് ശതമാനം അല്ലെങ്കിൽ പതിനായിരം രൂപ പിഴ വരാം. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What is the penalty for late registration? Ten thousand or ten percent. Comment GST for details.',
 cap_mg='Registration vaikiyal piza ethra varum? Ten thousand or 10 percent. Comment GST for details.')

desk('gk004', 'online_seller', 'A', 'വാടകക്കരാർ മാത്രം\nമതിയാകുമോ?', [('W', 'wide', 'വാടകക്കരാർ കൊടുത്തു. പക്ഷേ ഓണറുടെ എൻ.ഒ.സി. ചോദിക്കുന്നുണ്ടല്ലോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പുതിയ നിയമം നീ അറിഞ്ഞില്ലേ?'), ('W', 'close', 'രജിസ്ട്രേഷൻ കിട്ടാൻ ഓണറുടെ അനുവാദം വേണ്ടാന്നോ?'), ('K', 'panel:docs', 'ആഷിക് ഒപ്പുവെച്ച വാടകക്കരാർ മാത്രം മതി, വേറെ സർട്ടിഫിക്കറ്റ് വേണ്ട.'), ('K', 'panel:office', 'പുതിയ സർക്കുലർ പ്രകാരം ചോദിക്കാൻ പാടില്ലാത്ത രേഖയാണിത്.'), ('W', 'think:warning', 'പിന്നെ എന്തിനാണ് ഓഫീസർമാരുടെ ഈ ചോദ്യം?'), ('K', 'panel:notice', 'ചട്ടപ്രകാരം നിശ്ചിത രേഖകൾ മാത്രമേ അവർ ചോദിക്കാൻ പാടൂ.'), ('K', 'panel:tick', 'വസ്തുതകൾ കൃത്യമാണെങ്കിൽ നടപടികൾ വേഗത്തിൽ നടക്കും.'), ('W', 'gag:papers', 'ഇത്രയും ലളിതമാണോ കാര്യങ്ങൾ!'), ('K', 'react:laugh', 'പിന്നെ, ചട്ടങ്ങൾ അറിഞ്ഞാൽ ടെൻഷൻ തീർന്നു.'), ('W', 'close', 'വളരെ ഉപകാരം, ഇത് ഞാൻ നോക്കാം.')],
 'കരാർ മാത്രം മതി\nഎൻ.ഒ.സി. വേണ്ട', topics.CTAS['gst'][1], example='ആഷിക്', theme='faq', opener='docs',
 cap_ml='വാടകക്കരാർ മാത്രം പോരെന്ന് ഓഫീസർ പറഞ്ഞോ? പുതിയ നിയമം അറിയാം.',
 cap_en='Rented place proof for GST registration.',
 cap_mg='രജിസ്ട്രേഷൻ എളുപ്പമാക്കാൻ പുതിയ നിയമങ്ങൾ അറിയൂ.')

