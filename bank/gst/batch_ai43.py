# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd323', 'online_seller', 'A', 'home', 'ആമസോൺ വിൽപ്പനയ്ക്ക് ഉടൻ ജി.എസ്.ടി\nവേണോ?', [('A', 'wide', 'അരുണേ, ആമസോൺ വഴി കച്ചവടം തുടങ്ങി, ജി.എസ്.ടി നിർബന്ധമാണോ?'), ('V', 'V', 'സ്നേഹേ, കേരളത്തിന് പുറത്തേക്ക് വിൽപ്പന ഇല്ലെങ്കിൽ എങ്ങനെ?'), ('A', 'A', 'പാൻ എൻറോൾമെന്റ് ഉണ്ടെങ്കിൽ പരിധി വരെ ഇളവുണ്ട്.'), ('V', 'wide', 'ചട്ടങ്ങൾ കൃത്യമായി അറിഞ്ഞു മാത്രം മുന്നോട്ട് പോവുക.')],
 'ചട്ടങ്ങൾ അറിഞ്ഞു ചെയ്യുക\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ഓൺലൈൻ വിൽപ്പനയിൽ ജി.എസ്.ടി സംശയങ്ങൾക്ക് കൃത്യമായ മറുപടി. നിയമങ്ങൾ എന്തെല്ലാമെന്ന് അറിയാം. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Got questions about GST for online selling? Know the exact rules before you start. Comment GST.',
 cap_mg='Online sellil GST-kku ulla samshayangalude maryada ariyoo. Comment GST.')

duo('gd325', 'service_pro', 'A', 'rooftop', 'സേവന മേഖലയിലെ ജി.എസ്.ടി പരിധി എത്ര?', [('A', 'wide', 'ശ്യാമേ, സർവീസ് മേഖലയിൽ കച്ചവടം നടത്തുമ്പോൾ ജി.എസ്.ടി പരിധി എത്രയാണ്?'), ('V', 'V', 'ആര്യേ, ഇരുപത് ലക്ഷം രൂപയാണ് സേവനങ്ങൾക്ക് ബാധകമായ പരിധി.'), ('A', 'A', 'ഇടപാടുകൾ നടത്തുമ്പോൾ ഈ പരിധി ശ്രദ്ധിക്കേണ്ടതാണ്.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ സൂക്ഷിക്കുന്നത് വഴി പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.')],
 'കണക്കുകൾ കൃത്യമാക്കുക\nവളർച്ച ഉറപ്പാക്കാം', topics.CTAS['gst'][0], theme='new',
 cap_ml='സേവന മേഖലയിലെ ജി.എസ്.ടി പരിധിയെക്കുറിച്ച് അറിയാം. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know the service sector GST limit. Comment GST.',
 cap_mg='Service sector GST limit ariyoo. Comment GST.')

duo('gt327', 'nri_business', 'B', 'metro', '3 കാര്യം: ജി.എസ്.ടി റിട്ടേൺ\nസമർപ്പണത്തിൽ', [('A', 'wide', 'കിരണേ, വിൽപന ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, തീർച്ചയായും, സീറോ സെയിൽസ് ആണെങ്കിലും റിട്ടേൺ നൽകണം.'), ('A', 'A', 'വൈകിയാൽ ഓരോ ദിവസത്തിനും ലേറ്റ് ഫീ വരും.'), ('V', 'wide', 'കൃത്യമായി ഫയൽ ചെയ്താൽ പോർട്ടൽ ബ്ലോക്കാകില്ല.')],
 'റിട്ടേണുകൾ മുടങ്ങാതിരിക്കാൻ\nശ്രദ്ധയോടെ മുന്നോട്ട്', topics.CTAS['gst'][0], theme='tip',
 cap_ml='റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ജി.എസ്.ടി എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Important things to keep in mind while filing returns. Comment GST.',
 cap_mg='Return file cheyyumpol sradhikkenda karyangal. Comment GST.')
