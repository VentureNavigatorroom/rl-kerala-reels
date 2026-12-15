# inv: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vd153', 'family_money', 'B', 'home', 'അമ്മാവൻ തന്ന പണം. പേപ്പർ ഇല്ല.\nഇപ്പോൾ തിരിച്ച് ചോദിക്കുന്നു\nഷെയർ വേണം', [('A', 'wide', 'അരുണേ, അമ്മാവൻ തന്ന പണം ഷെയർക്കായില്ല. ഇപ്പോൾ പേപ്പർ ചോദിക്കുന്നു.'), ('V', 'V', 'സ്നേഹേ, സുഹൃത്ത്, കുടുംബം ഒക്കെയുള്ളപ്പോൾ പേപ്പർ വേണ്ടേ?'), ('A', 'A', 'ഇല്ല. പണം വന്നാൽ അത് ഇൻവെസ്റ്റ്\u200cമെന്റ്. ഷെയർ, എഗ്രീമെന്റ്, ഫയലിംഗ് വേണം.'), ('V', 'wide', 'അമ്മാവന്റെ പണവും ഇൻവെസ്റ്റ്\u200cമെന്റ് തന്നെ. ആദ്യം പേപ്പർ.')],
 'പേപ്പർ ഇല്ലാത്ത പണം\nഅപകടകരം', topics.CTAS['inv'][0], theme='crm',
 cap_ml='വീട്ടുകാർ നിങ്ങളുടെ ബിസിനസിലേക്ക് പണം കൊടുക്കുമ്പോൾ അത് ഒരു ഇൻവെസ്റ്റ്\u200cമെന്റാണ്. ഷെയർ ഏലോട്ട് ചെയ്യുന്നതിനും പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആയിരിക്കണം. അല്ലാത്തപക്ഷം ഓഹരി നൽകാൻ കഴിയില്ല. നിങ്ങളുടെ കുടുംബം ഇങ്ങനെ ആലോചിക്കുന്നുണ്ടോ?',
 cap_en='When family members invest in your business, it is a legal investment. You need a Private Limited company to issue shares. Without proper documentation, disputes can arise. Is your family investment documented properly?',
 cap_mg='Family investment in your business is a legal deal. You need a Pvt Ltd company to give shares. Without papers, it is risky. Is your family money documented?')

duo('vt157', 'family_money', 'A', 'gym', '3 കാര്യം:\nവീട്ടുകാർക്ക് ഷെയർ\nനൽകുമ്പോൾ', [('A', 'wide', 'ജസ്റ്റിനേ, വീട്ടുകാർക്ക് ഷെയർ നൽകുമ്പോൾ 3 കാര്യം ശ്രദ്ധിക്കണം.'), ('V', 'V', 'റിയാ, ഏതൊക്കെ?'), ('A', 'A', '1. കമ്പനി പ്രൈവറ്റ് ലിമിറ്റഡ് ആയിരിക്കണം. 2. പണം ബാങ്കിലൂടെ വരണം. 3. PAS-3 ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഇത് മറക്കരുത്. വീട്ടുകാരും ഇൻവെസ്റ്റർ തന്നെ.')],
 'വീട്ടുകാരും\nഇൻവെസ്റ്റർ', topics.CTAS['inv'][0], theme='tip',
 cap_ml='വീട്ടുകാരെ ഇൻവെസ്റ്ററാക്കുമ്പോൾ ഈ 3 കാര്യം പാലിക്കണം: പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി, ബാങ്ക് ട്രെയ്സിബിലിറ്റി, പിഎസ്-3 ഫയലിംഗ്. ഈ റീൽ നിങ്ങളുടെ വീട്ടുകാരെ അറിയിക്കാൻ അയച്ചോളൂ. നിങ്ങളുടെ വീട്ടുകാരും ഇൻവെസ്റ്ററാണോ?',
 cap_en='When making family members investors, follow these 3 rules: Pvt Ltd company, bank traceability, and PAS-3 filing. Send this reel to your family who are investors. Are your family members investors?',
 cap_mg='When making family investors, follow 3 rules: Pvt Ltd, bank trace, PAS-3. Send this to your family investors. Are your family investors?')

