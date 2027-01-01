# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd274', 'share_transfer', 'A', 'library', 'ഓഹരി കൈമാറ്റം കഴിഞ്ഞു പക്ഷെ ROC\nഅറിഞ്ഞോ', [('A', 'wide', 'അനൂപേ, ഓഹരികൾ കൈമാറിയ ശേഷം മറ്റ് നടപടികൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, രജിസ്റ്ററിൽ രേഖപ്പെടുത്തിയാൽ മാത്രം മതിയോ?'), ('A', 'A', 'ആർഒസി ഫയലിംഗ് കൂടി സമയത്ത് പൂർത്തിയാക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പിന്നീട് വലിയ ബുദ്ധിമുട്ടുകൾ ഉണ്ടാകും.')],
 'ഫയലിംഗ് മുടങ്ങാതിരിക്കുക\nബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കുക', topics.CTAS['cap'][1], theme='new',
 cap_ml='ഓഹരി കൈമാറ്റം നടത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? അഭിപ്രായങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What things should be kept in mind during share transfer? Comment your thoughts below.',
 cap_mg='Ohari kaimattam nadathumbol shraddikkenda karyangal enthokkeyanu?')

desk('ctk009', 'share_transfer', 'A', 'ഷെയർ കൈമാറ്റം\nരേഖകളിൽ ഇല്ലേ?', [('W', 'wide', 'സത്യം പറ, ജിതിൻ, കമ്പനിയുടെ ഷെയർ കൈമാറ്റം രേഖകളിൽ ഇല്ലെങ്കിൽ പണി കിട്ടുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ രേഖകളും രജിസ്റ്ററും കൃത്യമായി സൂക്ഷിക്കേണ്ടത് അത്യാവശ്യമാണ്.'), ('W', 'close', 'പിന്നെ എന്തൊക്കെയാണ് ഇതിൽ പ്രധാനമായും പരിശോധിക്കേണ്ടത്?'), ('K', 'panel:docs', 'ആർക്കൊക്കെ എത്ര ഷെയർ ഉണ്ടെന്ന് കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ വ്യക്തമായിരിക്കണം.'), ('K', 'panel:certificate', 'ഓരോ ഷെയർ കൈമാറ്റവും കൃത്യമായി രേഖപ്പെടുത്തുകയും ചെയ്യണം.'), ('W', 'think:laptop', 'എന്റെ ലാപ്ടോപ്പിലെ എക്സൽ ഷീറ്റ് മാത്രം പോരേ കണക്കിനായി?'), ('K', 'panel:notice', 'അതല്ല, ROC ഫയലിംഗും കമ്പനിയുടെ സ്വന്തം രേഖകളും തമ്മിൽ യോജിച്ചു പോകണം.'), ('K', 'panel:tick', 'ഇല്ലെങ്കിൽ നിക്ഷേപകർ പരിശോധിക്കുമ്പോൾ വലിയ തടസ്സങ്ങൾ ഉണ്ടാകാം.'), ('W', 'gag:papers', 'അയ്യോ, ഇതൊക്കെ നേരത്തെ നോക്കേണ്ടതായിരുന്നു!'), ('K', 'react:laugh', 'സാരമില്ല, ബാക്കി വിവരങ്ങൾ പരിശോധിച്ചു ഉടൻ ശരിയാക്കൂ.'), ('W', 'close', 'ശരി, ഞാൻ ബാക്കി കണക്കുകൾ എല്ലാം ഒന്നുഎടുത്തു നോക്കട്ടെ.')],
 'ഷെയർ രേഖകൾ\nകൃത്യമാക്കൂ', topics.CTAS['cap'][1], example='ജിതിൻ', theme='faq', opener='docs',
 cap_ml='കമ്പനിയുടെ ഷെയർ കൈമാറ്റ വിവരങ്ങളും രജിസ്റ്ററും കൃത്യമല്ലെങ്കിൽ പരിശോധനയിൽ പ്രശ്നങ്ങൾ വരാം. ക്യാപ് ടേബിൾ എങ്ങനെ ശരിയാക്കാം എന്ന് അറിയുക. കൂടുതൽ വിവരങ്ങൾക്ക് ഷെയർ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Share transfers and register records must match company filings. Comment SHARES for details.',
 cap_mg='Do you verify your share transfer records regularly?')

