# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad045', 'consultant_intern', 'A', 'rooftop', 'ഫ്രീലാൻസറിന് നൽകേണ്ടത് എന്ത് കരാർ?', [('A', 'wide', 'ശ്യാമേ, ഞാൻ ഒരു ഫ്രീലാൻസറെ ജോലിക്ക് വിളിച്ചു.'), ('V', 'V', 'ആര്യേ, സ്റ്റാഫിന് കൊടുക്കുന്ന അപ്പോയിന്റ്മെന്റ് ലെറ്റർ മതിയോ?'), ('A', 'A', 'ഇല്ല, കൺസൾട്ടന്റിന് പ്രത്യേക കരാർ വേണം.'), ('V', 'wide', 'സ്കോപ്പും പേയ്മെന്റും അതിൽ കൃത്യമായി പറയണം.')],
 'ഫ്രീലാൻസർക്കായി\nപ്രത്യേക കരാർ ഉപയോഗിക്കുക.', topics.CTAS['staff'][0], theme='faq',
 cap_ml='ഫ്രീലാൻസർമാർക്കും കൺസൾട്ടന്റുകൾക്കും സാധാരണ സ്റ്റാഫ് അഗ്രിമെന്റ് മതിയോ? അവകാശങ്ങളും പേയ്മെന്റും വ്യക്തമാക്കുന്ന പ്രത്യേക കൺസൾട്ടന്റ് കരാർ വേണം.',
 cap_en='Do freelancers need a separate agreement instead of a staff appointment letter? Learn how to structure consultant contracts properly.',
 cap_mg='Freelancer-makkum consultant-makkum sadharana staff agreement mathiyo? Cheriya vyathyasangalariyoo.')

duo('sad046', 'training_bond', 'B', 'metro', 'ട്രെയിനിങ് ബോണ്ട് നിയമപരമായി സാധുവാണോ?', [('A', 'wide', 'കിരണേ, സ്റ്റാഫിന് ട്രെയിനിങ് കൊടുത്തു, പെട്ടെന്ന് പോയി.'), ('V', 'V', 'അഞ്ജലീ, ബോണ്ട് തുക മുഴുവൻ ഈടാക്കാൻ പറ്റുമോ?'), ('A', 'A', 'കോടതികൾ മുഴുവൻ തുകയും അനുവദിക്കാറില്ല.'), ('V', 'wide', 'യഥാർത്ഥ ചെലവ് മാത്രമാണ് സാധാരണ കിട്ടുക.')],
 'ന്യായമായ തുക\nമാത്രം ഈടാക്കുക.', topics.CTAS['staff'][0], theme='new',
 cap_ml='ട്രെയിനിങ് ബോണ്ട് ഒപ്പിട്ടു വാങ്ങിറങ്ങിയാൽ മുഴുവൻ പണവും തിരികെ ചോദിക്കാൻ പറ്റുമോ? കോടതികളുടെ സമീപനം എന്താണെന്ന് അറിയാമോ?',
 cap_en='Can you recover full training bond amounts if an employee leaves early? Understand what courts consider reasonable compensation.',
 cap_mg='Training bond oppittu vangiyirangiyal muzhuvan panavum thirike chodikkan pattumo?')

duo('sat047', 'first_hire', 'A', 'hospital', 'ശമ്പളത്തിലെ 50 ശതമാനം നിയമം അറിഞ്ഞോ?', [('A', 'wide', 'ജോസഫേ, സ്റ്റാഫിന്റെ ശമ്പളം നിശ്ചയിക്കുമ്പോൾ ശ്രദ്ധിക്കണം.'), ('V', 'V', 'ലക്ഷ്മീ, അലവൻസുകൾ കൂടുതലാണെങ്കിൽ പ്രശ്നമുണ്ടോ?'), ('A', 'A', '50 ശതമാനത്തിന് മുകളിലുള്ള അലവൻസുകൾ മാറും.'), ('V', 'wide', 'വേജ് കണക്കുകൂട്ടലുകളിൽ ഇത് വീണ്ടും ചേർക്കും.')],
 'ശമ്പള ഘടന\nശരിയായി മനസ്സിലാക്കൂ.', topics.CTAS['staff'][0], theme='tip',
 cap_ml='ശമ്പളം കൊടുക്കുമ്പോൾ 50% നിയമം ശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും. അലവൻസുകൾ കണക്കാക്കുന്ന രീതി എങ്ങനെയാണെന്ന് അറിയാമോ?',
 cap_en='Watch out for the 50 percent wage rule when structuring employee salaries. Here is why allowance calculations matter.',
 cap_mg='Samalam kodukkumbol 50% niyamam shradhichillenkil pani kittum. Ithu manassilakkuka.')
