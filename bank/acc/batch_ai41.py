# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd191', 'small_trader_acc', 'B', 'library', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ\nറിട്ടേൺ നൽകാൻ\nപറ്റുമോ?', [('A', 'wide', 'അനൂപേ, പഴയ റിട്ടേണുകൾ ബാക്കിയുണ്ട്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി എപ്പോൾ വേണമെങ്കിലും കൊടുക്കാമല്ലോ?'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ആകും.'), ('V', 'wide', 'കാലാവധി കഴിയുന്നതിന് മുൻപ് തീർക്കുക.')],
 'കാലാവധി കഴിഞ്ഞാൽ\nപോർട്ടൽ ബ്ലോക്ക് ആകും', topics.CTAS['acc'][1], theme='faq',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ പഴയ ജി.എസ്.ടി റിട്ടേൺ നൽകാൻ പറ്റില്ല. ഈ നിയമം അറിഞ്ഞിരുന്നോ?',
 cap_en='You cannot file returns after three years pass from the due date. Are your accounts up to date?',
 cap_mg='Moonu varsham kazhinjal pazhaya return nalkan pattilla. Ithu sradhikkuka.')

duo('acd194', 'notice_holder', 'B', 'metro', 'ജി.എസ്.ടി നോട്ടീസ്\nവന്നാൽ എന്ത് ചെയ്യും?', [('A', 'wide', 'കിരണേ, കണക്കുകളിൽ ചെറിയൊരു വ്യത്യാസം വന്നു.'), ('V', 'V', 'അഞ്ജലീ, അതുകൊണ്ട് വലിയ പ്രശ്നം ഉണ്ടാകുമോ?'), ('A', 'A', 'കൃത്യസമയത്ത് മറുപടി നൽകിയില്ലെങ്കിൽ ബുദ്ധിമുട്ടാകും.'), ('V', 'wide', 'ഓരോ രേഖയും സൂക്ഷിച്ചു വെക്കുക.')],
 'രേഖകൾ കൃത്യമായി\nസൂക്ഷിക്കുക', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ജി.എസ്.ടി നോട്ടീസ് ലഭിച്ചാൽ എന്ത് ചെയ്യണം? കണക്കുകൾ കൃത്യമായി സൂക്ഷിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കൂ.',
 cap_en='Got a GST notice? Keeping proper records helps avoid major compliance issues.',
 cap_mg='GST notice vannal enthu cheyyanam? Rekhakal ksookshikkuka.')
