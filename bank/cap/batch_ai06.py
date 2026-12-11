# cap: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd131', 'share_transfer', 'B', 'rooftop', 'ഷെയർ കൈമാറി സ്റ്റാമ്പ് പേപ്പറിൽ എഴുതി\nപിന്നെ എന്ത് ചെയ്യണം?', [('A', 'wide', 'ശ്യാമേ, ഷെയർ കൈമാറി. സ്റ്റാമ്പ് പേപ്പറിൽ എഴുതി. പിന്നെ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ആര്യേ, മതിയോ? അല്ലെങ്കിൽ മറ്റൊന്നും ചെയ്യണോ?'), ('A', 'A', 'റൊസിക്കെ തരണം. റെജിസ്റ്ററിൽ മാറ്റം വരുത്തണം.'), ('V', 'wide', 'ഫോം ഫൈൽ ചെയ്തില്ലെങ്കിൽ കൈമാറ്റം പൂർത്തിയായതല്ല.')],
 'സ്റ്റാമ്പ് പേപ്പർ മാത്രം\nമതിയല്ല. ഫൈൽ ചെയ്യണം', topics.CTAS['cap'][0], theme='new',
 cap_ml='ഷെയർ കൈമാറ്റം ചെയ്താൽ റൊസിക്കെ ഫൈൽ ചെയ്യണം. റെജിസ്റ്ററിൽ മാറ്റം വരുത്തണം. ഇത് മറന്നുപോയാൽ കൈമാറ്റം പൂർത്തിയായതല്ല. നിങ്ങൾ ഇത് ചെയ്തുവോ?',
 cap_en='After share transfer, file with ROC. Update register. If missed, transfer is not complete. Have you done this?',
 cap_mg='After share transfer, file with ROC. Update register. If missed, transfer is not complete. Have you done this?')

duo('ctd133', 'founder_split', 'B', 'classroom', '40% ഷെയർ എനിക്ക്. 60% പേരോട്\nഇന്ന് ഫയലിൽ പേരോട് 55% കാണുന്നു', [('A', 'wide', 'ആദർശേ, എനിക്ക് 40% ഷെയർ ഉണ്ട്. പേരോട് 60%. ഇന്ന് ഫയലിൽ 55% കാണുന്നു.'), ('V', 'V', 'നിമ്മീ, അതെ! പുതിയ ഇൻവെസ്റ്റർക്ക് ഷെയർ കൊടുത്തില്ലേ? എന്റെ ശതമാനം കുറഞ്ഞു.'), ('A', 'A', 'ഇത് ഡൈല്യൂഷൻ ആണ്. ഓരോ റൗണ്ടിലും പഴയ ഓണേഴ്സിന്റെ ശതമാനം കുറയുന്നു.'), ('V', 'wide', 'ഇത് സ്വാഭാവികം. പക്ഷേ ക്യാപ് ടേബിളിൽ ഇത് കൃത്യമായി കാണിക്കണം.')],
 'ശതമാനം കുറയുന്നത്\nഡൈല്യൂഷൻ ആണ്. കണ്ട് തിരുത്തണം', topics.CTAS['cap'][0], theme='crm',
 cap_ml='പുതിയ റൗണ്ടിൽ ചെറിയ ശതമാനം കുറയുന്നത് ഡൈല്യൂഷൻ ആണ്. ഇത് സ്വാഭാവികം. പക്ഷേ ക്യാപ് ടേബിളിൽ കൃത്യമായി കാണിക്കണം. നിങ്ങൾ ഇത് മനസ്സിലാക്കിയിട്ടുണ്ടോ?',
 cap_en='Percentage drop in new round is dilution. It is natural. But cap table must show it correctly. Do you understand this?',
 cap_mg='Percentage drop in new round is dilution. It is natural. But cap table must show it correctly. Do you understand this?')
