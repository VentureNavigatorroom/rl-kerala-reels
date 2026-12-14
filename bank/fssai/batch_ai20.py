# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd122', 'packaged_food', 'B', 'library', 'പാക്കറ്റിൽ 14 അക്ക FSSAI നമ്പർ ഇല്ലേ?', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ പുതിയ സ്നാക്ക് പാക്കറ്റ് റെഡിയായി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ലോഗോയും പാക്കറ്റും ഒക്കെ പെട്ടെന്ന് ശരിയാക്കി.'), ('A', 'A', 'പക്ഷേ 14 അക്ക FSSAI നമ്പർ പാക്കറ്റിൽ വെച്ചിട്ടുണ്ടോ?'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കടകളിൽ വിൽക്കാൻ വലിയ പ്രശ്നമാകും.')],
 'പാക്കറ്റുകളിൽ നമ്പർ\nനിർബന്ധമായും ചേർക്കുക', topics.CTAS['fssai'][1], theme='new',
 cap_ml='പാക്കറ്റ് ഭക്ഷണങ്ങളിൽ 14 അക്ക FSSAI നമ്പർ കൊടുത്തിട്ടുണ്ടോ എന്ന് ഉറപ്പുവരുത്തുക. ഇത് ഇല്ലാതെ വിപണിയിൽ വിൽക്കുന്നത് നിയമപരമായ പ്രശ്നങ്ങൾക്ക് ഇടയാക്കും. പാക്കേജ്ഡ് ഫുഡ് ചെയ്യുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Make sure the 14-digit FSSAI number is printed on packaged foods. Selling without it can lead to legal issues. Send this reel to friends doing packaged food business.',
 cap_mg='Packet bhakshangalil 14 akka FSSAI number koduthittundo? Ithillathe vilkkunnathu prashnamakum. Send this reel to your friends doing packaged food business.')
