# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd165', 'small_trader_acc', 'A', 'metro', 'കട പൂട്ടിയിട്ടും\nGST നമ്പർ നാട്ടിൽ\nബാക്കിയാണോ?', [('A', 'wide', 'കിരണേ, കട പൂട്ടിയെങ്കിലും ജിഎസ്ടി രജിസ്ട്രേഷൻ കാൻസൽ ചെയ്തില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇനി ഇതിന്റെ പേരിൽ എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('A', 'A', 'റിട്ടേൺ നൽകിയില്ലെങ്കിൽ വലിയ തുക പിഴ വരാൻ സാധ്യതയുണ്ട്.'), ('V', 'wide', 'പ്രവർത്തനം നിർത്തിയാൽ ഉടൻ ജിഎസ്ടി ക്യാൻസൽ ചെയ്യുക.')],
 'കട പൂട്ടിയാൽ മാത്രം പോരാ,\nനമ്പർ ക്യാൻസൽ ചെയ്യണം', topics.CTAS['acc'][1], theme='faq',
 cap_ml='കട പൂട്ടിയാൽ മാത്രം പോരാ, ജിഎസ്ടി നമ്പർ ക്യാൻസൽ ചെയ്യണം. അല്ലാത്തപക്ഷം റിട്ടേൺ വീഴ്ചയ്ക്ക് പിഴ വരും. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="Closing the shop isn't enough, cancel your GST number too. Otherwise, penalties will pile up. Comment your doubts below.",
 cap_mg='Kada pootiyal mathram pora, GST number cancel cheyanam. Allathapaksham return veechakku pizha varum. Ningalude samshayangal comment cheyoo.')

duo('acd166', 'notice_holder', 'A', 'library', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ\nGST പോർട്ടൽ കിട്ടില്ല\nസൂക്ഷിക്കുക', [('A', 'wide', 'അനൂപേ, പഴയ ജിഎസ്ടി റിട്ടേണുകൾ പിന്നീട് ഫയൽ ചെയ്യാമെന്ന് കരുതുന്നുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ആ വഴി ബ്ലോക്ക് ചെയ്യും.'), ('A', 'A', 'പിന്നെ ആ വർഷത്തെ റിട്ടേൺ നൽകാൻ ഒരിക്കലും കഴിയില്ല.'), ('V', 'wide', 'കാലതാമസം ഒഴിവാക്കി കൃത്യസമയത്ത് തന്നെ ഫയൽ ചെയ്യുക.')],
 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ,\nപോർട്ടൽ ബ്ലോക്കാകും', topics.CTAS['acc'][1], theme='new',
 cap_ml='മൂന്ന് വർഷം കഴിഞ്ഞാൽ ജിഎസ്ടി പോർട്ടൽ പഴയ റിട്ടേണുകൾക്കായി കിട്ടില്ല. സമയബന്ധിതമായി ഫയലുകൾ തീർക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='After three years, the GST portal blocks old filings. Complete your pending returns on time. Comment below.',
 cap_mg='Moonu varsham kazhinjal GST portal pazhaya returnukalkayi kittilla. Samayabandhithamayi file cheyuka. Ningalude samshayangal comment cheyoo.')

duo('act169', 'small_trader_acc', 'B', 'home', '3 കാര്യം:\nബില്ലുകൾ സൂക്ഷിക്കുമ്പോൾ\nഇത് ഓർക്കുക', [('A', 'wide', 'അരുണേ, ബിസിനസ് കണക്കുകൾ സൂക്ഷിക്കുമ്പോൾ ചെറിയ ബില്ലുകൾ കളയാറുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, വരുമാനവും ചെലവുകളും കൃത്യമായി രേഖപ്പെടുത്തണം.'), ('A', 'A', 'ഓരോ ചെറിയ രസീതും അക്കൗണ്ടിൽ ഉൾപ്പെടുത്തേണ്ടതുണ്ട്.'), ('V', 'wide', 'വ്യക്തമായ കണക്കുകൾ ഭാവിയിൽ വലിയ ഗുണം ചെയ്യും.')],
 'എല്ലാ ബില്ലുകളും സൂക്ഷിക്കുക,\nകണക്കുകൾ കൃത്യമാക്കുക', topics.CTAS['acc'][1], theme='tip',
 cap_ml='ബിസിനസ് അക്കൗണ്ടുകൾ സൂക്ഷിക്കുമ്പോൾ എല്ലാ ബില്ലുകളും കൃത്യമായി ഉൾപ്പെടുത്തുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Keep every receipt and maintain accurate business accounts. Comment your questions below.',
 cap_mg='Business accountukal sookshikkumbol ella billukalum kruthyamayi ulppaduthuka. Ningalude samshayangal comment cheyoo.')

duo('acd170', 'small_trader_acc', 'A', 'office', 'ജിഎസ്ടി നിരക്കുകൾ\nമാറിയതറിഞ്ഞോ?\nശ്രദ്ധിക്കുക', [('A', 'wide', 'രാഹുലേ, പഴയ ജിഎസ്ടി നിരക്കുകൾ അനുസരിച്ചാണോ ബില്ലുകൾ നൽകുന്നത്?'), ('V', 'V', 'നേഹ, ഇത് പരിശോധിച്ചില്ലെങ്കിൽ വലിയ നഷ്ടം വന്നേക്കാം.'), ('A', 'A', 'പുതിയ നിരക്കുകൾ അനുസരിച്ച് ബില്ലിംഗ് സോഫ്റ്റ്\u200cവെയർ മാറ്റുക.'), ('V', 'wide', 'സ്ഥാപനത്തിലെ എല്ലാ കണക്കുകളും നിയമപ്രകാരം നടത്തുക.')],
 'ബിസിനസ് സുഗമമാക്കാൻ,\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['acc'][1], theme='crm',
 cap_ml='പുതിയ ജിഎസ്ടി നിരക്കുകൾ അനുസരിച്ച് ബില്ലിംഗ് ക്രമീകരിക്കുക. പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='Update billing according to new GST rates. Send this reel to a friend starting a business.',
 cap_mg='Puthiya GST nirakkukal anusarichu billing kramീകരിക്കuka. Puthiya business thudanguna suhruthinu ee reel ayachu kodukkoo.')
