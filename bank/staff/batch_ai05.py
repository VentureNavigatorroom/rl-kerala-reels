# staff: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sad040', 'tech_team', 'A', 'library', 'ഡെവലപ്പർ എഴുതിയ കോഡ് ആരുടെ സ്വന്തം?\nആരും പറയാത്ത സത്യം.', [('A', 'wide', 'അനൂപേ, ജോലി സമയത്ത് ഡെവലപ്പർ ഉണ്ടാക്കുന്ന ഐ.പി കോഡ് കമ്പനിയുടേതാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അത് കരാറിൽ കൃത്യമായി എഴുതി ചേർത്തിരിക്കണം.'), ('A', 'A', 'ഫ്രീലാർസർ ആണെങ്കിലും പ്രത്യേക കരാർ വേണം.'), ('V', 'wide', 'സ്വന്തം പ്രോജക്ട് ഡാറ്റ സംരക്ഷിക്കാൻ ഇത് അത്യാവശ്യമാണ്.')],
 'ജോലിയിൽ ഉണ്ടാക്കുന്ന ഐ.പി,\nകമ്പനിയുടെ മാത്രം സ്വത്താവണം.', topics.CTAS['staff'][0], theme='new',
 cap_ml='ജീവനക്കാരോ ഡെവലപ്പർമാരോ ജോലി സമയത്ത് ഉണ്ടാക്കുന്ന കോഡും ഐ.പിയും കമ്പനിയുടെ സ്വന്തമാണെന്ന് കരാറിൽ വ്യക്തമാക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് സ്റ്റാഫ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='All IP and code created during employment belongs to the company if specified correctly in the agreement. Comment STAFF to learn more.',
 cap_mg='Jeevanakkarundakkunna code companyude swanthamanennu kararil vyakthamakkanam. Kooduthal vivarangalkku STAFF ennu comment cheyyoo.')

duo('sad041', 'first_hire', 'A', 'office', 'ശമ്പളത്തിലെ 50 ശതമാനം നിയമം അറിഞ്ഞോ?\nശ്രദ്ധിച്ചില്ലെങ്കിൽ പണി കിട്ടും.', [('A', 'wide', 'രാഹുലേ, അലവൻസുകൾ ശമ്പളത്തിന്റെ പകുതിയിൽ അധികമായാൽ പ്രശ്നമാണ്.'), ('V', 'V', 'നേഹ, കൂടുതൽ തുക വേജ് കണക്കിൽ വീണ്ടും കൂട്ടും.'), ('A', 'A', 'പുതിയ ലേബർ കോഡ് പ്രകാരം ഇത് പ്രധാനമാണ്.'), ('V', 'wide', 'ശമ്പള ഘടന കൃത്യമായി കരാറിൽ എഴുതണം.')],
 'ശമ്പള കണക്കിലെ ഈ വ്യത്യാസം,\nഓരോ ഉടമയും അറിഞ്ഞിരിക്കണം.', topics.CTAS['staff'][0], theme='crm',
 cap_ml='ശമ്പളത്തിലെ അലവൻസുകൾ 50 ശതമാനത്തിൽ കൂടുതൽ ആയാൽ ലേബർ കോഡ് പ്രകാരം വേജ് കണക്കിൽ മാറ്റം വരും. ഇത് എങ്ങനെ ബാധിക്കുമെന്ന് അറിയാൻ സ്റ്റാഫ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Allowances above 50% of pay are added back for wage calculations under the labour codes. Comment STAFF to know more.',
 cap_mg='Sambalathile allowances 50% kooduthal ayal labour code anusarichu maattam varum. Ariyan STAFF ennu comment cheyyoo.')
