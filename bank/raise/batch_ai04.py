# raise: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rzt041', 'preseed_mvp', 'B', 'office', '3 കാര്യം: ഫണ്ട് റൈസിംഗ് തെറ്റുകൾ', [('A', 'wide', 'രാഹുലേ, ഫണ്ട് സമാഹരണത്തിൽ പലരും വരുത്തുന്ന പ്രധാന തെറ്റുകൾ.'), ('V', 'V', 'നേഹ, ഏതൊക്കെയാണ് ആ തെറ്റുകൾ?'), ('A', 'A', 'വ്യത്യസ്ത രേഖകളിൽ വ്യത്യസ്ത തുക കാണിക്കുന്നത്.'), ('V', 'wide', 'എല്ലാ സ്ഥലത്തും ഒരേ കണക്കുകൾ മാത്രം നൽകുക.')],
 'വ്യക്തത വേണം,\nഎല്ലാ രേഖകളിലും.', topics.CTAS['raise'][1], theme='tip',
 cap_ml='ഫണ്ട് റൈസിംഗ് സമയത്ത് ഒഴിവാക്കേണ്ട പ്രധാന തെറ്റുകൾ എന്തൊക്കെയാണ്? RAISE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='What are the common mistakes to avoid during fundraising? Comment RAISE.',
 cap_mg='Fund raising samayathu ozhivakkenda pradhana thettukal enthennayanu? RAISE ennu comment cheyyu.')
