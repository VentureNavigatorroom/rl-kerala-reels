# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd100', 'family_money', 'A', 'home', 'വീട്ടുകാരുടെ പണം തന്നെയല്ലേ,\nരേഖകൾ എന്തിനാ?', [('A', 'wide', 'അരുണേ, അച്ഛൻ തന്ന പണം അക്കൗണ്ടിൽ വന്നു.'), ('V', 'V', 'സ്നേഹേ, കമ്പനിക്ക് ഓഹരി നൽകിയോ?'), ('A', 'A', 'ഇല്ല, വെറുതെ കടം പോലെ വാങ്ങി.'), ('V', 'wide', 'കുടുംബത്തിന്റെ പണമായാലും രേഖകൾ വേണം.')],
 'കുടുംബ നിക്ഷേപങ്ങളും\nകൃത്യമായി രേഖപ്പെടുത്തുക.', topics.CTAS['inv'][0], theme='faq',
 cap_ml='കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങിയാലും കമ്പനി രേഖകളും ഓഹരികളും കൃത്യമായി ചെയ്യണം. നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even money from family needs proper company documentation and shares. Send this to friends who are starting up.',
 cap_mg='Family ninnu paisa vangiyalum company documentsum sharesum venam. Friendinu send cheyyu.')
