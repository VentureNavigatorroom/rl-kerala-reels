# jobsafe: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jsd049', 'bond_clause', 'A', 'classroom', 'ട്രെയിനിങ് ബോണ്ട് തുക മുഴുവൻ നൽകണോ?', [('A', 'wide', 'ആദർശേ, സ്ഥാപനം വിട്ടുപോകുമ്പോൾ ഉയർന്ന ബോണ്ട് തുക ആവശ്യപ്പെടുന്നു.'), ('V', 'V', 'നിമ്മീ, ഇത് ശരിയാണോ?'), ('A', 'A', 'യഥാർത്ഥ പരിശീലന ചെലവിനെ അടിസ്ഥാനമാക്കിയുള്ളതായിരിക്കണം.'), ('V', 'wide', 'അതല്ലാതെ വലിയ തുക പിഴയായി ഈടാക്കാൻ നിയമമില്ല.')],
 'ബോണ്ട് തുക ന്യായമായ\nപരിശീലന ചെലവിന് മാത്രം', topics.CTAS['jobsafe'][0], theme='new',
 cap_ml='ട്രെയിനിങ് ബോണ്ട് വ്യവസ്ഥകൾ യഥാർത്ഥ പരിശീലന ചെലവിനെ അടിസ്ഥാനമാക്കിയായിരിക്കണം. ഈ വിവരം കൂട്ടുകാരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Training bonds should reflect actual training costs rather than arbitrary penalties.',
 cap_mg='Training bond thuka real training costine adisthanamakiyirikkanam.')
