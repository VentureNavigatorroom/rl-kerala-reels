# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd261', 'notice_holder', 'B', 'home', 'ജി.എസ്.ടി ജി.എസ്.ടി.ആർ വൺ ലോക്ക്\nചെയ്യും', [('A', 'wide', 'അരുണേ, ജി.എസ്.ടി.ആർ വണ്ണിലെ വിവരങ്ങൾ ലോക്ക് ആകുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് ജി.എസ്.ടി.ആർ ത്രീ ബിയെ നേരിട്ട് ബാധിക്കും.'), ('A', 'A', 'തെറ്റുകൾ ഉണ്ടെങ്കിൽ ജി.എസ്.ടി.ആർ വൺ എയിൽ തിരുത്തണം.'), ('V', 'wide', 'ത്രീ ബി ഫയൽ ചെയ്യും മുൻപ് ഇത് പരിശോധിക്കുക.')],
 'തെറ്റുകൾ തിരുത്തൂ\nപിഴവുകൾ ഒഴിവാക്കൂ', topics.CTAS['acc'][1], theme='faq',
 cap_ml='ജി.എസ്.ടി.ആർ വണ്ണിലെ വിവരങ്ങൾ ലോക്ക് ആകുന്നതിന് മുൻപ് തെറ്റുകൾ തിരുത്തുക. ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='GSTR-1 locks sales figures for 3B. Fix errors in GSTR-1A first. Comment ACCOUNTS.',
 cap_mg='GSTR-1-ile vivarangal lock aakunnu munpu thettukal thiruthuka. Comment ACCOUNTS.')

duo('act262', 'freelancer_itr', 'A', 'metro', '3 കാര്യം: ഐ.ടി.ആർ ലേറ്റ് ഫീ', [('A', 'wide', 'കിരണേ, ഐ.ടി.ആർ വൈകിയാൽ പിഴ നൽകേണ്ടി വരും.'), ('V', 'V', 'അഞ്ജലീ, വരുമാനത്തിന്റെ അടിസ്ഥാനത്തിലാണ് ലേറ്റ് ഫീ.'), ('A', 'A', 'ചിലർക്ക് ആയിരം രൂപ വരെ പിഴ വരാം.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഫയൽ ചെയ്താൽ ഇത് ഒഴിവാക്കാം.')],
 'സമയത്തിന് ഫയൽ ചെയ്യൂ\nപിഴ ഒഴിവാക്കൂ', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ഐ.ടി.ആർ വൈകി ഫയൽ ചെയ്താൽ വരുന്ന ലേറ്റ് ഫീയെക്കുറിച്ച് അറിയുക. ITR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Know about the late fees for delayed ITR filings. Comment ITR.',
 cap_mg='ITR vaiki file cheythaal varunna late fee-ye kurichu arikayuka. Comment ITR.')

duo('acd263', 'small_trader_acc', 'B', 'beach', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ\nബ്ലോക്ക്', [('A', 'wide', 'നിഖിലേ, പഴയ റിട്ടേണുകൾ നൽകാൻ വൈകിയോ?'), ('V', 'V', 'ദിവ്യേ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ആകും.'), ('A', 'A', 'പിന്നീട് ആ റിട്ടേൺ നൽകാൻ സാധിക്കില്ല.'), ('V', 'wide', 'കുടിശ്ശികകൾ സമയത്ത് തീർക്കുക.')],
 'പോർട്ടൽ ബ്ലോക്ക് ഒഴിവാക്കാൻ\nറിട്ടേണുകൾ നൽകൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജി.എസ്.ടി പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും. ഇത് ശ്രദ്ധിക്കുക. ACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='The portal blocks returns after three years from the due date. Comment ACCOUNTS.',
 cap_mg='Moonnu varsham kazhinjaal portal return block cheyyum. Comment ACCOUNTS.')

duo('acd264', 'small_trader_acc', 'A', 'office', 'ജി.എസ്.ടി നിരക്കുകൾ മാറിയത് അറിഞ്ഞോ?', [('A', 'wide', 'രാഹുലേ, കഴിഞ്ഞ സെപ്റ്റംബറിൽ നിരക്കുകൾ മാറിയിരുന്നു.'), ('V', 'V', 'നേഹ, ചില വസ്തുക്കളുടെ നിരക്കുകൾ മാറിയത് ശ്രദ്ധിക്കണം.'), ('A', 'A', 'ബില്ലിംഗ് നടത്തുമ്പോൾ പുതിയ നിരക്കുകൾ ഉപയോഗിക്കുക.'), ('V', 'wide', 'പഴയ നിരക്കിൽ ബിൽ നൽകിയാൽ പ്രശ്നമാകും.')],
 'പുതിയ നിരക്കുകൾ\nബില്ലുകളിൽ ചേർക്കൂ', topics.CTAS['acc'][1], theme='new',
 cap_ml='ജി.എസ്.ടി നിരക്കുകളിൽ വന്ന മാറ്റങ്ങൾ അനുസരിച്ച് ബില്ലുകൾ നൽകുക. ഈ റീൽ പുതിയ കട തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Update your billing with the revised GST rates. Send this reel to a friend starting a business.',
 cap_mg='GST nirakkukalil vanna mattangal anuserichu billukal nalkuka. Send this reel to your friend starting a business.')

