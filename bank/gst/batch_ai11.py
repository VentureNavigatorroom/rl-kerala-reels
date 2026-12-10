# gst: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd157', 'online_seller', 'A', 'office', 'അമസോണിൽ ആദ്യ വിറ്റു, GST ഇല്ലേ?', [('A', 'wide', 'രാഹുലേ, ഞാൻ അമസോണിൽ ആദ്യ ഓർഡർ ചെയ്തു, GST രജിസ്റ്റർ ചെയ്തില്ല.'), ('V', 'V', 'നേഹ, അത്\u200cക്കെന്ത് പ്രശ്നം?'), ('A', 'A', 'മാർക്കറ്റ്പ്ലേസ്\u200cക്ക്\u200c PAN‑ആധാരമുള്ള രജിസ്\u200cട്രേഷൻ ഉപയോഗിക്കാം, കേരളത്തിൽ മാത്രം വിറ്റാൽ.'), ('V', 'wide', 'പെരുമാറ്റം മാറി, പിഴ ഒഴിവാക്കി!')],
 'പെരുമാറ്റം മാറ്റുക\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='അമസോണിൽ ആദ്യ വിറ്റു, GST ആവശ്യമോ? മാർക്കറ്റ്പ്ലേസ്\u200c PAN‑എൻറ്രോൾ ഉപയോഗിച്ച് എളുപ്പം. നിങ്ങൾക്ക് എന്താണ് തോന്നുന്നത്?',
 cap_en='First Amazon sale, need GST? Use PAN‑based enrolment for Kerala‑only sales. What do you think?',
 cap_mg='Amazon il first sale, GST venamo? PAN based enrolment use cheyyam Kerala only salesinu. Ningalude abhiprayam?')

duo('gd158', 'trader', 'B', 'rooftop', '40 ലക്ഷം വിൽപ്പന, GST ഇല്ലേ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ കടയുടെ വാർഷികം 45 ലക്ഷം, പക്ഷേ GST രജിസ്ട്രേഷൻ ഇല്ല.'), ('V', 'V', 'ആര്യേ, അപ്പോൾ എന്തു ചെയ്യും?'), ('A', 'A', 'വസ്തുക്കൾ 40 ലക്ഷം കടന്ന്, രജിസ്ട്രേഷൻ നിർബന്ധമാണ്.'), ('V', 'wide', 'ഇപ്പൊൾ തന്നെ ചെയ്യൂ, പിഴ ഒഴിവാക്കൂ.')],
 'ഇപ്പൊൾ തന്നെ\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വാർഷികം 45 ലക്ഷം, GST ഇല്ലാതെ? 40 ലക്ഷം കടന്ന് രജിസ്ട്രേഷൻ നിർബന്ധം. നിങ്ങൾ എന്തു ചെയ്യും?',
 cap_en='Annual turnover 45 lakh, no GST? Over 40 lakh requires registration. What will you do?',
 cap_mg='Annual turnover 45 lakh, GST illa? Over 40 lakh registration required. Ningal enth cheyyum?')





