# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd048', 'dormant_company', 'B', 'office', 'കമ്പനിയിൽ ഇടപാടുകൾ ഒന്നും ഇല്ലേ?', [('A', 'wide', 'രാഹുലേ, ഈ വർഷം ബിസിനസ്സിൽ ഒന്നും നടന്നിട്ടില്ല.'), ('V', 'V', 'നേഹ, പിന്നെ എന്തിനാണ് വാർഷിക റിട്ടേൺ?'), ('A', 'A', 'ഇടപാടുകൾ ഇല്ലെങ്കിലും ഫയലിംഗ് നിർബന്ധമാണ്.'), ('V', 'wide', 'പ്രവർത്തനം ഇല്ലെങ്കിലും കണക്കുകൾ നൽകണം.')],
 'ബിസിനസ് പൂട്ടി എന്ന് കരുതി\nറിട്ടേൺ ഒഴിവാക്കാൻ ആകില്ല', topics.CTAS['roc'][0], theme='faq',
 cap_ml='കമ്പനിയിൽ ബിസിനസ് നടന്നില്ലെങ്കിലും വാർഷിക റിട്ടേൺ സമർപ്പിക്കേണ്ടതുണ്ട്. ഇത് ചെയ്യാതിരുന്നാൽ പിഴ വരാം. നിങ്ങളുടെ കമ്പനിയുടെ സ്റ്റാറ്റസ് എന്താണ്?',
 cap_en='Even if your company had no business activity this year, filing annual returns is mandatory. What is the status of your company?',
 cap_mg='Kampuniyil business nadannillengilum annual return samarpikkendund. Ithu cheyyathirunnal pidha varam. Ningalude company status enthanu?')

duo('rcd051', 'llp_owner', 'B', 'rooftop', 'എൽഎൽപിക്ക് വാർഷിക ഫയലിംഗ് ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, ഞങ്ങളുടെ സ്ഥാപനം എൽഎൽപി ആണ്.'), ('V', 'V', 'ആര്യേ, അതിന് കമ്പനിയുടെ ഫയലിംഗ് വേണോ?'), ('A', 'A', 'മെയ് മുപ്പതിനകം ഫോം പതിനൊന്നും നൽകണം.'), ('V', 'wide', 'ഒക്ടോബർ മുപ്പതിനകം ഫോം എട്ടും നൽകണം.')],
 'എൽഎൽപികൾക്കും ഉണ്ട്\nകൃത്യമായ വാർഷിക ഫയലിംഗുകൾ', topics.CTAS['roc'][1], theme='faq',
 cap_ml='ലിമിറ്റഡ് ലയബിലിറ്റി പാർട്ണർഷിപ്പുകൾ കൃത്യമായി വാർഷിക ഫോമുകൾ സമർപ്പിക്കേണ്ടതുണ്ട്. നിങ്ങളുടെ എൽഎൽപിയുടെ ഫയലിംഗ് സ്റ്റാറ്റസ് എന്താണ്?',
 cap_en='Limited Liability Partnerships need to file their annual forms on time. What is the filing status of your LLP?',
 cap_mg='Limited Liability Partnerships krithyamayi annual formukal samarpikkendund. Ningalude LLP filing status enthanu?')
