# acc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd073', 'small_trader_acc', 'A', 'metro', 'പഴയ GST റിട്ടേൺ\nഇനി ഫയൽ ചെയ്യാൻ\nപറ്റില്ലേ?', [('A', 'wide', 'കിരണേ, പഴയ GST റിട്ടേൺ ഇപ്പോൾ ഫയൽ ചെയ്യാൻ നോക്കിയിട്ട് പറ്റുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, എത്ര കാലത്തെ ബാക്കിയുണ്ട്?'), ('A', 'A', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('V', 'wide', 'കൃത്യസമയത്ത് ഫയൽ ചെയ്തില്ലെങ്കിൽ പിന്നീട് അവസരം കിട്ടില്ല.')],
 'മൂന്ന് വർഷം\nഅവസാന പരിധി', topics.CTAS['acc'][1], theme='new',
 cap_ml='2025 ജൂലൈ മുതൽ GST പോർട്ടലിൽ പുതിയ മാറ്റം വന്നിട്ടുണ്ട്. മൂന്ന് വർഷം കഴിഞ്ഞ റിട്ടേണുകൾ പിന്നീട് ഫയൽ ചെയ്യാൻ സാധിക്കില്ല. നിങ്ങളുടെ പഴയ ഫയലിംഗുകൾ പൂർത്തിയാണോ?',
 cap_en='The GST portal now blocks returns once 3 years have passed from their due date. This change started in July 2025. Have you checked for any pending returns from the past?',
 cap_mg='Pazhaya GST return 3 varsham kazhinjal file cheyyan pattilla. July 2025 muthal portal ithu block cheyyum. Ningalude ella returnum complete aano?')

duo('acd074', 'new_company_acc', 'B', 'rooftop', 'GSTR-1-ൽ തെറ്റിയാൽ\n3B ലോക്ക്\nആകുമോ?', [('A', 'wide', 'ശ്യാമേ, GSTR-1-ൽ കൊടുത്ത സെയിൽസ് കണക്ക് 3B-യിൽ മാറ്റാൻ പറ്റുന്നില്ല.'), ('V', 'V', 'ആര്യേ, അത് ഇപ്പോൾ ഓട്ടോമാറ്റിക്കായി ലോക്ക് ആയി വരികയാണ്.'), ('A', 'A', 'എങ്കിൽ പിന്നെ തെറ്റിയ കണക്ക് എങ്ങനെ തിരുത്തും?'), ('V', 'wide', 'GSTR-1A ഉപയോഗിച്ച് 3B-ക്ക് മുൻപ് അത് തിരുത്താം.')],
 '1A വഴി\nതെറ്റുകൾ തിരുത്താം', topics.CTAS['acc'][1], theme='crm',
 cap_ml='GSTR-1 ലെ കണക്കുകൾ ഇപ്പോൾ 3B-യിൽ ലോക്ക് ആയിട്ടാണ് വരുന്നത്. എന്തെങ്കിലും മാറ്റം ഉണ്ടെങ്കിൽ GSTR-1A വഴി തിരുത്തിയ ശേഷം മാത്രമേ 3B ഫയൽ ചെയ്യാവൂ. ഈ പുതിയ രീതി ശ്രദ്ധിച്ചോ?',
 cap_en='Sales figures from GSTR-1 are now locked in GSTR-3B. Use GSTR-1A to make corrections before you proceed with the 3B filing. Did you know about this update?',
 cap_mg='GSTR-1 figures ippo 3B-yil lock aayi varum. Enthunghillum thiruthalukal undo enkil GSTR-1A vazhi pariharikkam. Ee maattam ningal sradhicho?')

duo('act077', 'small_trader_acc', 'A', 'classroom', '3 കാര്യം:\nGST റിട്ടേൺ\nതെറ്റാതിരിക്കാൻ', [('A', 'wide', 'ആദർശേ, GST റിട്ടേൺ ഫയൽ ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'നിമ്മീ, സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നൽകാൻ മറക്കരുത്.'), ('A', 'A', 'GSTR-1 കഴിഞ്ഞാൽ മാറ്റങ്ങൾ 1A വഴി തിരുത്തണം.'), ('V', 'wide', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ ഫയലിംഗ് ബ്ലോക്ക് ആകുമെന്നും ഓർക്കണം.')],
 'കൃത്യതയാണ്\nബിസിനസ് വിജയം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='നിങ്ങളുടെ GST റിട്ടേണുകൾ കൃത്യമായി ഫയൽ ചെയ്യാൻ ഈ 3 കാര്യങ്ങൾ എപ്പോഴും ശ്രദ്ധിക്കുക. കൃത്യസമയത്തെ ഫയലിംഗ് വലിയ പിഴകൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയമുണ്ടോ?',
 cap_en='Keep these 3 things in mind to ensure your GST returns are accurate and timely. Regular filing helps you avoid heavy penalties. Do you have any questions about GST?',
 cap_mg='GST returns krithyamayi file cheyyan ee 3 karyangal sradhikkuka. Samayam thettathe file cheythal penalty ozhivakkam. Ningalkku enthenghillum samshayam undo?')

desk('ack008', 'notice_holder', 'A', 'GST + ITR വൈകിയാൽ\nപൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, GST, ITR വൈകിയാൽ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ തുടർച്ചയായ 3 വർഷം വൈകിയാൽ പോർട്ടൽ ബ്ലോക്ക് ചെയ്യും.'), ('W', 'close', 'ലേറ്റ് ഫീ കൂടുതലാണോ എന്ന് ഞാൻ ഭയപ്പെടുന്നു.'), ('K', 'panel:notice', 'ഷമീർ 5 ലക്ഷത്തിൽ താഴെ വരുമാനം ഉള്ളപ്പോൾ 1,000 രൂപ നൽകി.'), ('K', 'panel:calendar', '2026-ൽ പുതിയ ഐ.ടി. നിയമം വന്നതിനാൽ സെക്ഷൻ നമ്പറുകൾ മാറി.'), ('W', 'think:docs', 'എന്റെ GSTR-3B ഡാറ്റ GSTR-1-ൽ നിന്ന് ലോക്ക് ആയിരിക്കും.'), ('K', 'panel:tick', 'GSTR-1A-ൽ തിരുത്തിയ ശേഷം മാത്രം 3B ഫയൽ ചെയ്യണം.'), ('K', 'react:laugh', 'ആശങ്കപ്പെടേണ്ട, ഇനി വരുമാനം കണക്കാക്കി ഫീ നൽകി ഓക്കേ ചെയ്യാം.')],
 'കാലം നോക്കി\nറീസ്റ്റ് ചെയ്യുക.', topics.CTAS['acc'][0], example='ഷമീർ', theme='faq', opener='warning',
 cap_ml='3 വർഷം വൈകിയാൽ GST പോർട്ടൽ ബ്ലോക്ക്. 2026-ൽ പുതിയ ഐ.ടി. നിയമം. നിങ്ങളുടെ സ്ഥിതി എങ്ങനെ?',
 cap_en='GST portal blocks after 3 years. New Income Tax Act in 2026. How is your status?',
 cap_mg='3 വർഷം വൈകിയാൽ GST പോർട്ടൽ ബ്ലോക്ക്. 2026-ൽ പുതിയ ഐ.ടി. നിയമം. നിങ്ങളുടെ സ്ഥിതി എങ്ങനെ?')

