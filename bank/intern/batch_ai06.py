# intern: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ixd049', 'free_labour_trap', 'A', 'office', 'ആറ് മാസം. ദിവസം ഒമ്പത് മണിക്കൂർ.', [('A', 'wide', 'രാഹുലേ, ഇന്റേണിന്റെ സമയം മുഴുവൻ എടുത്തു.'), ('V', 'V', 'നേഹ, ഇത് സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.'), ('A', 'A', 'ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന്'), ('V', 'wide', 'ഇത് തീർച്ചയായും ഉപകാരപ്പെടും.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാർക്ക് അയക്കൂ', topics.CTAS['intern'][0], theme='crm',
 cap_ml='ഇന്റേണുകളെ നിയമിക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാന നിയമങ്ങൾ. പുതിയ ബിസിനസ് തുടങ്ങുന്ന നിങ്ങളുടെ കൂട്ടുകാർക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Important rules about interns for business owners. Send this reel to a friend starting a business.',
 cap_mg='Interns-ne patti ariyendiya niyamangal. Business thudangunna koottukarkku ithu send cheyyoo.')

