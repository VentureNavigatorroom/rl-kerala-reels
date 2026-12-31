# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd182', 'client_deal', 'B', 'office', 'ബിസിനസ് കരാറിൽ എക്സ്ട്രാ വർക്ക്\nചെയ്താൽ പണം കിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റിന് പുതിയ വർക്ക് വേണം.'), ('V', 'V', 'നേഹ, അത് ആദ്യം പറഞ്ഞ ലിസ്റ്റിൽ ഇല്ല.'), ('A', 'A', 'എക്സ്ട്രാ വർക്കിന് എഗ്രിമെന്റ് വേണം.'), ('V', 'wide', 'അല്ലെങ്കിൽ പണം കിട്ടാൻ ബുദ്ധിമുട്ടാണ്.')],
 'എക്സ്ട്രാ വർക്ക്.\nഎഴുതി വെക്കൂ.', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ക്ലയന്റിന് എക്സ്ട്രാ വർക്ക് ചെയ്തു നൽകുമ്പോൾ എഗ്രിമെന്റിൽ ഇല്ലാത്ത കാര്യങ്ങൾക്ക് പണം ചോദിക്കാൻ ബുദ്ധിമുട്ടാകാറുണ്ട്. ഇത് ഒഴിവാക്കാൻ സ്കോപ്പ് കൃത്യമായി എഴുതുക.',
 cap_en='When doing extra work for clients without a written clause, getting paid becomes difficult. Always define the scope clearly in writing.',
 cap_mg='ക്ലയന്റിന് എക്സ്ട്രാ വർക്ക് ചെയ്യുമ്പോൾ സ്കോപ്പ് കൃത്യമായി എഴുതുക. അല്ലെങ്കിൽ പണം കിട്ടാൻ ബുദ്ധിമുട്ടാണ്.')
