# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd230', 'online_seller', 'B', 'office', 'ഓൺലൈൻ വിൽപ്പനയ്ക്ക് ജി.എസ്.ടി വേണോ?', [('A', 'wide', 'രാഹുലേ, നാല്പത് ലക്ഷം കവിഞ്ഞാലേ ജി.എസ്.ടി വേണ്ടു എന്ന് കരുതി.'), ('V', 'V', 'നേഹ, ഓൺലൈൻ വഴി വിൽക്കുമ്പോൾ ആ പരിധി ബാധകമാണോ?'), ('A', 'A', 'ഇന്റർസ്റ്റേറ്റ് വിൽപ്പനയാണെങ്കിൽ ആദ്യ നാളിൽ തന്നെ വേണം.'), ('V', 'wide', 'നിയമങ്ങൾ കൃത്യമായി അറിഞ്ഞു മാത്രം മുന്നോട്ട് പോവുക.')],
 'വില്പന നടത്തുമ്പോൾ\nനിയമം നോക്കുക', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ഓൺലൈൻ വഴി കച്ചവടം തുടങ്ങുമ്പോൾ ജി.എസ്.ടി രജിസ്ട്രേഷൻ എപ്പോഴാണ് വേണ്ടതെന്ന് പലർക്കും സംശയമുണ്ട്. അത് കൃത്യമായി അറിയാം.',
 cap_en='Curious about when GST registration becomes mandatory for online sellers? Here is a quick look at how it works.',
 cap_mg='Online sell cheyyumbol GST edukkanam ennu santhoshamulla sankshyangal ingane clear cheyyu.')

duo('gd232', 'service_pro', 'A', 'rooftop', 'സേവനങ്ങൾ നൽകാൻ ജി.എസ്.ടി ആവശ്യമാണോ?', [('A', 'wide', 'ശ്യാമേ, സർവീസ് ബിസിനസ് ആയതിനാൽ പരിധി ഇരുപത് ലക്ഷമാണ്.'), ('V', 'V', 'ആര്യേ, മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സേവനം നൽകിയാലോ?'), ('A', 'A', 'ഇന്റർസ്റ്റേറ്റ് സേവനങ്ങൾക്ക് ഇരുപത് ലക്ഷം വരെ ഇളവുണ്ട്.'), ('V', 'wide', 'പരിധി നോക്കി മാത്രം രജിസ്ട്രേഷൻ ചെയ്യുക.')],
 'സേവന മേഖലയിലെ\nപരിധികൾ അറിയുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='സേവനങ്ങൾ നൽകുന്ന ബിസിനസുകൾക്ക് ജി.എസ്.ടി പരിധി എത്രയാണെന്ന് അറിയാമോ? സംശയങ്ങൾ മാറ്റാം.',
 cap_en='Do you know the GST turnover threshold for service providers? Here is what you need to know.',
 cap_mg='Service business cheyyunnavarkku GST limit ethra varum ennu nokkam.')

duo('gd234', 'online_seller', 'A', 'library', 'ജി.എസ്.ടി റിട്ടേൺ വൈകിയാൽ എന്ത്?', [('A', 'wide', 'അനൂപേ, കഴിഞ്ഞ മാസം വിൽപ്പന ഒന്നും ഇല്ലായിരുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, വിൽപന ഇല്ലെങ്കിലും റിട്ടേൺ നൽകേണ്ടതുണ്ടോ?'), ('A', 'A', 'വിൽപന ഇല്ലെങ്കിലും നിസ്സാര തുക പിഴ വരാം.'), ('V', 'wide', 'കൃത്യസമയത്ത് റിട്ടേൺ ഫയൽ ചെയ്യാൻ ശ്രദ്ധിക്കുക.')],
 'റിട്ടേണുകൾ\nമുടങ്ങാതെ നൽകുക', topics.CTAS['gst'][0], theme='new',
 cap_ml='വില്പന ഇല്ലാത്ത മാസങ്ങളിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ടോ എന്ന് കൂട്ടുകാരനോട് പറയാൻ ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Do you need to file nil returns when there are no sales? Send this reel to a friend who is starting a shop.',
 cap_mg='Vippana illathappozhum nil return file cheyyanamennu ariyamo? Oru friend starting a shop-kku ivide send cheyyu.')

