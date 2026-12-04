# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('ud068', 'tech_founder', 'A', 'office', 'DPIIT കിട്ടിയാൽ\nഉടൻ ടാക്സ് ഹോളിഡേ\nകിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, DPIIT കിട്ടിയല്ലോ, ഇനി ടാക്സ് കൊടുക്കേണ്ടി വരില്ല അല്ലേ?'), ('V', 'V', 'നേഹ, അങ്ങനെ ഓട്ടോമാറ്റിക് ആയി ടാക്സ് ഫ്രീ ആകില്ല.'), ('A', 'A', 'ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിന്റെ പ്രത്യേക അപ്രൂവൽ വേണം.'), ('V', 'wide', 'DPIIT മാത്രം പോരാ, പ്രത്യേക അനുമതി തന്നെ വാങ്ങണം.')],
 'അംഗീകാരം വേറെ,\nനികുതി ഇളവ് വേറെ.', topics.CTAS['sui'][0], theme='crm',
 cap_ml='DPIIT അംഗീകാരം ലഭിച്ചാൽ ഉടൻ ടാക്സ് ഇളവ് ലഭിക്കില്ല. ഇന്റർ മിനിസ്റ്റീരിയൽ ബോർഡിന്റെ പ്രത്യേക അനുമതി ഇതിനായി വേണം. നികുതി ഇളവിന് അപേക്ഷ സമർപ്പിച്ചിട്ടുണ്ടോ?',
 cap_en='Getting DPIIT recognition does not automatically mean a tax holiday. Approval from the Inter-Ministerial Board is required. Have you applied for the tax exemption?',
 cap_mg='DPIIT angheekaram labhichal udan tax ilavu labhikkilla. Inter-Ministerial Board-nte prathyeka anumathi ithinayi venam. Nikuthi ilavinu apekshichittundo?')
