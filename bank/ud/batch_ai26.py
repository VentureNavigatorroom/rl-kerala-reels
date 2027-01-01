# ud: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('yd173', 'service_unit', 'B', 'hospital', 'ഉദ്യമിൽ വിവരങ്ങൾ മാറ്റാമോ?', [('A', 'wide', 'ജോസഫേ, വിവരങ്ങൾ എപ്പോഴും മാറ്റാം.'), ('V', 'V', 'ലക്ഷ്മീ, ഇത് എവിടെയാണ് ചെയ്യുന്നത്?'), ('A', 'A', 'ഓൺലൈൻ പോർട്ടൽ വഴി ചെയ്യാം.'), ('V', 'wide', 'തെറ്റുകൾ തിരുത്തുക.')],
 'സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു\nകൊടുക്കൂ ബിസിനസ് തുടങ്ങുന്ന\nസുഹൃത്തിന്', topics.CTAS['ud'][0], theme='faq',
 cap_ml='ഉദ്യമിൽ വിവരങ്ങൾ എങ്ങനെ മാറ്റാം എന്ന് അറിയാമോ? ഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you know how to update details in Udyam? Send this reel to a friend starting a business.',
 cap_mg='Udyam-il vivarangal maattamo? Indu ithu frnd-inu send cheyyoo.')
