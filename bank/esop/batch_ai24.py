# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('esd200', 'key_hire', 'A', 'office', 'സ്റ്റാഫിന് ഓഫർ ലെറ്ററിൽ ESOP എഴുതി\nകൊടുത്തോ?', [('A', 'wide', 'രാഹുലേ, വലിയ ശമ്പളം കൊടുക്കാൻ ഇല്ല, നല്ല ആളെ കിട്ടാൻ ESOP മതിയോ?'), ('V', 'V', 'നേഹ, വാട്സാപ്പിൽ പറഞ്ഞ ഓഫർ വെച്ച് സ്റ്റാഫ് വരാൻ തയ്യാറാണോ?'), ('A', 'A', 'വാട്സാപ്പിലെ വാക്ക് പോരാ, സ്കീമും എഴുതി തയ്യാറാക്കിയ ഗ്രാന്റും വേണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വാട്സാപ്പ് വാക്ക് പോരാ\nസ്കീം വേണം കയ്യിൽ', topics.CTAS['esop'][0], theme='faq',
 cap_ml='സ്റ്റാഫിന് ESOP കൊടുക്കും മുൻപ് നിയമങ്ങൾ അറിയാമോ? കൂടുതൽ വിവരങ്ങൾക്ക് വിളിക്കൂ.',
 cap_en='Want to issue ESOPs correctly? Call us to know more.',
 cap_mg='Staffinu ESOP kodukum munp niyamangal ariyamo? Kooduthal vivarangalkku vilikkoo.')
