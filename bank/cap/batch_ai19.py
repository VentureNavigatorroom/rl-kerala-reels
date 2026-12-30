# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd204', 'pre_round', 'A', 'office', 'ആര്ക്ക് എത്ര ഷെയർ എന്ന് കമ്പനിക്ക്\nഅറിയാമോ?', [('A', 'wide', 'രാഹുലേ, എന്റെ കമ്പനിയിൽ ആർക്കൊക്കെ എത്ര ഓഹരികൾ ഉണ്ട് എന്ന് കൃത്യമായി അറിയണം.'), ('V', 'V', 'നേഹ, അത് അറിയാൻ എന്ത് രേഖയാണ് പരിശോധിക്കേണ്ടത്?'), ('A', 'A', 'കമ്പനിയുടെ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് ആണ് ആ വിവരം നൽകുന്നത്.'), ('V', 'wide', 'ഓഹരി ഉടമകളുടെ വിവരങ്ങൾ ആ രേഖയിൽ കൃത്യമായി ഉണ്ടായിരിക്കണം.')],
 'കണക്കുകൾ കൃത്യമാക്കൂ\nപ്രശ്നങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['cap'][0], theme='crm',
 cap_ml='കമ്പനിയുടെ ഓഹരി വിവരങ്ങൾ അറിയാൻ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ് നോക്കൂ. ആർക്കൊക്കെ എത്ര ഷെയർ ഉണ്ട് എന്ന് പരിശോധിക്കൂ. ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Check the register of members to know who owns what shares in the company. Comment CAPTABLE.',
 cap_mg='Kompaniyude share விவரങ്ങൾ ariyan register of members nokku. Captable ennu comment cheyyu.')

duo('ctd206', 'founder_split', 'A', 'home', 'ഓരോ പുതിയ റൗണ്ടിലും ഷെയർ ശതമാനം\nകുറയുമോ?', [('A', 'wide', 'അരുണേ, പുതിയ നിക്ഷേപകർ വരുമ്പോൾ ഞങ്ങളുടെ ഓഹരി ശതമാനം കുറയുന്നു.'), ('V', 'V', 'സ്നേഹേ, ഇത് സാധാരണ സംഭവിക്കുന്ന കാര്യമാണോ?'), ('A', 'A', 'ഓരോ പുതിയ നിക്ഷേപവും വരുമ്പോൾ നിലവിലെ ഓഹരികൾ ഡൈല്യൂട്ട് ചെയ്യപ്പെടും.'), ('V', 'wide', 'ഇത് എല്ലാവരുടെയും ഓഹരി ശതമാനത്തെ ബാധിക്കും.')],
 'ഡൈല്യൂഷൻ അറിയൂ\nകണക്കുകൾ നോക്കൂ', topics.CTAS['cap'][0], theme='faq',
 cap_ml='പുതിയ നിക്ഷേപങ്ങൾ വരുമ്പോൾ ഓഹരികളിൽ ഉണ്ടാകുന്ന മാറ്റങ്ങൾ അറിയൂ. ക്യാപ് ടേബിൾ എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Understand changes in share percentages when new investments arrive. Comment CAPTABLE.',
 cap_mg='Puthiya nishepangal varumbol share-kalil undakunna mattangal ariyoo. Captable ennu comment cheyyu.')

toon('ctx16', 'share_transfer', 'B', {'A': 'ഫാത്തിമ', 'B': 'അമ്മാവൻ', 'C': 'ഷഹീൻ'}, 'ഷെയർ കൈമാറ്റം ചെയ്തോ?\nരേഖകൾ തയ്യാറാണോ?', [('A', 'അമ്മാവൻ അേഭ, നമ്മൾ ഷെയർ കൈമാറ്റം ചെയ്ത ശേഷം എന്തൊക്കെ കാര്യങ്ങളാണ് ചെയ്യേണ്ടത്?'), ('B', 'ഫാത്തിമേ, ഷെയർ കൈമാറ്റം രേഖകളിൽ കൃത്യമായി ചേർക്കണം, പിന്നെ ROC-യിലും അറിയിക്കണം.'), ('A', 'അതെങ്ങനെയാണ് ചെയ്യുന്നത്? ഏതൊക്കെ രേഖകളാണ് ഇതിനായി നമ്മൾ സൂക്ഷിക്കേണ്ടത്?'), ('B', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ മാറ്റങ്ങൾ രേഖപ്പെടുത്തുക, ഡീമാറ്റ് ചട്ടങ്ങൾ പാലിക്കുകയും വേണം.')],
 {'title': 'ഷെയർ കൈമാറ്റം', 'rows': [('രേഖപ്പെടുത്തൽ', 'രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സ്'), ('അറിയിപ്പ്', 'ROC പോർട്ടൽ'), ('നിയമം', 'ഡീമാറ്റ് ചട്ടങ്ങൾ')], 'total': ('ആകെ', 'കൃത്യമായ രേഖകൾ')},
 ['ഷെയർ കൈമാറ്റം രജിസ്റ്ററിൽ രേഖപ്പെടുത്തുക.', 'ROC-ൽ ആവശ്യമായ വിവരങ്ങൾ നൽകുക.'],
 'ഷെയർ കൈമാറ്റം കൃത്യമായി\nനടത്തിയാൽ, പിന്നീട് പ്രശ്നങ്ങൾ\nഒഴിവാക്കാം.', topics.CTAS['cap'][1], mentor='B', series='ഫാത്തിമയുടെ ഷെയർ കണക്ക്', ep=16, next='അടുത്ത അറിവുകളുമായി വീണ്ടും വരാം.', scene='office', theme='faq',
 cap_ml='ഫാത്തിമയുടെ ഷെയർ കണക്ക്, എപ്പിസോഡ് 16: ഷെയർ കൈമാറ്റം ചെയ്ത ശേഷം ചെയ്യേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. കമ്പനിയുടെ രേഖകളിൽ ഇത് കൃത്യമായി ചേർക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. അടുത്ത എപ്പിസോഡ് മിസ്സ് ചെയ്യാതിരിക്കാൻ ഫോളോ ചെയ്യുക.',
 cap_en='Fatimas Share Accounts, episode 16: Learn what to record after a share transfer. Keep your company documents updated. Comment your questions below, and follow for the next episode.',
 cap_mg='Fatimas Share Accounts, episode 16: Share transfer kazhinjal enthellam cheyyanam ennariyuka. Comment cheyyoo, follow cheyyoo.')

desk('ctk006', 'founder_split', 'A', 'ഓഹരി കൈമാറ്റം രേഖകളിൽ\nഇല്ലെങ്കിൽ പണി കിട്ടുമോ?', [('W', 'wide', 'സത്യം പറ, ഓഹരി കൈമാറ്റം രേഖകളിൽ ഇല്ലെങ്കിൽ പണി കിട്ടുമോ?'), ('K', 'react:mouth', 'തീർച്ചയായും, ഇൻവെസ്റ്റർ വരുമ്പോൾ ഇത് വലിയ പ്രശ്നമാകും.'), ('W', 'close', 'ഞങ്ങൾ തമ്മിലുള്ള വാക്കിന് വിലയില്ലേ, എഴുത്ത് വേണമോ?'), ('K', 'panel:docs', 'വാക്കുകൾ മാത്രം പോരാ, രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സിൽ ഇത് വ്യക്തമായി ചേർക്കണം.'), ('K', 'panel:scale', 'അഞ്ജന തന്റെ കമ്പനിയിലെ ഓഹരി മാറ്റങ്ങളെല്ലാം കൃത്യമായി രേഖപ്പെടുത്തി.'), ('W', 'think:search', 'എക്സൽ ഷീറ്റ് മാത്രം പോരേ കണക്ക് സൂക്ഷിക്കാൻ, എന്തെങ്കിലും കുഴപ്പമുണ്ടോ?'), ('K', 'panel:certificate', 'എക്സൽ മാത്രം പോരാ, ആർഒസി ഫയലിംഗും കമ്പനി രേഖകളും ഒത്തുപോകണം.'), ('K', 'panel:shield', 'ഡ്യൂ ഡിലിജൻസ് സമയത്ത് ഈ പൊരുത്തക്കേടുകൾ പെട്ടെന്ന് കണ്ടെത്താം.'), ('W', 'gag:shake', 'ഇത് നേരത്തെ അറിയാൻ വൈകിപ്പോയല്ലോ, ഇനി എന്ത് ചെയ്യും?'), ('K', 'wide', 'തുടക്കത്തിൽ തന്നെ രേഖകൾ കൃത്യമാക്കുകയാണ് ഏറ്റവും നല്ല വഴി.'), ('W', 'close', 'ശരി, ഞാൻ ഉടൻ രജിസ്റ്റർ പരിശോധിച്ച് രേഖകൾ ശരിയാക്കാം.')],
 'രേഖകൾ കൃത്യമാക്കുക\nപ്രശ്നങ്ങൾ ഒഴിവാക്കുക', topics.CTAS['cap'][1], example='അഞ്ജന', theme='faq', opener='notice',
 cap_ml='കമ്പനി ഓഹരികളും രേഖകളും തമ്മിലുള്ള പൊരുത്തക്കേടുകൾ എങ്ങനെ ഒഴിവാക്കാമെന്ന് അഞ്ജന മനസ്സിലാക്കുന്നു. ക്യാപ് ടേബിൾ സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്ത് സംശയമുണ്ട്?',
 cap_en='Understand why your cap table must match official company records before investors arrive.',
 cap_mg='ക്യാപ് ടേബിളിൽ എന്താണ് നിങ്ങളുടെ സംശയം? കമന്റ് ചെയ്യൂ.')

