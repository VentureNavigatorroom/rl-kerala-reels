# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd106', 'service_pro', 'B', 'home', 'സേവന മേഖലയിൽ\n20 ലക്ഷം കഴിഞ്ഞാൽ?', [('A', 'wide', 'അരുണേ, സർവീസ് ബിസിനസിൽ 20 ലക്ഷം ടേൺഓവർ ആയി. GST വേണമോ?'), ('V', 'V', 'സ്നേഹേ, ഇത് സർവീസ് ആയതുകൊണ്ട് പരിധി വ്യത്യസ്തമാണോ?'), ('A', 'A', 'അതേ, സർവീസിന് ആകെ 20 ലക്ഷം കഴിഞ്ഞാൽ രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'സേവനങ്ങൾക്ക് പരിധി 20 ലക്ഷമാണ്.')],
 'സേവന പരിധി\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['gst'][1], theme='faq',
 cap_ml='സേവന മേഖലയിൽ 20 ലക്ഷം രൂപയുടെ പരിധി കഴിഞ്ഞാൽ GST രജിസ്ട്രേഷൻ നിർബന്ധമാണ്. നിങ്ങളുടെ സർവീസ് ബിസിനസ് ഈ പരിധി കടന്നോ?',
 cap_en='For service providers, GST registration is required after 20 lakh turnover. Has your service business reached the threshold?',
 cap_mg='Service mekalayil 20 lakh limit kayinjaal GST nalkanam. Ningalude service business limit kayannoo?')

duo('gd107', 'new_company', 'B', 'library', 'GST അപ്രൂവൽ\n3 ദിവസത്തിൽ കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, GST അപേക്ഷ നൽകിയാൽ എത്ര ദിവസം കൊണ്ട് അപ്രൂവൽ കിട്ടും?'), ('V', 'V', 'ഗ്രീഷ്മേ, രേഖകൾ എല്ലാം കൃത്യമാണെങ്കിൽ പെട്ടെന്ന് കിട്ടുമോ?'), ('A', 'A', 'കുറഞ്ഞ റിസ്കുള്ള അപേക്ഷകൾ 3 പ്രവൃത്തി ദിവസത്തിൽ ഓട്ടോ അപ്രൂവ് ആകും.'), ('V', 'wide', 'വിവരങ്ങൾ കൃത്യമായി നൽകിയാൽ താമസമില്ല.')],
 'കൃത്യമായ വിവരങ്ങൾ\nവേഗത്തിലുള്ള അപ്രൂവൽ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='കുറഞ്ഞ റിസ്കുള്ള GST അപേക്ഷകൾ 3 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ ഓട്ടോ അപ്രൂവൽ ലഭിക്കും. തെറ്റുകളില്ലാതെ അപേക്ഷ സമർപ്പിക്കുക. നിങ്ങൾ അപേക്ഷ നൽകാൻ തയ്യാറാണോ?',
 cap_en='Low-risk GST applications get auto-approved within 3 working days. Ensure error-free filing. Are you ready to apply?',
 cap_mg='Low-risk GST apekshakal 3 pravruthi divasathil auto approve aakum. Thattukal illathe apeksha nalkuka. Ningal ready aano?')

duo('gd108', 'nri_business', 'A', 'rooftop', 'കച്ചവടം ഇല്ലെങ്കിലും\nറിട്ടേൺ നൽകണമോ?', [('A', 'wide', 'ശ്യാമേ, ഈ മാസം കച്ചവടമൊന്നും നടന്നില്ല. എങ്കിലും റിട്ടേൺ ഫയൽ ചെയ്യണമോ?'), ('V', 'V', 'ആര്യേ, സെയിൽസ് ഒന്നുമില്ലെങ്കിൽ ഒഴിവാക്കിക്കൂടെ?'), ('A', 'A', 'ഇല്ല, കച്ചവടം ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നിർബന്ധമായി ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'വൈകിയാൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും.')],
 'നിൽ റിട്ടേൺ\nകൃത്യമായി ഫയൽ ചെയ്യൂ', topics.CTAS['gst'][0], theme='faq',
 cap_ml='കച്ചവടം ഇല്ലാത്ത മാസങ്ങളിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യേണ്ടതുണ്ട്. ലേറ്റ് ഫീ ഒഴിവാക്കാൻ സമയത്തിന് ഫയൽ ചെയ്യുക. നിങ്ങൾ റിട്ടേൺ കൃത്യമായി നൽകാറുണ്ടോ?',
 cap_en='Nil returns must be filed even during months with zero sales. Avoid late fees by filing on time. Do you file returns regularly?',
 cap_mg='Kachavadam illatha maasangalilum nil return nalkanam. Late fee ozhivakkuka. Ningal samayathinu return nalkaaraundo?')

duo('gd109', 'trader', 'B', 'classroom', 'ജി.എസ്.ടി നോട്ടീസ്\n7 ദിവസത്തിൽ മറുപടി!', [('A', 'wide', 'ആദർശേ, GST അപേക്ഷയിൽ ഓഫീസർ ഫോം REG-03 നോട്ടീസ് അയച്ചു. ഇനി എന്ത് ചെയ്യും?'), ('V', 'V', 'നിമ്മീ, മറുപടി നൽകാൻ എത്ര സമയം ലഭിക്കും?'), ('A', 'A', 'ഫോം REG-04 വഴി 7 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം.'), ('V', 'wide', 'സമയപരിധി പാലിക്കാൻ ശ്രദ്ധിക്കുക.')],
 'കൃത്യസമയത്തെ മറുപടി\nപ്രശ്നങ്ങൾ ഒഴിവാക്കും', topics.CTAS['gst'][0], theme='crm',
 cap_ml='GST REG-03 നോട്ടീസിന് 7 പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ REG-04 വഴി മറുപടി നൽകണം. സമയപരിധി പാലിച്ചില്ലെങ്കിൽ അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ അപേക്ഷയിൽ സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Reply to GST REG-03 notice via REG-04 within 7 working days. Delay might cause application rejection. Do you have queries on your application?',
 cap_mg='GST REG-03 notice vannaal 7 working daysil REG-04 vazhi marupadi nalkanam. Apeksha nirasikkappadaathirikkaan ithu sradhikkoo. Ningalkku queries undo?')
