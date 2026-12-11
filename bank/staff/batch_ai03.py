# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad035', 'tech_team', 'B', 'rooftop', 'ഡെവലപ്പർ ചെയ്ത കോഡ് ആരുടെ സ്വന്തം?', [('A', 'wide', 'ശ്യാമേ, സ്റ്റാഫ് ചെയ്ത പ്രോജക്ട് കോഡ് അവർ കൊണ്ടുപോയി.'), ('V', 'V', 'ആര്യേ, ജോലി സമയത്ത് ചെയ്ത വർക്ക് ആരുടേതാണ്?'), ('A', 'A', 'കമ്പനിയിൽ ചെയ്ത ഐപി പൂർണ്ണമായും കമ്പനിയുടേതാണ്.'), ('V', 'wide', 'കരാറിൽ ഐപി അസൈൻമെന്റ് കൃത്യമായി ഉൾപ്പെടുത്തുക.')],
 'സ്ഥാപനത്തിൽ ചെയ്ത ജോലി\nസ്ഥാപനത്തിന് മാത്രമുള്ളതാണ്', topics.CTAS['staff'][0], theme='new',
 cap_ml='ജോലി സമയത്ത് ജീവനക്കാർ ഉണ്ടാക്കുന്ന ഐപിയും കോഡും കമ്പനിക്ക് മാത്രമുള്ളതാണ്. ഇത് സ്റ്റാഫ് കരാറിൽ കൃത്യമായി വ്യവസ്ഥ ചെയ്തിരിക്കണം. നിങ്ങളുടെ ഡെവലപ്പർ കരാറിൽ ഈ കാര്യം ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ?',
 cap_en='IP and code created during work hours belong to the company. This must be clearly stated in the staff agreement. Is this covered in your tech contracts?',
 cap_mg='Joli samayathu jeevanakkar undakkunna code companykku mathramullathanu. Ithu staff kararil vyakthamayirikkanam.')
