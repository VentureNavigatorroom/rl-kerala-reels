# dpr batch02.py (29 Nov): report reused across routes. Learnings from anonymised calls; no names, places or figures from them.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PROJECTREPORT, CTA_DPR = topics.CTA_PROJECTREPORT, topics.CTA_DPR

duo('dpd101', 'expansion', 'A', 'library', 'റിപ്പോർട്ട് ഉണ്ടാക്കിയിട്ട്\nനിരസിച്ചാൽ\nനഷ്ടമല്ലേ?', [('A', 'wide', 'അനൂപേ, പ്രോജക്ട് റിപ്പോർട്ട് ഉണ്ടാക്കിയിട്ട് ഒരാൾ നിരസിച്ചാൽ ആ ചെലവ് വെറുതെയാകില്ലേ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ശരിയായി ഉണ്ടാക്കിയ റിപ്പോർട്ട് ഒരിടത്ത് മാത്രം ഉപയോഗിക്കാനുള്ളതല്ല.'), ('A', 'A', 'എവിടെയൊക്കെ?'), ('V', 'V', 'ബാങ്ക് ലോൺ, സ്കീം അപേക്ഷ, ഇൻവെസ്റ്റർ ചർച്ച. ഓരോന്നിന്റെയും ഫോർമാറ്റിലേക്ക് ചെറിയ മാറ്റം മതി.'), ('A', 'wide', 'നിങ്ങളുടെ സ്വന്തം ബിസിനസ് പ്ലാനും അതാണ്.'), ('V', 'wide', 'ഒരു റിപ്പോർട്ട്, പല വാതിൽ.')],
 'ഒരു റിപ്പോർട്ട്,\nപല വാതിൽ', CTA_PROJECTREPORT, theme='faq',
 cap_ml='ശരിയായി തയ്യാറാക്കിയ പ്രോജക്ട് റിപ്പോർട്ട് ബാങ്ക് ലോൺ, സ്കീം അപേക്ഷ, ഇൻവെസ്റ്റർ ചർച്ച എന്നിവയ്ക്കെല്ലാം ചെറിയ മാറ്റങ്ങളോടെ ഉപയോഗിക്കാം. അത് നിങ്ങളുടെ സ്വന്തം പ്ലാനുമാണ്. നിങ്ങൾ എവിടെയൊക്കെ അപേക്ഷിക്കുന്നു?',
 cap_en="Worried a project report is wasted if one place says no? A properly prepared report works for bank loans, scheme applications and investor talks with small changes for each format, and it's your own business plan too. Where are you applying?",
 cap_mg='Shariyaayi thayyaaraakkiya project report bank loan, scheme apeksha, investor charcha ennivaykkellaam cheriya maattangalode upayogikkaam. Athu ningalude swantham plan-umaanu. Ningal evideyokke apekshikkunnu?')

