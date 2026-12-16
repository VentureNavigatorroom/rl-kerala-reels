# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd074', 'proprietor_pg', 'B', 'office', 'പേരും പാനും മാറിയാൽ ഗേറ്റ്\u200cവേ തടയും', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് അപേക്ഷിക്കുമ്പോൾ പേരിൽ ചെറിയ വ്യത്യാസം വന്നു.'), ('V', 'V', 'നേഹ, ബാങ്ക് അക്കൗണ്ടിലെ പേരും പാൻ കാർഡിലെ പേരും ഒരേ പോലെ അല്ലേ?'), ('A', 'A', 'രേഖകളിലെ പേര് മാറിയാൽ വെരിഫിക്കേഷൻ വൈകും അല്ലെങ്കിൽ നിരസിക്കും.'), ('V', 'wide', 'അപേക്ഷ അയക്കും മുമ്പ് എല്ലാ രേഖകളിലെയും പേര് ഒരേപോലെ ഉറപ്പാക്കൂ.')],
 'കൃത്യമായ വിവരങ്ങൾ നൽകൂ\nവെരിഫിക്കേഷൻ എളുപ്പമാക്കൂ', topics.CTAS['pg'][0], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് അപേക്ഷിക്കുമ്പോൾ പേരും രേഖകളും ശ്രദ്ധിക്കണം. പാനും ബാങ്ക് അക്കൗണ്ടും തമ്മിൽ വ്യത്യാസം ഉണ്ടാകരുത്. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Keep names matching across PAN, bank, and business records for smooth payment gateway KYC. Send this to a friend who needs it.',
 cap_mg='പേയ്മെന്റ് ഗേറ്റ്\u200cവേയ്ക്ക് അപേക്ഷിക്കുമ്പോൾ പേരും ബാങ്ക് അക്കൗണ്ടും ഒരേ പോലെ ആയിരിക്കണം. ഈ വിവരം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')
