# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('act033', 'small_trader_acc', 'A', 'home', '3 കാര്യം:\nജി.എസ്.ടി നോട്ടീസ്\nഒഴിവാക്കാം', [('A', 'wide', 'അരുണേ, റിട്ടേൺ കൃത്യമായി കൊടുത്താലും നോട്ടീസ് വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഇത് എങ്ങനെ ഒഴിവാക്കാം?'), ('A', 'A', 'ബില്ലുകൾ കൃത്യമായി സൂക്ഷിക്കുക, നിൽ റിട്ടേണുകൾ മുടങ്ങാതിരിക്കുക.'), ('V', 'wide', 'തെറ്റുകൾ വന്നാൽ സമയത്ത് തിരുത്തുക.')],
 'ശ്രദ്ധയോടെ\nറിട്ടേൺ നൽകുക', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ജി.എസ്.ടി റിട്ടേണുകൾ നൽകും മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.',
 cap_en='Keep these three things in mind to avoid GST notices.',
 cap_mg='GST returns nalkum munpu ee moonu karyangal shraddikkuka.')

duo('acd034', 'freelancer_itr', 'B', 'office', 'വരുമാനം കുറഞ്ഞാലും\nഐ.ടി.ആർ കൊടുക്കണോ?', [('A', 'wide', 'രാഹുലേ, ഫ്രീലാൻസ് ജോലി ചെയ്യുന്നവർക്ക് വരുമാനം തീരെ കുറവാണ്.'), ('V', 'V', 'നേഹ, അവർ ഐ.ടി.ആർ ഫയൽ ചെയ്യേണ്ടതുണ്ടോ?'), ('A', 'A', 'പ്രൊഫഷണലുകൾക്ക് പ്രിസംപ്റ്റീവ് ടാക്സേഷൻ വഴി ഐ.ടി.ആർ ഫയൽ ചെയ്യാം.'), ('V', 'wide', 'വ്യവസ്ഥകൾ അറിഞ്ഞു ചെയ്യുക.')],
 'വ്യവസ്ഥകൾ\nമനസ്സിലാക്കുക', topics.CTAS['acc'][0], theme='new',
 cap_ml='പ്രൊഫഷണലുകൾക്ക് പ്രത്യേക നികുതി വ്യവസ്ഥകൾ ബാധകമാണ്. ഇത് സഹപ്രവർത്തകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Professionals have presumptive taxation options under conditions. Share this with your colleague.',
 cap_mg='Professionals-ku prathyeka nikuthi vyavasthakal badhakamanu.')
