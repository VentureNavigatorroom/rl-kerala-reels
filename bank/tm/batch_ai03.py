# tm: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('tmd031', 'd2c_brand', 'B', 'office', 'TM ഫയൽ ചെയ്യാതെ ബ്രാൻഡ് സുരക്ഷിതമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ ബ്രാൻഡ് പേര് മാത്രം രജിസ്റ്റർ ചെയ്തു, ട്രേഡ്\u200cമാർക്ക് വേണ്ടേ?'), ('V', 'V', 'നേഹ, അതെ, പേര് മാത്രം മതിയോ?'), ('A', 'A', 'ട്രേഡ്\u200cമാർക്ക് ഫയൽ ചെയ്യാതെ, മറ്റാരും അതേ പേര് ഉപയോഗിക്കാം.'), ('V', 'wide', 'പേരിന് മാത്രം സംരക്ഷണം ഇല്ല.')],
 'പേരിന് മാത്രം മതിയാകില്ല\nട്രേഡ്\u200cമാർക്ക് ആവശ്യമുണ്ട്', topics.CTAS['tm'][0], theme='faq',
 cap_ml='ബ്രാൻഡ് പേര് മാത്രം രജിസ്റ്റർ ചെയ്താൽ സംരക്ഷണം ഉറപ്പാക്കില്ല. ട്രേഡ്\u200cമാർക്ക് ഫയൽ ചെയ്യുന്നത് പ്രധാനമാണ്. നിങ്ങൾ ഇതിനകം ഫയൽ ചെയ്തിട്ടുണ്ടോ?',
 cap_en="Registering just the brand name doesn't protect it. Filing a trademark is essential. Have you filed yours?",
 cap_mg='Brand name register cheythalum protect illa. Trademark file cheyyuka important. Ninge already file cheythundo?')

toon('tmx12', 'food_brand', 'B', {'A': 'ദിവ്യ', 'B': 'അമ്മൂമ്മ', 'C': 'നിഖിൽ'}, 'കമ്പനി അപ്രൂവൽ കിട്ടി.\nബ്രാൻഡ് സുരക്ഷിതം?\nഇല്ല.', [('A', "അമ്മൂമ്മേ, MCA-യിൽ കമ്പനി അപ്രൂവൽ കിട്ടി. ഇനി 'ദിവ്യ' എന്ന പേര് ഞാൻ മാത്രമാണ് ഉപയോഗിക്കുന്നതല്ലേ?"), ('B', 'കമ്പനി നാമം അംഗീകാരം ബ്രാൻഡിനെ സംരക്ഷിക്കില്ല. അത് MCA-യ്ക്കുള്ളത് മാത്രം. ട്രേഡ്മാർക്ക് റജിസ്ട്രിയുമായി ബന്ധമില്ല.'), ('A', "അതെ, അറിഞ്ഞില്ല. എന്ന് പറഞ്ഞാൽ, മറ്റുള്ളവർ 'ദിവ്യ' എന്ന പേരിൽ കേക്ക് വിറ്റാൽ എനിക്ക് കോർട്ടിൽ പോകേണ്ടേ?"), ('B', 'അതെ. ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യാൻ 45 ക്ലാസുകളുണ്ട്. നിന്റെ ബിസിനസ്സ് ഏത് ക്ലാസിലാണ്, അത് മാത്രം ഫയൽ ചെയ്യണം.')],
 {'title': 'കമ്പനി പേര് vs ബ്രാൻഡ്', 'rows': [('MCA അപ്രൂവൽ', 'ബ്രാൻഡിനോട് ബന്ധമില്ല'), ('ട്രേഡ്മാർക്ക്', 'ബ്രാൻഡിന്റെ സുരക്ഷ'), ('ക്ലാസുകൾ', '45 വിഭാഗങ്ങളുണ്ട്')], 'total': ('പാഠം', 'പേര് രജിസ്റ്റർ ചെയ്ത്, ബ്രാൻഡ് ഫയൽ ചെയ്യുക')},
 ['കമ്പനി നാമം അംഗീകാരം ബ്രാൻഡിനെ സംരക്ഷിക്കുന്നില്ല.', 'നിങ്ങൾ ചെയ്യുന്ന ലേഖനത്തിന്റെ ക്ലാസ്\u200cസിൽ ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്യണം.'],
 'കമ്പനി പേര് ≠ ബ്രാൻഡ് പേര്.\nഓരോന്നിനും ഓരോ രജിസ്ട്രിയും.', topics.CTAS['tm'][0], mentor='B', series='ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്', ep=12, next='ട്രേഡ്മാർക്ക് ഫയൽ ചെയ്തപ്പോൾ ഏത് ചിഹ്നം ഉപയോഗിക്കാം?', scene='shop', theme='new',
 cap_ml='ദിവ്യയുടെ കേക്ക് ബ്രാൻഡ്, എപ്പിസോഡ് 12:\nMCA-യിൽ കമ്പനി രജിസ്റ്റർ ചെയ്താൽ മതിയെന്നു വരില്ല. ബ്രാൻഡിനെ സംരക്ഷിക്കാൻ ട്രേഡ്മാർക്ക് ആവശ്യമാണ്. 45 ക്ലാസുകളിൽ നിന്ന് ഉചിതമായത് തിരഞ്ഞെടുക്കുക. നിങ്ങളുടെ ബ്രാൻഡ് ഏത് ക്ലാസിലാണ്?',
 cap_en="Divya's Cake Brand, episode 12:\nRegistering a company with MCA does not protect your brand name. You need a trademark to safeguard it. Choose the correct class from the 45 available. Which class does your brand fall under?",
 cap_mg='Divya-vidu cake brand, Episode 12:\nMCA-ile company register cheythathil mathi. Brand-ekku suraksha karanil trademark avashyam. 45 classes-il nilu shodhanu. Ninge brand entha class-il?')
