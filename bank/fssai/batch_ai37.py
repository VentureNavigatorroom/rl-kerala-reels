# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd212', 'cloud_kitchen', 'A', 'office', 'കമ്പ്യൂട്ടറൈസ്ഡ് പരിശോധനയിൽ\nലൈസൻസ് ഉള്ളവർക്ക്\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'രാഹുലേ, പരിശോധനകളുടെ എണ്ണം എന്തിന്റെ അടിസ്ഥാനത്തിലാണ്?'), ('V', 'V', 'നേഹ, ഇൻസ്പെക്ഷൻ എപ്പോഴും ഒരേപോലെയാണോ നടക്കുന്നത്?'), ('A', 'A', 'കമ്പനിയുടെ റെക്കോർഡുകൾ പരിശോധിച്ചാണ് ഇത്.'), ('V', 'wide', 'കൃത്യമായി നിയമം പാലിക്കുന്നവർക്ക് പരിശോധന കുറവായിരിക്കും.')],
 'നിയമം പാലിച്ചാൽ\nപരിശോധന കുറയും', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='എഫ്.എസ്.എസ്.എ.ഐ പരിശോധന എങ്ങനെയാണ് നടക്കുന്നത്? കൃത്യമായി നിയമങ്ങൾ പാലിക്കുന്ന സ്ഥാപനങ്ങൾക്ക് പരിശോധനകൾ കുറവായിരിക്കും. നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='How does risk-based inspection work under FSSAI? Compliant businesses face fewer checks. Drop your questions below.',
 cap_mg='FSSAI inspection enganeyanu nadakkunnathu? Niyamam palikkunnavarkku parishodhana kuravayi nikkam. Commentsil chodyangal chodhikku.')

duo('fst213', 'packaged_food', 'A', 'library', '3 കാര്യം:\nവെള്ളം ഉപയോഗിക്കുമ്പോൾ\nശ്രദ്ധിക്കേണ്ടവ', [('A', 'wide', 'അനൂപേ, ഉൽപ്പന്നത്തിൽ ഉപയോഗിക്കുന്ന വെള്ളം പരിശോധിക്കാറുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, മുൻസിപ്പാലിറ്റി വെള്ളമാണെങ്കിൽ ബിൽ മതിയോ?'), ('A', 'A', 'ബിൽ ഉണ്ടെങ്കിൽ പ്രത്യേകം ടെസ്റ്റ് വേണ്ടതില്ല.'), ('V', 'wide', 'സ്വകാര്യ സ്രോതസ്സ് ആണെങ്കിൽ ഒരു വർഷത്തിനകം ടെസ്റ്റ് ചെയ്യണം.')],
 'വെള്ളത്തിന്റെ ഗുണനിലവാരം\nവർഷത്തിലൊരിക്കൽ ഉറപ്പാക്കണം', topics.CTAS['fssai'][0], theme='tip',
 cap_ml='ഭക്ഷ്യ ഉൽപ്പന്നങ്ങളിൽ ഉപയോഗിക്കുന്ന വെള്ളത്തിന്റെ പരിശോധന എപ്പോഴൊക്കെ വേണം? മുനിസിപ്പൽ സപ്ലൈ ആണെങ്കിൽ ബിൽ സൂക്ഷിച്ചാൽ മതി. കൂടുതൽ അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='What are the water testing rules for food businesses? Municipal supply with bills needs no test. Comment your thoughts.',
 cap_mg='Food businessil vellam use cheyyumpol ariyendath enthellanu? Municipal supply bill undengil test venda. Commentsil ariyikku.')

duo('fsd215', 'spice_exporter', 'B', 'hospital', 'നിർമ്മാണ യൂണിറ്റുകൾ\nകൈവശം സൂക്ഷിക്കേണ്ട\nപ്രധാന രേഖകൾ', [('A', 'wide', 'ജോസഫേ, സ്റ്റോക്ക് സൂക്ഷിക്കുമ്പോൾ എന്ത് നിയമമാണ് പാലിക്കേണ്ടത്?'), ('V', 'V', 'ലക്ഷ്മീ, പഴയ സ്റ്റോക്ക് ആദ്യം വിൽക്കുന്ന രീതിയാണോ?'), ('A', 'A', 'ആദ്യം വരുന്ന സ്റ്റോക്ക് ആദ്യം നൽകുന്ന രീതിയാണ് വേണ്ടത്.'), ('V', 'wide', 'ഈ നിയമങ്ങൾ നിർമ്മാതാക്കൾ മാത്രമാണ് പാലിക്കേണ്ടത്.')],
 'നിർമ്മാതാക്കൾ മാത്രം\nഈ രീതി പാലിക്കണം', topics.CTAS['fssai'][0], theme='faq',
 cap_ml='ഭക്ഷ്യ ഉൽപ്പന്ന നിർമ്മാതാക്കൾ പാലിക്കേണ്ട സ്റ്റോക്ക് റൊട്ടേഷൻ നിയമങ്ങൾ എന്തൊക്കെയാണ്? കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുക. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What stock rotation rules apply to food manufacturers? FIFO and FEFO rules explained. Drop your questions below.',
 cap_mg='Manufacturers palikkenda stock rules enthellanu? FIFO, FEFO niyamangal enthanenn ariyan commentsil chodyangal chodhikku.')

duo('fsd216', 'home_baker', 'B', 'beach', 'ഒരു കെട്ടിടത്തിൽ\nരണ്ട് യൂണിറ്റ്\nതുടങ്ങിയാലോ?', [('A', 'wide', 'നിഖിലേ, ഒരേ കെട്ടിടത്തിൽ പുതിയ യൂണിറ്റ് തുടങ്ങിയാൽ എന്ത് ചെയ്യണം?'), ('V', 'V', 'ദിവ്യേ, പഴയ ലൈസൻസ് തന്നെ പുതിയതിനും ഉപയോഗിക്കാമോ?'), ('A', 'A', 'ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് വേണം.'), ('V', 'wide', 'ഒരു പ്രിമിസസിന് ഒരു ലൈസൻസ് എന്നാണു ചട്ടം.')],
 'ഓരോ യൂണിറ്റിനും\nప్రత్యേകം ലൈസൻസ് വേണം', topics.CTAS['fssai'][0], theme='crm',
 cap_ml='ഒരു കെട്ടിടത്തിൽ പുതിയ യൂണിറ്റ് കൂടി തുടങ്ങിയാൽ ലൈസൻസ് എങ്ങനെ എടുക്കണം? ഓരോ യൂണിറ്റിനും പ്രത്യേകം ലൈസൻസ് വേണം. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Do you need a separate licence for a second kitchen in the same building? Each unit needs its own. Drop your questions below.',
 cap_mg='Oru buildingil randam unit thudangiyal licence veno? Ovvoru unitinum separate licence venam. Commentsil chodyangal chodhikku.')

duo('fsd217', 'cloud_kitchen', 'B', 'classroom', 'പുതിയ ഉൽപ്പന്നം\nവിൽക്കുന്നതിന് മുൻപ്\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'ആദർശേ, ബിസിനസ്സിൽ പുതിയ ഉൽപ്പന്നം ചേർക്കാൻ എന്ത് വേണം?'), ('V', 'V', 'നിമ്മീ, നേരത്തെയുള്ള ലൈസൻസിൽ ഇത് മാറ്റങ്ങൾ വരുത്താമോ?'), ('A', 'A', 'ഫോസ്കോസ് പോർട്ടൽ വഴി അപേക്ഷ നൽകണം.'), ('V', 'wide', 'ലൈസൻസിൽ ചേർത്ത ശേഷം മാത്രമേ ഉൽപ്പന്നം നിർമ്മിക്കാവൂ.')],
 'ലൈസൻസിൽ ചേർത്ത ശേഷം\nമാത്രം നിർമ്മിക്കുക', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='പുതിയ ഉൽപ്പന്നങ്ങൾ വിപണിയിലിറക്കുന്നതിന് മുൻപ് ലൈസൻസിൽ എന്ത് മാറ്റങ്ങൾ വരുത്തണം? മോഡിഫിക്കേഷൻ അപേക്ഷ നൽകുക. കൂടുതൽ അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How do you add new products to your existing food licence? Modification on FoSCoS is required. Comment FOOD.',
 cap_mg='Puthiya products licenceil engane add cheyyam? Modification application nalkanam. FOOD enn comment cheyyu.')
