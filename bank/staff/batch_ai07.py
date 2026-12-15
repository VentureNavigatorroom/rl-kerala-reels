# staff: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('sat052', 'first_hire', 'B', 'classroom', '3 കാര്യം: സ്റ്റാഫ് കരാറിൽ', [('A', 'wide', 'ആദർശേ, സ്റ്റാഫിന്റെ കരാറിൽ എന്തെല്ലാം വേണം?'), ('V', 'V', 'നിമ്മീ, ഇവയിൽ 3 പ്രധാന കാര്യങ്ങൾ അറിയാമോ?'), ('A', 'A', 'ഭൂമിക, IP അവകാശം, ലാപ്ടോപ്പ്/ഡാറ്റ തിരികെ – 3 പ്രധാന ക്ലോസ്.'), ('V', 'wide', 'ഈ 3 ചേർത്ത് കരാർ ഉറപ്പാക്കൂ.')],
 'മൂന്ന് പോയിന്റ്, ഒരു കരാർ.\nഇന്ന് തന്നെ ഉപയോഗിക്കൂ.', topics.CTAS['staff'][1], theme='tip',
 cap_ml='സ്റ്റാഫ് കരാറിൽ 3 പ്രധാന പോയിന്റുകൾ. ഇവ ചേർത്ത് നിയമം പാലിക്കുക. നിങ്ങളുടെ ബിസിനസിൽ പരീക്ഷിച്ചു നോക്കൂ?',
 cap_en='Three key points in a staff contract. Include them to stay compliant. Try it in your business?',
 cap_mg='Staff contract-il 3 key points. Include cheyth compliance maintain cheyyu. Business-il try cheyyu?')
