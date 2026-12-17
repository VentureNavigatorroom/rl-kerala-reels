# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd078', 'notice_holder', 'B', 'office', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ പൂട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, പഴയ റിട്ടേൺ ഫയൽ ചെയ്യാൻ നോക്കി.'), ('V', 'V', 'നേഹ, പക്ഷേ ജി.എസ്.ടി പോർട്ടൽ എടുക്കുന്നില്ലല്ലോ!'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്കാകും.'), ('V', 'wide', 'പിന്നെ ആ വർഷം ഫയൽ ചെയ്യാൻ പറ്റില്ല.')],
 'മൂന്ന് വർഷം\nവലിയ കടമ്പയാണ്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ ആ വർഷം ബ്ലോക്ക് ചെയ്യും.\nകൂടുതൽ അറിയാൻ ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='The portal blocks returns after 3 years pass from the due date. Avoid delays.\nComment ACCOUNTS to learn more.',
 cap_mg='Moonnu varsham kazhinjal GST portal block aakum. Pilleru note cheyyuka.\nKooduthal ariyan ACCOUNTS enn comment cheyyoo.')

duo('acd079', 'small_trader_acc', 'A', 'metro', 'ജി.എസ്.ടി 1-ൽ തെറ്റിയാൽ പണി കിട്ടും', [('A', 'wide', 'കിരണേ, ജി.എസ്.ടി വൺ ഫയൽ ചെയ്തു കഴിഞ്ഞു.'), ('V', 'V', 'അഞ്ജലീ, ഇനി 3ബി ഫയൽ ചെയ്യാൻ നോക്കുമ്പോൾ ലോക്ക് ആയിരിക്കുന്നു.'), ('A', 'A', 'സെയിൽസ് വിവരങ്ങൾ എല്ലാം ലോക്ക് ആയിപ്പോയി.'), ('V', 'wide', 'തെറ്റ് തിരുത്താൻ ജി.എസ്.ടി വൺ എ വേണം.')],
 'വൺ ശരിയാക്കിയാൽ\n3ബി നടക്കും', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി വൺ ഫയലിലെ തെറ്റുകൾ 3ബി-യെ ബാധിക്കും. തിരുത്താൻ വൺ എ ഉപയോഗിക്കുക.\nകൂടുതൽ അറിയാൻ ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='GSTR-1 locks 3B sales figures. Fix errors in GSTR-1A first.\nComment ACCOUNTS to learn more.',
 cap_mg='GST 1-il thettiyal 3B-yil lock aakum. Shariyakkan 1A nokku.\nKooduthal ariyan ACCOUNTS enn comment cheyyoo.')
