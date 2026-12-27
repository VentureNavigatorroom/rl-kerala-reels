# nda: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ndd180', 'freelancer_nda', 'A', 'office', 'പരസ്യമായ കാര്യത്തിന് എൻഡിഎ\nഒപ്പിട്ടാൽ കോടതിയിൽ നിലനിൽക്കുമോ?', [('A', 'wide', 'രാഹുലേ, ഇന്റർനെറ്റിൽ ഉള്ള വിവരത്തിന് എൻഡിഎ ബാധകമല്ല.'), ('V', 'V', 'നേഹ, എന്താ ഇത്? എവിടെയും കിട്ടുന്ന വിവരമല്ലേ?'), ('A', 'A', 'രഹസ്യമായി സൂക്ഷിക്കേണ്ട വിവരങ്ങൾ മാത്രം മതി.'), ('V', 'wide', 'പബ്ലിക്കായ കാര്യങ്ങൾക്ക് എൻഡിഎ ഇല്ല.')],
 'വ്യക്തത വേണം\nനിയമം അതാണ്', topics.CTAS['nda'][0], theme='faq',
 cap_ml='ഇന്റർനെറ്റിൽ കിട്ടുന്ന വിവരങ്ങൾക്ക് എൻഡിഎ ബാധകമല്ല. രഹസ്യ വിവരങ്ങൾ മാത്രം ഇതിൽ ഉൾപ്പെടുത്തുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Public information cannot be protected using an NDA. Only confidential data is covered under the law.',
 cap_mg='Internet-il kittunna vivarangalkku NDA badhakamalla. Rahasya vivarangal mathram ithil ulpeduthuka.')

duo('ndd181', 'agency_client', 'A', 'home', 'പരസ്പരമുള്ള എൻഡിഎ എന്തുകൊണ്ട്\nനല്ലതാണ്?', [('A', 'wide', 'അരുണേ, ക്ലയന്റിന് മാത്രമാണോ എൻഡിഎ വേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, ഞങ്ങളുടെ വിവരങ്ങളും സുരക്ഷിതമായിരിക്കില്ലേ?'), ('A', 'A', 'പരസ്പരമുള്ള എൻഡിഎ വഴി രണ്ടുപേരുടെയും ഡാറ്റ സുരക്ഷിതം.'), ('V', 'wide', 'രണ്ട് ഭാഗത്തിനും സംരക്ഷണം ഉറപ്പാക്കാം.')],
 'ഇരുവശവും സേഫ്\nബിസിനസ് സുരക്ഷിതം', topics.CTAS['nda'][1], theme='crm',
 cap_ml='പരസ്പരമുള്ള എൻഡിഎ വഴി രണ്ട് ഭാഗത്തിന്റെയും വിവരങ്ങൾ സുരക്ഷിതമായിരിക്കും. നിങ്ങളുടെ ബിസിനസിൽ ഇത് ഉപയോഗിക്കാറുണ്ടോ?',
 cap_en="Mutual NDAs protect both parties' confidential information equally. Always check who is protected.",
 cap_mg='Parasparamulla NDA vazhi randu bhagathinteyum vivarangal surakshithamayirikkum. Ningalude business-il ithu upayogikkarundo?')

duo('ndd182', 'founder_pitching', 'B', 'rooftop', 'ഇൻവെസ്റ്റർമാർ ആദ്യഘട്ടത്തിൽ\nഎൻഡിഎ ഒപ്പിടാറില്ലേ?', [('A', 'wide', 'ശ്യാമേ, എന്റെ ഐഡിയ പറയാം, പക്ഷെ എൻഡിഎ ഒപ്പിടണം.'), ('V', 'V', 'ആര്യേ, പല ഇൻവെസ്റ്റർമാരും ഈ ഘട്ടത്തിൽ ഒപ്പിടില്ല.'), ('A', 'A', 'കാരണം അവർക്ക് സമാനമായ ആശയങ്ങൾ കാണാം.'), ('V', 'wide', 'അതുകൊണ്ട് പിച്ച് ഘട്ടത്തിൽ ഇത് ബുദ്ധിമുട്ടാണ്.')],
 'ഐഡിയ മാത്രം\nകൊടുക്കരുത്', topics.CTAS['nda'][0], theme='new',
 cap_ml='പല ഇൻവെസ്റ്റർമാരും പിച്ച് ഘട്ടത്തിൽ എൻഡിഎ ഒപ്പിടാൻ തയ്യാറാകാറില്ല. ഈ സാഹചര്യത്തിൽ നിങ്ങൾ എന്ത് ചെയ്യും?',
 cap_en='Many investors refuse to sign NDAs during the early pitch stage. Plan your presentation accordingly.',
 cap_mg='Pala investor-marum pitch ghattathil NDA oppidan thayarakarilla. Ee സാഹചര്യത്തിൽ നിങ്ങൾ എന്ത് ചെയ്യും?')

duo('ndd183', 'vendor_supplier', 'A', 'library', 'എൻഡിഎയിൽ കാലാവധി ഇല്ലെങ്കിൽ\nഎത്ര കാലം ബാധകം?', [('A', 'wide', 'അനൂപേ, ഈ എൻഡിഎ എത്ര വർഷത്തേക്ക് ഉള്ളതാണ്?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇതിൽ കാലാവധി കൃത്യമായി എഴുതിയിട്ടില്ല.'), ('A', 'A', 'കാലാവധി വ്യക്തമാക്കാത്തത് നിയമപരമായി പ്രശ്നമാകും.'), ('V', 'wide', 'കൃത്യമായ തീയതി ചേർക്കാൻ ശ്രദ്ധിക്കുക.')],
 'കാലാവധി വേണം\nകരാർ കൃത്യമാകണം', topics.CTAS['nda'][1], theme='faq',
 cap_ml='എൻഡിഎ കരാറുകളിൽ കൃത്യമായ കാലാവധി ഉണ്ടായിരിക്കണം. നിങ്ങളുടെ കരാറുകൾ എങ്ങനെയാണ് തയ്യാറാക്കുന്നത്?',
 cap_en='An NDA must explicitly state its duration to avoid legal confusion later.',
 cap_mg='NDA kararukalil krithyaya kalavadhi undayirikkum. Ningalude kararukal enganeyanu thayarakkunnathu?')

desk('ndk012', 'founder_pitching', 'A', 'NDA ഒപ്പിടാത്ത ഇൻവെസ്റ്റർക്ക്\nഐഡിയ പറഞ്ഞാൽ പൂട്ടുമോ?', [('W', 'wide', 'സത്യം പറ, NDA ഒപ്പിടാത്ത ഇൻവെസ്റ്റർക്ക് ഐഡിയ കൊടുത്താൽ ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ മിക്ക ഇൻവെസ്റ്റർമാരും പിച്ച് സ്റ്റേജിൽ NDA ഒപ്പിടാറില്ല എന്നതാണ് സത്യം.'), ('W', 'close', 'അപ്പോൾ എന്റെ ഐഡിയ അവർ എടുത്താലോ?'), ('K', 'panel:idea', 'പ്രശാന്ത് ചെയ്തതുപോലെ നീ സീക്രട്ട് പറയാതെ ഐഡിയ പ്രസന്റ് ചെയ്യുക.'), ('K', 'panel:shield', 'അവൻ ഔട്ട്\u200cലൈൻ മാത്രം കാണിച്ചു, ബാക്കി രഹസ്യമാക്കി വെച്ചു.'), ('W', 'think:docs', 'പിന്നീട് സീരിയസ് ആകുമ്പോൾ NDA ഒപ്പിടാമോ?'), ('K', 'panel:signature', 'അതെ, ചർച്ചകളിൽ സ്റ്റാമ്പ് പേപ്പറിൽ ഡ്രാഫ്റ്റ് ചെയ്ത NDA ഒപ്പിടാം.'), ('K', 'panel:bank', 'ഇന്ത്യയിൽ ഇത് കോടതിയിൽ നിയമപരമായി നിലനിൽക്കും.'), ('W', 'gag:papers', 'അപ്പോൾ വിവരങ്ങൾ ശ്രദ്ധിച്ചു പങ്കുവെക്കണം!'), ('K', 'wide', 'നിയമവശങ്ങൾ അറിഞ്ഞു വേണം ബിസിനസ് രഹസ്യങ്ങൾ കൈമാറാൻ.'), ('W', 'close', 'ഇനി കാര്യങ്ങൾ കൃത്യമായി ചെയ്യാം.')],
 'ഐഡിയ പറയാം\nരഹസ്യങ്ങൾ സൂക്ഷിക്കാം', topics.CTAS['nda'][0], example='പ്രശാന്ത്', theme='faq', opener='idea',
 cap_ml='ഇൻവെസ്റ്റർമാർ ആദ്യ ചർച്ചയിൽ NDA ഒപ്പിടാൻ തയ്യാറായെന്നു വരില്ല. പ്രശാന്ത് ചെയ്തതുപോലെ ബിസിനസ് രഹസ്യങ്ങൾ വെളിപ്പെടുത്താതെ ഐഡിയ അവതരിപ്പിക്കുക. പിന്നീട് മാത്രം സ്റ്റാമ്പ് പേപ്പറിൽ NDA ഒപ്പിടുക. സംശയമുണ്ടോ?',
 cap_en="Many investors don't sign NDAs at the initial pitch stage. Like Prashanth, present your idea without revealing core secrets. Sign a properly drafted NDA on stamp paper during serious discussions. Any doubts?",
 cap_mg='Pitching stage-ൽ NDA നിർബന്ധമാണോ? ഇൻവെസ്റ്റർമാർ ഒപ്പിടാൻ മടിച്ചാൽ എന്ത് ചെയ്യണം? NDA എന്ന് കമന്റ് ചെയ്യൂ.')

