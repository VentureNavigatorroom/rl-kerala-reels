# tm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

desk('tmk006', 'food_brand', 'A', 'കമ്പനി പേര് കിട്ടി.\nപിന്നെന്തിനാ ട്രേഡ്മാർക്ക്?', [('W', 'wide', 'കമ്പനി പേര് കിട്ടി. പിന്നെന്തിനാ ട്രേഡ്മാർക്ക്?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് ബ്രാൻഡ് സേഫ് ആകില്ല.'), ('W', 'close', 'രണ്ടും ഒന്നല്ലേ പിന്നെ എന്തിനാണ് വേറെ?'), ('K', 'panel:docs', 'ഇസ്മായിൽ കമ്പനി രജിസ്റ്റർ ചെയ്തപ്പോൾ തന്നെ പേരും കിട്ടി.'), ('K', 'panel:shield', 'പക്ഷേ ട്രേഡ്മാർക്ക് ഓഫീസിൽ വേറെ ഫയൽ ചെയ്യണം.'), ('W', 'think:warning', 'അപ്പോൾ പേര് കിട്ടിയാലും വേറെ നോക്കണം അല്ലേ?'), ('K', 'panel:search', 'ട്രേഡ്മാർക്ക് രജിസ്ട്രിയിൽ നൽകിയ ക്ലാസുകളിലാണ് സംരക്ഷണം.'), ('K', 'panel:tick', 'ഫയൽ ചെയ്താൽ ഉടൻ TM ചിഹ്നം ഉപയോഗിക്കാം.'), ('W', 'gag:papers', 'രജിസ്ട്രേഷൻ വരെ കാത്തിരിക്കേണ്ടി വരുമോ ഞാൻ?'), ('K', 'react:laugh', 'രജിസ്ട്രേഷൻ കിട്ടിയാൽ മാത്രമേ R ചിഹ്നം ഇടാൻ പാടുള്ളൂ.'), ('W', 'close', 'ഇനി കൃത്യമായി നോക്കി ചെയ്യാം.')],
 'കമ്പനി പേര് വേറെ\nട്രേഡ്മാർക്ക് വേറെ', topics.CTAS['tm'][1], example='ഇസ്മായിൽ', theme='faq', opener='certificate',
 cap_ml='കമ്പനി പേര് കിട്ടിയതുകൊണ്ട് മാത്രം ബ്രാൻഡ് സേഫ് ആകില്ല. ട്രേഡ്മാർക്ക് ഓഫീസിൽ തന്നെ ഫയൽ ചെയ്യണം.',
 cap_en='Company name approval does not protect your brand. Trademark registration must be done separately.',
 cap_mg='കമ്പനി പേര് കിട്ടിയാൽ ട്രേഡ്മാർക്ക് വേറെ ചെയ്യേണ്ടതുണ്ടോ?')
