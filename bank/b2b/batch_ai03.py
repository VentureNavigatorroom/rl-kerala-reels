# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd033', 'first_b2b_client', 'B', 'office', 'വാട്ട്\u200cസ്ആപ്പിൽ ഡീൽ ഉറപ്പിച്ചു,\nപക്ഷേ പണം തന്നില്ല!', [('A', 'wide', 'രാഹുലേ, വാട്ട്\u200cസ്ആപ്പിൽ ഓർഡർ തന്നു, ജോലി തീർത്തു.'), ('V', 'V', 'നേഹ, ഇനി പണം ചോദിക്കുമ്പോൾ അവർ തരുന്നില്ലല്ലോ.'), ('A', 'A', 'രേഖാമൂലം കരാർ ഇല്ലാതെ എന്ത് ഡീൽ?'), ('V', 'wide', 'വാട്ട്\u200cസ്ആപ്പ് ചാറ്റ് മാത്രം പോരാ ഉറപ്പിന്.')],
 'കരാർ എഴുതി ഒപ്പിടൂ,\nതർക്കങ്ങൾ ഒഴിവാക്കൂ.', topics.CTAS['b2b'][0], theme='crm',
 cap_ml='ബിസിനസ് ഡീലുകൾ വാട്ട്\u200cസ്ആപ്പിൽ മാത്രം ഒതുക്കരുത്. കൃത്യമായ കരാർ ഇല്ലാതെ വലിയ ഓർഡറുകൾ എടുക്കുന്നത് വലിയ റിസ്കാണ്. ഇത് നിങ്ങളുടെ ബിസിനസ് കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Never rely solely on WhatsApp chats for business deals. Always have a written agreement in place. Send this to someone who needs to see it.',
 cap_mg='WhatsApp chat mathram vechu business deals cheyyaruthu. Written agreement undayirikkanam. Idhu oru business friendinu send cheyyu.')

duo('bzd034', 'collab_deal', 'B', 'rooftop', 'ലാഭം പകുതി എന്ന് പറഞ്ഞു,\nകണക്ക് ആര് നോക്കും?', [('A', 'wide', 'ശ്യാമേ, കൂട്ടുകാരുമായി കൊളാബ് ചെയ്തു, പ്രശ്നം തുടങ്ങി.'), ('V', 'V', 'ആര്യേ, ആര് ഇൻവോയ്സ് ചെയ്യും എന്നതിൽ തർക്കമായി.'), ('A', 'A', 'ആദ്യം തന്നെ ആര് എന്ത് ചെയ്യണം എന്ന് എഴുതണം.'), ('V', 'wide', 'ലാഭം എങ്ങനെ വീതിക്കുമെന്നും വ്യക്തമാക്കണം.')],
 'കൊളാബ് ചെയ്യും മുൻപ്\nവ്യക്തത ഉണ്ടാക്കൂ.', topics.CTAS['b2b'][1], theme='faq',
 cap_ml='ബിസിനസ് കൊളാബറേഷനുകളിൽ ലാഭവും ചെലവും എങ്ങനെ പങ്കിടണം എന്ന് ആദ്യമേ എഴുതി വെക്കണം. ആരാണ് ഇൻവോയ്സ് നൽകേണ്ടത് എന്നതും വ്യക്തമായിരിക്കണം. ഇതിനെക്കുറിച്ച് എന്താണ് അഭിപ്രായം?',
 cap_en='Collaboration deals need clear terms on profit split and invoicing responsibilities. What is your experience with business partnerships?',
 cap_mg='Collaboration deal cheyyumbol profit split um invoicingum ethra clear aayirikkanam. Ingane oru anubhavam undo?')

duo('bzd035', 'supplier_deal', 'A', 'library', 'നാല്പതു ദിവസമായി പണം കിട്ടിയില്ലേ,\nഉദ്യം നോക്കൂ!', [('A', 'wide', 'അനൂപേ, സാധനം കൊടുത്തിട്ട് മാസങ്ങൾ കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ബയർ പണം തരാൻ വൈകിക്കുന്നു.'), ('A', 'A', 'ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ളവർക്ക് പണം വൈകാൻ പാടില്ല.'), ('V', 'wide', 'നാൽപത് ദിവസത്തിനകം പണം നൽകണം.')],
 'ഉദ്യം നമ്പർ വെക്കൂ,\nസമയത്തിന് പണം വാങ്ങൂ.', topics.CTAS['b2b'][0], theme='new',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള ചെറുകിട ബിസിനസുകാർക്ക് സാധനങ്ങൾ നൽകിയാൽ കൃത്യസമയത്ത് പണം ലഭിക്കാൻ നിയമമുണ്ട്. പരമാവധി നാൽപത് ദിവസത്തിനുള്ളിൽ പണം നൽകണം. ഈ വിവരം മറ്റുള്ളവരിലേക്കും എത്തിക്കൂ.',
 cap_en='MSME units registered under Udyam are entitled to timely payments from buyers. Share this with other business owners.',
 cap_mg='Udyam registration ulla MSME karkku samayathu panam kittan ulla avakasam undu. Idhu mattullavarkku share cheyyu.')

duo('bzd036', 'distributor_deal', 'A', 'metro', 'കേരളം മുഴുവൻ എനിക്ക്\nഡിസ്ട്രിബ്യൂഷൻ തരണം!', [('A', 'wide', 'കിരണേ, എക്സ്ക്ലൂസീവ് വേണം എന്ന് പറഞ്ഞു വലിയ വാഗ്ദാനം.'), ('V', 'V', 'അഞ്ജലീ, പക്ഷേ അവർക്ക് ടാർഗെറ്റ് തികയ്ക്കാൻ കഴിയുന്നില്ല.'), ('A', 'A', 'കാലാവധി വെക്കാതെ എക്സ്ക്ലൂസീവ് കൊടുക്കരുത്.'), ('V', 'wide', 'സമയം വെച്ച് കരാർ ഉണ്ടാക്കണം.')],
 'കാലാവധി ഇല്ലാത്ത\nഎക്സ്ക്ലൂസീവ് വേണ്ട.', topics.CTAS['b2b'][1], theme='crm',
 cap_ml='ഡിസ്ട്രിബ്യൂട്ടർക്ക് എക്സ്ക്ലൂസീവ് അധികാരം നൽകുമ്പോൾ കൃത്യമായ കാലാവധിയും ടാർഗെറ്റും വെക്കണം. ഇല്ലെങ്കിൽ ബിസിനസ് വളർച്ചയെ അത് ബാധിക്കും. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Giving exclusive distribution rights without a time limit or sales target can hurt your business growth. What do you think?',
 cap_mg='Exclusive distribution rights kodukkumbol time limitum targetum vekkunnathu nannayirikkum. Ithatte patti enthu karuthunnu?')

duo('bzd037', 'corporate_vendor', 'A', 'beach', 'വലിയ കമ്പനിയുടെ വെണ്ടർ ഫോം\nപൂരിപ്പിക്കുമ്പോൾ!', [('A', 'wide', 'നിഖിലേ, വലിയ കമ്പനിയുമായി ഡീൽ ഉറപ്പിച്ചു.'), ('V', 'V', 'ദിവ്യേ, അവർ തന്ന ഫോമിൽ ഉദ്യം നമ്പർ ചോദിക്കുന്നു.'), ('A', 'A', 'ടിഡിഎസ് പിടിക്കുന്നത് എന്തിനാണെന്ന് സംശയമായി.'), ('V', 'wide', 'എല്ലാ രേഖകളും കൃത്യമായി നൽകണം.')],
 'വെണ്ടർ ഫോം തരും മുൻപ്\nരേഖകൾ പരിശോധിക്കൂ.', topics.CTAS['b2b'][0], theme='faq',
 cap_ml='വലിയ കമ്പനികളിൽ വെണ്ടർ ആയി രജിസ്റ്റർ ചെയ്യുമ്പോൾ ഉദ്യം നമ്പർ, ജിഎസ്ടി, ടിഡിഎസ് വിവരങ്ങൾ എന്നിവ കൃത്യമായി നൽകേണ്ടതുണ്ട്. ഇത് ബിസിനസ് ഇടപാടുകൾ സുതാര്യമാക്കാൻ സഹായിക്കും.',
 cap_en='Registering as a vendor with large companies requires proper documentation like GST and Udyam details. Are your papers ready?',
 cap_mg='Large companiesil vendor aayi register cheyyumbol GSTyum Udyamum ottum thettathe kodukkanam. Ithu nalla practices aanu.')

duo('bzd038', 'collab_deal', 'A', 'classroom', 'ആശയങ്ങൾ പങ്കിടും മുൻപ്\nഇത് ചെയ്യണം!', [('A', 'wide', 'ആദർശേ, പുതിയ പ്രോജക്റ്റിനായി വേറെ കമ്പനിയെ കണ്ടു.'), ('V', 'V', 'നിമ്മീ, നമ്മുടെ ആശയങ്ങൾ ഒക്കെ പറഞ്ഞു കൊടുത്തു.'), ('A', 'A', 'പെട്ടെന്ന് അവരും അതേ പണി തുടങ്ങി.'), ('V', 'wide', 'മുൻപ് എൻഡിഎ ഒപ്പിടണമായിരുന്നു.')],
 'രഹസ്യങ്ങൾ സൂക്ഷിക്കാൻ\nഎൻഡിഎ ഒപ്പിടൂ.', topics.CTAS['b2b'][1], theme='new',
 cap_ml='മറ്റൊരു സ്ഥാപനവുമായി പുതിയ ആശയങ്ങളോ ഡേറ്റയോ പങ്കിടുന്നതിന് മുൻപ് നോൺ ഡിസ്\u200cക്ലോഷർ അഗ്രീമെന്റ് അഥവാ എൻഡിഎ ഒപ്പിട്ടു വാങ്ങുന്നത് വിവരങ്ങളുടെ സുരക്ഷയ്ക്ക് നല്ലതാണ്.',
 cap_en='Always sign an NDA before sharing sensitive ideas or business data with potential partners. Do you use NDAs in your talks?',
 cap_mg='Ideas share cheyyum munpu NDA sign cheyyunnathu nallathu aanu. Ningal idhu cheyharundo?')
