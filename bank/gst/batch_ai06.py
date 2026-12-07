# gst: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd139', 'service_pro', 'B', 'library', 'സേവന ബിസിനസ് 18 ലക്ഷം, GST?', [('A', 'wide', 'അനൂപേ, ഞാൻ ഡിജിറ്റൽ മാർക്കറ്റിംഗ് സേവനങ്ങൾ നൽകുന്നു, വാർഷികം 18 ലക്ഷം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് സേവനമെന്നോ, GST വേണ്ടേ?'), ('A', 'A', 'ഇന്റർ‑സ്റ്റേറ്റ് സേവനങ്ങൾ 20 ലക്ഷം വരെ ഒഴിവാണ്, അതിനാൽ GST ഇല്ല.'), ('V', 'wide', 'മാത്രം 20 ലക്ഷം കവിയുമ്പോൾ GST രജിസ്ട്രേഷൻ വേണം.')],
 'ഇത് നിങ്ങളുടെ സേവനത്തിന് സഹായകരം\nഅവശ്യമായപ്പോൾ രജിസ്റ്റർ ചെയ്യൂ', topics.CTAS['gst'][0], theme='new',
 cap_ml='ഡിജിറ്റൽ മാർക്കറ്റിംഗ് സേവനങ്ങൾ 20 ലക്ഷം വരെ GST ഒഴിവാണ്. turnover ഈ പരിധി കവിയുമ്പോൾ രജിസ്ട്രേഷൻ ആവശ്യം. നിങ്ങൾക്ക് ഈ വിവരങ്ങൾ ഉപകാരപ്രദമാണോ?',
 cap_en='Digital marketing services up to 20 lakh are exempt from GST. Registration is needed once you cross that limit. Is this info helpful?',
 cap_mg='Digital marketing services 20 lakh vare GST exempt. Limit exceed cheythal registration venam. Ee info upakarapradhamano?')

duo('gd140', 'new_company', 'A', 'home', 'പുതിയ കമ്പനി, GST അംഗീകാര സമയം?', [('A', 'wide', 'അരുണേ, ഞാൻ പുതിയ കമ്പനി തുടങ്ങുന്നു, GST അംഗീകാര എത്ര സമയം?'), ('V', 'V', 'സ്നേഹേ, പഴയവരോട് എന്തു പറയണം?'), ('A', 'A', 'ലോ‑റിസ്ക് അപേക്ഷകൾ 3 ജോലി ദിവസത്തിൽ സ്വയം അംഗീകരണം.'), ('V', 'wide', 'വെറുതെ കാത്തിരിക്കേണ്ട, 3 ദിവസം കാത്തിരിക്കൂ.')],
 'പുതിയ സംരംഭകർ ശ്രദ്ധിക്കുക\nവേഗം അംഗീകാരം ലഭിക്കും', topics.CTAS['gst'][1], theme='crm',
 cap_ml='പുതിയ കമ്പനി GST അംഗീകാരം സാധാരണ 3 ദിവസം. ലോ‑റിസ്ക് അപേക്ഷകളാണ് ഇതു. നിങ്ങൾക്ക് ഈ സമയം മതിയെന്ന് തോന്നുന്നുണ്ടോ?',
 cap_en='New company GST approval usually takes 3 days for low‑risk applications. Does this timeframe work for you?',
 cap_mg='Puthiya company GST approval usually 3 days low-risk. Ee time frame nallathano?')

