# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad055', 'tech_team', 'A', 'metro', 'ഡെവലപ്പർ എഴുതിയ കോഡ് ആരുടെ സ്വന്തം?', [('A', 'wide', 'കിരണേ, ഡെവലപ്പർ ജോലിക്കിടെ ചെയ്ത സോഫ്റ്റ്\u200cവെയർ കോഡ്.'), ('V', 'V', 'അഞ്ജലീ, അത് ആരുടെ ഉടമസ്ഥതയിലാണ്?'), ('A', 'A', 'ജോലി സമയത്ത് ചെയ്തതെല്ലാം കമ്പനിയുടേതാണ്.'), ('V', 'wide', 'കരാറിൽ ഇത് കൃത്യമായി എഴുതി ചേർക്കണം.')],
 'ജോലി ചെയ്ത കോഡ്\nകമ്പനിയുടേത്', topics.CTAS['staff'][0], theme='faq',
 cap_ml='ജീവനക്കാർ ജോലിക്കിടെ ഉണ്ടാക്കുന്ന കോഡും ഐപിയും കമ്പനിയുടെ സ്വന്തമാണ്. കരാറിൽ ഇത് വ്യക്തമായി എഴുതണം. സുഹൃത്തുക്കൾക്കായി ഇത് പങ്കുവെക്കൂ.',
 cap_en='Send this reel to a friend who is hiring developers, to remind them about work assignment clauses.',
 cap_mg='Developer ezhuthiya code aarkku சொந்தamanu? Ithu koottukarkku share cheyyoo.')
