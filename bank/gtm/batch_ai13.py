# gtm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd098', 'd2c_launch', 'A', 'classroom', 'ആദ്യ വിൽപ്പന: ഫൗണ്ടർ തന്നെ ചെയ്ത് വേണം', [('A', 'wide', 'ആദർശേ, ആദ്യ വിൽപ്പന: ഫൗണ്ടർ തന്നെ ചെയ്ത് വേണം'), ('V', 'V', 'നിമ്മീ, എനിക്ക് വിൽപ്പന നിയമം വേണം. എന്റെ കൂട്ടുകാർക്ക് വിൽപ്പന ചെയ്താൽ തന്നെ മതിയോ?'), ('A', 'A', 'ഇല്ല. ആദ്യം ഫൗണ്ടർ തന്നെ വിൽപ്പന ചെയ്ത് വേണം. അപ്പോഴാണ് കസ്റ്റമറുടെ ചോദ്യങ്ങൾ മനസ്സിലാകുന്നത്.'), ('V', 'wide', 'വിൽപ്പന നിയമം എഴുതാൻ ഫൗണ്ടർ തന്നെ വേണം. അതിന് ശേഷം ടീം അതിന് ഉപയോഗിക്കാം.')],
 'ആദ്യ വിൽപ്പന\nഫൗണ്ടർ തന്നെ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ആദ്യ വിൽപ്പന ഫൗണ്ടർ തന്നെ ചെയ്ത് വേണം. അപ്പോഴാണ് കസ്റ്റമറുടെ യഥാർത്ഥ ചോദ്യങ്ങൾ മനസ്സിലാകുന്നത്. അതിന്റെ ബാസിസ്\u200cൽ വിൽപ്പന നിയമം എഴുതാം. നിങ്ങളുടെ ആദ്യ വിൽപ്പന ഫൗണ്ടർ തന്നെയാണോ?',
 cap_en="First sales should be done by the founder. That's how you understand real customer questions. Then you can write a sales script based on that. Is your first sale done by the founder?",
 cap_mg='Aadya vilippana founder thanne cheytho. Appo than customer-ude yathartham chodyangal mansilaakuthu. Athinte basis-il vilippan niyamam ezhutham. Ninge aadya vilippana founder thannayano?')
