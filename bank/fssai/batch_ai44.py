# fssai: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd251', 'cloud_kitchen', 'B', 'office', 'ക്ലൗഡ് കിച്ചന്\u200d ലൈസന്\u200dസ് എവിടെ?', [('A', 'wide', 'രാഹുലേ, FSSAI ലൈസന്\u200dസ് ഒരു സ്ഥലത്തിന് മാത്രം വേണ്ടതാണെന്ന് അറിയാമോ?'), ('V', 'V', 'നേഹ, എന്റെ രണ്ടാം കിച്ചന്\u200d തുറക്കാന്\u200d എന്ത് ചെയ്യണം?'), ('A', 'A', 'ഓരോ യൂണിറ്റ്\u200cക്കും സ്വന്തം ലൈസന്\u200dസ് വേണം, പഴയ നമ്പര്\u200d മാറ്റമില്ല.'), ('V', 'wide', 'ഒരു കിച്ചന്\u200d = ഒരു ലൈസന്\u200dസ്, അത്ര തന്നെ.')],
 'ഒന്നിലേ ലൈസന്\u200dസ്\nരണ്ടു സ്ഥലങ്ങള്\u200d = രണ്ട്', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ക്ലൗഡ് കിച്ചന്\u200d ഉടമകള്\u200dക്ക് ലൈസന്\u200dസ് പ്രശ്നം പലപ്പോഴും വരുന്നു. ഓരോ കിച്ചന്\u200dക്കും സ്വന്തം നമ്പര്\u200d വേണം. നിങ്ങള്\u200dക്ക് ഇതില്\u200d സംശയമുണ്ടോ?',
 cap_en='Cloud kitchen owners often wonder about licences. Each kitchen needs its own number. Any doubts?',
 cap_mg='Cloud kitchen owners license problem vaakum. Oru kitchen‑inu own number vendiyirikkum. Question undo?')

duo('fsd252', 'spice_exporter', 'B', 'library', 'പുതിയ ഉല്\u200dപ്പന്നം FSSAI‑ല്\u200d?', [('A', 'wide', 'അനൂപേ, പുതിയ ഉല്\u200dപ്പന്നം നിര്\u200dമ്മിക്കാന്\u200d FSSAI‑ല്\u200d മോഡിഫിക്കേഷന്\u200d വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്താണ് മോഡിഫിക്കേഷന്\u200d അപേക്ഷ?'), ('A', 'A', 'FoSCoS‑ല്\u200d പ്രോഡക്ട് ചേര്\u200dക്കാന്\u200d മോഡിഫിക്കേഷന്\u200d ഫോര്\u200dമില്\u200d അപേക്ഷിക്കുക, നമ്പര്\u200d മാറ്റമില്ല.'), ('V', 'wide', 'ഉല്\u200dപ്പന്നം ചേര്\u200dക്കാന്\u200d അപേക്ഷ, നമ്പര്\u200d അതേപോലെ.')],
 'മോഡിഫിക്കേഷന്\u200d = നമ്പര്\u200d\nസ്ഥിരം ഉല്\u200dപ്പന്നം ചേര്\u200dക്കാം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='പുതിയ ഉല്\u200dപ്പന്നം ആക്കാന്\u200d മോഡിഫിക്കേഷന്\u200d അപേക്ഷിക്കണം. നമ്പര്\u200d മാറ്റമില്ല, FoSCoS‑ല്\u200d സിംപിൾ. ഇതില്\u200d സംശയമുണ്ടോ?',
 cap_en='Add new product via modification, number stays same, simple on FoSCoS. Any doubts?',
 cap_mg='New product modify request, number same, FoSCoS simple. Question undo?')
