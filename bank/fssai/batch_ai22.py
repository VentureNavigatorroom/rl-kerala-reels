# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd129', 'cloud_kitchen', 'B', 'office', 'രണ്ട് കിച്ചൺ ഉണ്ടെങ്കിൽ രണ്ട് ലൈസൻസ്\nവേണോ?', [('A', 'wide', 'രാഹുലേ, ഒരു കെട്ടിടത്തിൽ ഒരു ലൈസൻസ് മാത്രം പോരെ?'), ('V', 'V', 'നേഹ, അല്ല, ഓരോ യൂണിറ്റിനും പ്രത്യേകം വേണം.'), ('A', 'A', 'ഒരു പ്രിൻസസിന് ഒരു FSSAI ലൈസൻസ്.'), ('V', 'wide', 'വ്യത്യസ്ത സ്ഥലങ്ങളിലെ അടുക്കളകൾക്ക് ഇത് ബാധകമാണ്.')],
 'ഓരോ യൂണിറ്റിനും\nപ്രത്യേകം ലൈസൻസ് വേണം.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='രണ്ട് സ്ഥലത്ത് കിച്ചൺ ഉണ്ടെങ്കിൽ FSSAI ലൈസൻസ് എങ്ങനെ എടുക്കണം? പുതിയ യൂണിറ്റ് തുടങ്ങുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ടത്.',
 cap_en='Running multiple kitchens? Know how FSSAI licensing works for each individual premises.',
 cap_mg='Randu sthalathu kitchen undel FSSAI license engane edukkanam? Pudhiya unit thudangumbol arinjirikendathu.')

duo('fst130', 'packaged_food', 'B', 'library', '3 കാര്യം: FSSAI റിസ്ക് അധിഷ്ഠിത\nപരിശോധന', [('A', 'wide', 'അനൂപേ, എല്ലാ കടകളിലും ഒരേ പോലെയാണോ പരിശോധന?'), ('V', 'V', 'ഗ്രീഷ്മേ, അല്ല, നിയമപാലനം നോക്കിയാണ് ഇത്.'), ('A', 'A', 'കൃത്യമായി നിയമങ്ങൾ പാലിക്കുന്നവർക്ക് പരിശോധന കുറവായിരിക്കും.'), ('V', 'wide', 'സുതാര്യമായ പ്രവർത്തനങ്ങൾ ബിസിനസിന് എപ്പോഴും ഗുണം ചെയ്യും.')],
 'നിയമങ്ങൾ പാലിച്ചാൽ\nപരിശോധനകൾ എളുപ്പമാകും.', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='FSSAI റിസ്ക് അധിഷ്ഠിത പരിശോധന എങ്ങനെ പ്രവർത്തിക്കുന്നു എന്ന് അറിയാമോ? ഈ 3 കാര്യം ശ്രദ്ധിക്കൂ.',
 cap_en='How does risk-based FSSAI inspection work? Keep these key points in mind for your business.',
 cap_mg='FSSAI risk adisthitha parisodhana engane pravarthikkunnu ennu ariyamo? ee 3 karyam ശ്രദ്ധിക്കൂ.')

duo('fsd131', 'home_baker', 'A', 'home', 'വെള്ളത്തിന്റെ പരിശോധന എല്ലാ വർഷവും\nവേണോ?', [('A', 'wide', 'അരുണേ, കേക്കിൽ ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കണം എന്ന് കേട്ടു.'), ('V', 'V', 'സ്നേഹേ, അത് ഓരോ സാമ്പത്തിക വർഷവും ചെയ്യേണ്ടതാണ്.'), ('A', 'A', 'മുനിസിപ്പൽ വെള്ളമാണെങ്കിൽ ബിൽ സൂക്ഷിച്ചാൽ മതി.'), ('V', 'wide', 'സ്വകാര്യ സ്രോതസ്സ് ആണെങ്കിൽ കൃത്യമായ പരിശോധനാ റിപ്പോർട്ട് വേണം.')],
 'വെള്ളത്തിന്റെ ഗുണനിലവാരം\nകൃത്യമായി ഉറപ്പാക്കണം.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ഭക്ഷ്യ ഉൽപന്നങ്ങളിൽ ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കേണ്ടത് എങ്ങനെയെന്ന് അറിയാമോ?',
 cap_en='Do you know the testing requirements for water used in food preparation? Check this out.',
 cap_mg='Food productsil upayogikkunna vellam parishodിക്കേണ്ടathu enganeyennu ariyamo?')

duo('fsd132', 'cafe_owner', 'B', 'classroom', 'ഹൈജീൻ റേറ്റിംഗ് എങ്ങനെ ലഭിക്കും?', [('A', 'wide', 'ആദർശേ, കഫേകളിൽ കാണുന്ന സ്മൈലി റേറ്റിംഗ് എങ്ങനെ കിട്ടും?'), ('V', 'V', 'നിമ്മീ, അംഗീകൃത ഓഡിറ്റ് ഏജൻസി വഴി പരിശോധന നടത്തണം.'), ('A', 'A', 'സ്ഥാപനത്തിലെ ശുചിത്വ നിലവാരം അനുസരിച്ചാണ് റേറ്റിംഗ്.'), ('V', 'wide', 'ഇത് രണ്ട് വർഷത്തേക്ക് സാധുതയുള്ളതാണ്.')],
 'ശുചിത്വം പാലിച്ചാൽ\nനല്ല റേറ്റിംഗ് സ്വന്തമാക്കാം.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='കഫേകളിലെയും റെസ്റ്റോറന്റുകളിലെയും ഹൈജീൻ റേറ്റിംഗ് എന്താണെന്ന് അറിയാമോ?',
 cap_en='Want to know how hygiene ratings work for cafes and restaurants? Read this quick guide.',
 cap_mg='Cafeyalileyum restaurantukalileyum hygiene rating enthanennu ariyamo?')

duo('fsd134', 'cloud_kitchen', 'A', 'hospital', 'ഫോം ഡി-വൺ ആരെല്ലാം ഫയൽ ചെയ്യണം?', [('A', 'wide', 'ജോസഫേ, എല്ലാ ഫുഡ് ബിസിനസുകാരും വാർഷിക റിട്ടേൺ നൽകേണ്ടതുണ്ടോ?'), ('V', 'V', 'ലക്ഷ്മീ, എല്ലാവർക്കും ഇത് ബാധകമല്ല.'), ('A', 'A', 'ലൈസൻസുള്ള നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും നൽകിയാൽ മതി.'), ('V', 'wide', 'ചെറിയ രജിസ്ട്രേഷൻ ഉള്ളവർക്കും ചില്ലറ വ്യാപാരികൾക്കും ഇത് വേണ്ട.')],
 'ആരെല്ലാമാണ് റിട്ടേൺ നൽകേണ്ടത്\nഎന്ന് കൃത്യമായി മനസ്സിലാക്കുക.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='FSSAI വാർഷിക റിട്ടേൺ ആരെല്ലാം ഫയൽ ചെയ്യണം? ആശയക്കുഴപ്പം മാറ്റാം.',
 cap_en='Who needs to file the annual FSSAI return? Clear up your doubts right away.',
 cap_mg='FSSAI varshika return arellan file cheyyanam? Ashayakuzhappam mattam.')

