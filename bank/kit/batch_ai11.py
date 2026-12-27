# kit: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ktd049', 'tech_startup', 'A', 'office', 'KSUM ഐഡി എന്ത്?', [('A', 'wide', 'രാഹുലേ, KSUM യൂണിക്ക് ഐഡി എന്താണ് എന്ന ചോദ്യമുണ്ട്.'), ('V', 'V', 'നേഹ, അത് സ്റ്റാർട്ടപ്പിന് എങ്ങനെ സഹായിക്കും?'), ('A', 'A', 'KSUM ഐഡി ലഭിച്ചാൽ സർക്കാർ ഗ്രാന്റുകളും ഇൻക്യൂബേഷൻ സൗകര്യങ്ങളും തുറക്കും.'), ('V', 'wide', 'ആദ്യം രജിസ്ട്രേഷൻ പൂർത്തിയാക്കൂ.')],
 'KSUM ഐഡി നേടൂ\nഗ്രാന്റുകൾ തുറക്കും', topics.CTAS['kit'][1], theme='faq',
 cap_ml='KSUM യൂണിക്ക് ഐഡി സ്റ്റാർട്ടപ്പുകൾക്ക് എന്തുകൊണ്ട് പ്രധാനമാണ്? ഇത് സർക്കാർ ഗ്രാന്റുകളും ഇൻക്യൂബേഷൻ സൗകര്യങ്ങളും തുറക്കുന്നു. നിങ്ങളുടെ സ്റ്റാർട്ടപ്പിന് വേണ്ടതാണോ?',
 cap_en='Why is the KSUM Unique ID important for startups? It unlocks government grants and incubation facilities. Is it needed for your startup?',
 cap_mg='KSUM Unique ID startupinu vendi important aano? Government grants um incubation um unlock cheyyum. Ningalude startupinu vendiyundo?')

duo('ktd050', 'clinic_owner', 'B', 'hospital', '20 ജീവനക്കാരിൽ PF ആവശ്യമോ?', [('A', 'wide', 'ജോസഫേ, 20 ജീവനക്കാരിൽ PF ആവശ്യമോ എന്ന സംശയം.'), ('V', 'V', 'ലക്ഷ്മീ, എപ്പോൾ ആരംഭിക്കണം?'), ('A', 'A', 'EPF 20 ജീവനക്കാരിൽ നിന്ന് നിർബന്ധം, രജിസ്ട്രേഷൻ ഉടൻ.'), ('V', 'wide', 'ഇപ്പോൾ തന്നെ EPF രജിസ്റ്റർ ചെയ്യൂ.')],
 'EPF നിർബന്ധം\nകമ്പനി സുരക്ഷിതം', topics.CTAS['kit'][1], theme='faq',
 cap_ml='20 ജീവനക്കാരിൽ EPF നിർബന്ധം, പലരും ഇത് അറിയുന്നില്ല. രജിസ്ട്രേഷൻ ഉടൻ തുടങ്ങുക, നിയമം പാലിക്കുക. നിങ്ങൾക്ക് EPF രജിസ്റ്റർ ചെയ്തോ?',
 cap_en='EPF becomes mandatory for 20 employees, many are unaware. Start registration now to comply with the law. Have you registered EPF?',
 cap_mg='20 employees il EPF mandatory, many ariyilla. Registration now start cheyyuka, law follow cheyyuka. Ninge EPF register cheythundo?')

