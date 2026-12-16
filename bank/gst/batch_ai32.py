# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd264', 'service_pro', 'B', 'rooftop', 'സേവന രംഗത്ത് ജി.എസ്.ടി പരിധി എത്ര?', [('A', 'wide', 'ശ്യാമേ, സേവനങ്ങൾ നൽകുന്ന പുതിയ ബിസിനസ് ആണ്.'), ('V', 'V', 'ആര്യേ, ഇരുപത് ലക്ഷം പരിധി കണക്കാക്കുന്നത് എങ്ങനെ?'), ('A', 'A', 'ഒരു വർഷത്തെ മൊത്തം വരുമാനത്തെയാണ് കണക്കാക്കുന്നത്.'), ('V', 'wide', 'ഇടപാടുകൾ കൃത്യമായി സൂക്ഷിക്കുക.')],
 'സേവനങ്ങൾക്ക്\nഇരുപത് ലക്ഷം', topics.CTAS['gst'][0], theme='new',
 cap_ml='സേവനങ്ങൾ നൽകുന്ന ബിസിനസുകൾക്ക് ഇരുപത് ലക്ഷം രൂപയാണ് പരിധി. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Service providers have a twenty lakh limit. Comment GST.',
 cap_mg='സേവനം നൽകുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

duo('gd265', 'nri_business', 'B', 'home', 'വിദേശത്ത് ഇരുന്ന് നാട്ടിൽ ബിസിനസ്.', [('A', 'wide', 'അരുണേ, ഗൾഫിൽ നിന്ന് നാട്ടിൽ പുതിയ കമ്പനി.'), ('V', 'V', 'സ്നേഹേ, ജി.എസ്.ടി രജിസ്ട്രേഷന് എന്ത് വേണം?'), ('A', 'A', 'ആധാർ ഒടിപിയും പാൻ കാർഡും വേണം.'), ('V', 'wide', 'രേഖകൾ കൃത്യമായി നൽകുക.')],
 'രേഖകൾ എല്ലാം\nകൂടെ കരുതുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='പ്രവാസികൾ നാട്ടിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ ജി.എസ്.ടി രേഖകൾ എങ്ങനെ സമർപ്പിക്കാം? ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='NRI starting a business back home needs proper documents for GST. Comment GST.',
 cap_mg='ഗൾഫിലുള്ള സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

duo('gd266', 'trader', 'B', 'home', 'ജി.എസ്.ടി വൈകിയാൽ പിഴ എത്ര?', [('A', 'wide', 'അരുണേ, രജിസ്ട്രേഷൻ എടുക്കാൻ വൈകിയോ?'), ('V', 'V', 'സ്നേഹേ, പതിനെട്ട് ശതമാനം പലിശ നൽകണം.'), ('A', 'A', 'പതിനായിരം രൂപയോ അല്ലെങ്കിൽ പത്ത് ശതമാനമോ പിഴ.'), ('V', 'wide', 'ഏതാണ് കൂടുതൽ അതായിരിക്കും ഈടാക്കുക.')],
 'വൈകിയാൽ വരും\nവലിയ പിഴ', topics.CTAS['gst'][0], theme='faq',
 cap_ml='വൈകി രജിസ്റ്റർ ചെയ്താൽ വരുന്ന പിഴകളെക്കുറിച്ച് അറിയാമോ? ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Delaying registration attracts interest and penalty. Comment GST.',
 cap_mg='വ്യാപാരം ചെയ്യുന്ന സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.')

duo('gt267', 'service_pro', 'A', 'office', '3 കാര്യം: ജി.എസ്.ടി റിട്ടേൺ ഫയലിംഗ്.', [('A', 'wide', 'രാഹുലേ, വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ നൽകണം.'), ('V', 'V', 'നേഹ, നിൽ റിട്ടേണുകൾ കൃത്യമായി ഫയൽ ചെയ്യുക.'), ('A', 'A', 'വൈകിയാൽ ദിവസേന ലേറ്റ് ഫീ വരും.'), ('V', 'wide', 'നിയമങ്ങൾ പാലിക്കുക.')],
 'നിൽ റിട്ടേണും\nമറക്കാതെ ചെയ്യുക', topics.CTAS['gst'][1], theme='tip',
 cap_ml='വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി നിൽ റിട്ടേൺ നൽകേണ്ടതുണ്ട്. LIMIT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Nil returns are mandatory even with no sales. Comment LIMIT.',
 cap_mg='എല്ലാ ബിസിനസുകാർക്കും ഇത് അയച്ചു കൊടുക്കൂ.')
