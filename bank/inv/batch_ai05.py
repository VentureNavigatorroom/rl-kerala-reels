# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('vd083', 'family_money', 'B', 'home', 'അമ്മാവൻ തന്ന പണത്തിന് കരാർ വേണോ?', [('A', 'wide', 'അരുണേ, വീട്ടിൽ നിന്ന് പണം വാങ്ങി ബിസിനസ് തുടങ്ങി.'), ('V', 'V', 'സ്നേഹേ, കുടുംബം അല്ലേ, പിന്നെ എന്തിന് പേപ്പറുകൾ?'), ('A', 'A', 'കുടുംബത്തിന്റെ പണമായാലും ഓഹരികളും രേഖകളും വേണം.'), ('V', 'wide', 'വ്യക്തത ഇല്ലെങ്കിൽ പിന്നീട് പ്രശ്നങ്ങൾ വരാം.')],
 'ബന്ധങ്ങൾ എന്തുമാവട്ടെ,\nരേഖകൾ കൃത്യമായിരിക്കണം.', topics.CTAS['inv'][0], theme='crm',
 cap_ml='വീട്ടുകാരിൽ നിന്നോ സുഹൃത്തുക്കളിൽ നിന്നോ പണം വാങ്ങുമ്പോൾ പോലും കൃത്യമായ കരാറുകളും രേഖകളും ഉണ്ടായിരിക്കണം. ഈ വിവരം കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Even money taken from family members for business needs proper agreements and share allocation. Share this with someone who is starting out.',
 cap_mg='Veettil ninnu panam vangiyal polum agreementsum sharesum venam. ee reel koottukarkku ayachukodukku.')
