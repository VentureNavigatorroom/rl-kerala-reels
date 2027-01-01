# esop: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('esd181', 'key_hire', 'A', 'office', 'വാട്സാപ്പിൽ പറഞ്ഞ ഓഫർ\nESOP ആകുമോ?\nകമ്പനിയിൽ സംശയം.', [('A', 'wide', 'രാഹുലേ, വാട്സാപ്പിൽ ഓഫർ കൊടുത്താൽ അത് നടക്കുമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, അതിന് പ്രത്യേക നിയമമുണ്ട്.'), ('A', 'A', 'പദ്ധതിയും രേഖാമൂലമുള്ള ഗ്രാൻഡും വേണം.'), ('V', 'wide', 'വാക്ക് മാത്രം പോരാ, രേഖകൾ നിർബന്ധമാണ്.')],
 'വാട്സാപ്പ് വാഗ്ദാനങ്ങൾ\nനിയമപരമല്ല.', topics.CTAS['esop'][0], theme='faq',
 cap_ml='വാട്സാപ്പിൽ ഓഫർ നൽകിയാൽ അത് ESOP ആകില്ല. കൃത്യമായ പദ്ധതിയും രേഖാമൂലമുള്ള ഗ്രാൻഡും ആവശ്യമാണ്.\nനിങ്ങളുടെ കമ്പനിയിൽ ഇത് എങ്ങനെ പാലിക്കുന്നു? കമന്റ് ചെയ്യൂ.',
 cap_en='Offering ESOP over WhatsApp is not legally valid. A proper scheme and written grant are mandatory.\nHow do you handle this in your company? Comment below.',
 cap_mg='WhatsApp-il offer koduthal athu ESOP aakilla. Kootiya padthiyum rekha moolamulla grantum aavashyamanu.\nNingalude company-il ithu engane palikkunnu? Comment cheyyu.')
