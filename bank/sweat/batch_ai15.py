# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swt104', 'dev_for_equity', 'A', 'home', '3 കാര്യം: ഷെയർ\nനൽകും മുൻപ് അറിയുക', [('A', 'wide', 'അരുണേ, പണത്തിന് പകരം ഷെയർ കൊടുക്കുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'സ്നേഹേ, ഒന്ന്, ഐപി കമ്പനിയുടെ പേരിൽ തന്നെയാണോ എന്ന് നോക്കുക.'), ('A', 'A', 'രണ്ട്, വെസ്റ്റിംഗ് വ്യവസ്ഥകൾ കരാറിൽ ഉൾപ്പെടുത്തുക.'), ('V', 'wide', 'മൂന്ന്, നിയമപരമായ നികുതി വശങ്ങൾ പരിശോധിക്കുക.')],
 'കരാർ കൃത്യമായി\nപാലിക്കുക', topics.CTAS['sweat'][0], theme='tip',
 cap_ml='ഷെയർ നൽകും മുൻപ് ഈ മൂന്ന് കാര്യങ്ങൾ ഓർക്കുക. ഈ വീഡിയോ ഒരു പുതിയ സംരംഭകന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Remember these three points before giving shares. Send this to a new entrepreneur.',
 cap_mg='Share nalkum munpu ee moonu karyangal orkkuka. EE video puthiya sanrambhakannu ayachu kodukkoo.')
