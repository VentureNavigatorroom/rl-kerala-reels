# hire: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hxd041', 'fixed_term', 'B', 'beach', 'സ്റ്റാഫ് നിയമനം: ഫിക്സഡ്‑ടേം സമത്വം', [('A', 'wide', 'നിഖിലേ, സ്റ്റാഫ് നിയമനം: ഫിക്സഡ്‑ടേം ജീവനക്കാരെ കുറച്ച് വേതനം നൽകുന്നു'), ('V', 'V', 'ദിവ്യേ, അത് നിയമം ലംഘനമോ?'), ('A', 'A', 'കോഡ് പറയുന്നു ഫിക്സഡ്‑ടേംക്ക് സമതുല്യ വേതനം, ഒരു വർഷം കഴിഞ്ഞാൽ ഗ്യ്രേറ്റുവിറ്റി'), ('V', 'wide', 'പാർശ്വം ഇല്ല, സമത്വം പാലിക്കുക')],
 'സമത്വം ഉറപ്പാക്കൂ\nതുടരുക വിജയത്തിലേക്ക്', topics.CTAS['hire'][0], theme='crm',
 cap_ml='ഫിക്സഡ്‑ടേം സ്റ്റാഫിന് സമതുല്യ ശമ്പളവും ഗ്യ്രേറ്റുവിറ്റിയും നൽകണം. നിങ്ങൾ ഇതു പാലിക്കുമോ? നിങ്ങളുടെ പ്ലാൻ എന്താണ്?',
 cap_en="Fixed‑term staff must receive equal pay and gratuity after one year. Will you follow this? What's your plan?",
 cap_mg='Fixed-term staff equal pay and gratuity after 1 year kodukkanam. Nee ith follow cheyyumo? Plan enth?')

duo('hxt044', 'first_employee', 'A', 'gym', '3 കാര്യം: സ്റ്റാഫ് നിയമനം', [('A', 'wide', 'ജസ്റ്റിനേ, സ്റ്റാഫ് നിയമനം: 3 പ്രധാന കാര്യങ്ങൾ'), ('V', 'V', 'റിയാ, എന്തു?'), ('A', 'A', '1) എഴുതപ്പെട്ട ലെറ്റർ, 2) സമത്വ വേതനം, 3) റഫറൽ + ജോബ് പോർട്ടൽ'), ('V', 'wide', 'ഇവ പാലിച്ചാൽ, നിയമം ഉറപ്പു')],
 'മൂന്ന് ചുവടു, വിജയത്തിന്\nഇപ്പോൾ തുടങ്ങൂ', topics.CTAS['hire'][1], theme='tip',
 cap_ml='സ്റ്റാഫ് നിയമനം സുസ്ഥിരമാക്കാൻ മൂന്ന് കാര്യങ്ങൾ: ലെറ്റർ, സമത്വം, പല ചാനലുകളും. നിങ്ങൾക്ക് ഇതിൽ ഏത് കൂടുതൽ പ്രാധാന്യം നൽകുന്നു? അഭിപ്രായം പറയൂ.',
 cap_en='Three steps for solid hiring: letter, equality, multiple channels. Which do you prioritize? Comment.',
 cap_mg='Staff hiring solid aakkan 3 steps: letter, equality, multiple channels. Nee evide priority kodukkunnu? Comment cheyyu.')

