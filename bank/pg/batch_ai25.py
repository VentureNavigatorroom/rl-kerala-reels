# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd121', 'proprietor_pg', 'B', 'office', 'കടയുടെ പാനും ബാങ്കും വേറെ പേര്\nഗേറ്റ്വേ കിട്ടാൻ ബുദ്ധിമുട്ടാകും', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ പേയ്മെന്റിന് അപേക്ഷിച്ചു.'), ('V', 'V', 'നേഹ, ബാങ്ക് അക്കൗണ്ട് പേര് മാറിയോ?'), ('A', 'A', 'പാനും ബാങ്കും ഒരേ പേരിൽ വേണം.'), ('V', 'wide', 'വിവരങ്ങൾ ഒത്തുനോക്കിയാൽ പെട്ടെന്ന് കിട്ടും.')],
 'പേര് മാറുന്നത്\nപണിയാകും കൂട്ടുകാരാ', topics.CTAS['pg'][0], theme='crm',
 cap_ml='ഓൺലൈൻ പേയ്മെന്റ് ഗേറ്റ്വേ എടുക്കുമ്പോൾ പാനും ബാങ്ക് അക്കൗണ്ടും ഒരേ പേരിൽ ആയിരിക്കണം.',
 cap_en='Make sure your PAN and bank account names match when applying for a payment gateway.',
 cap_mg='Online payment gateway edukkumbol PANum bank accountum ore peryil ayirikkanam.')

duo('pgd122', 'new_company_pg', 'A', 'library', 'കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റ്വേ\nഎടുക്കാൻ ഏത് രേഖ വേണം', [('A', 'wide', 'അനൂപേ, കമ്പനി രജിസ്ട്രേഷൻ കഴിഞ്ഞു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി ഗേറ്റ്വേ കിട്ടാൻ എന്തൊക്കെ വേണം?'), ('A', 'A', 'ഇൻകോർപ്പറേഷൻ രേഖയും പാനും വേണം.'), ('V', 'wide', 'ബോർഡ് തീരുമാനവും ഒപ്പം വെക്കണം.')],
 'രേഖകൾ എല്ലാം\nഒരുമിച്ച് കരുതുക', topics.CTAS['pg'][1], theme='faq',
 cap_ml='പുതിയ കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റ്വേ എടുക്കാൻ ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en='Let us check the documents needed to get a payment gateway for a new company.',
 cap_mg='Puthiya companykku payment gateway edukkan avasyamaya rekhakal enthokkeyanennu nokkam.')

duo('pgd123', 'online_seller_pg', 'B', 'rooftop', 'വെബ്സൈറ്റ് പോളിസി പേജുകൾ ഇപ്പോൾ\nഗേറ്റ്വേ ചോദിക്കാറുണ്ടോ', [('A', 'wide', 'ശ്യാമേ, പോളിസി പേജ് ഉണ്ടാക്കാൻ നോക്കി.'), ('V', 'V', 'ആര്യേ, അത് ഇപ്പോഴും നിർബന്ധമാണോ?'), ('A', 'A', 'ചില ഗേറ്റ്വേകൾ ചോദിക്കാറില്ല.'), ('V', 'wide', 'എങ്കിലും വിവരങ്ങൾ കൃത്യമായി നൽകുക.')],
 'മാറ്റങ്ങൾ അറിഞ്ഞ്\nമുോട്ട് പോവുക', topics.CTAS['pg'][0], theme='new',
 cap_ml='പേയ്മെന്റ് ഗേറ്റ്വേകൾ വെബ്സൈറ്റ് പോളിസി പേജുകളുടെ കാര്യത്തിൽ വരുത്തിയ മാറ്റങ്ങൾ അറിയാമോ?',
 cap_en='Do you know the changes payment gateways have made regarding website policy pages?',
 cap_mg='Payment gateways website policy pagesinte karyathil varuthiya mattangal arinjamo?')

duo('pgd124', 'app_founder_pg', 'B', 'metro', 'ഡയറക്ടർ വിദേശത്താണെങ്കിൽ ഗേറ്റ്വേ\nഅപേക്ഷ എങ്ങനെ ഒപ്പിടും', [('A', 'wide', 'കിരണേ, ഡയറക്ടർ നാട്ടിൽ ഇല്ല.'), ('V', 'V', 'അഞ്ജലീ, ഗേറ്റ്വേ ഫോം ആര് ഒപ്പിടും?'), ('A', 'A', 'അധികാരപ്പെടുത്തൽ രേഖ ഉപയോഗിക്കാം.'), ('V', 'wide', 'ബോർഡ് തീരുമാനം ഇതിന് വേണം.')],
 'ശരിയായ രേഖകൾ\nസമയം ലാഭിക്കും', topics.CTAS['pg'][1], theme='crm',
 cap_ml='കമ്പനി ഡയറക്ടർ വിദേശത്തായിരിക്കുമ്പോൾ ഗേറ്റ്വേ അപേക്ഷകളിൽ എങ്ങനെ ഒപ്പിടണം?',
 cap_en='How to sign gateway applications when the company director is abroad?',
 cap_mg='Company director videshathayirikkumbol gateway abpekshakalil engane oppidanam?')

duo('pgd125', 'service_pro_pg', 'A', 'home', 'വീഡിയോ കെവൈസി വൈകാൻ കാരണം\nഎന്താണെന്ന് അറിയാമോ', [('A', 'wide', 'അരുണേ, വീഡിയോ കോൾ ചെയ്തു നോക്കി.'), ('V', 'V', 'സ്നേഹേ, അവർ വീണ്ടും രേഖ ചോദിച്ചു.'), ('A', 'A', 'വ്യക്തത കുറവുള്ള രേഖകൾ ആകും.'), ('V', 'wide', 'യഥാർത്ഥ പാൻ കാർഡ് തന്നെ കാണിക്കുക.')],
 'വ്യക്തതയുള്ള രേഖകൾ\nവേഗത്തിൽ നടക്കും', topics.CTAS['pg'][0], theme='faq',
 cap_ml='വീഡിയോ കെവൈസി ചെയ്യുമ്പോൾ എന്തൊക്കെ ശ്രദ്ധിക്കണം എന്ന് നോക്കാം.',
 cap_en='Let us check what to keep in mind while doing video KYC.',
 cap_mg='Video KYC cheyyumbol enthokkey ശ്രദ്ധikkanam ennu nokkam.')

duo('pgt126', 'proprietor_pg', 'B', 'classroom', '3 കാര്യം: ഗേറ്റ്വേ കെവൈസി\nവേഗത്തിൽ പൂർത്തിയാക്കാൻ', [('A', 'wide', 'ആദർശേ, കെവൈസി പലതവണ തടസ്സപ്പെടുന്നു.'), ('V', 'V', 'നിമ്മീ, എന്താണ് പ്രധാന പ്രശ്നം?'), ('A', 'A', 'പേരും നമ്പറും ഒത്തുപോകാത്തതാണ്.'), ('V', 'wide', 'എല്ലാ രേഖകളിലും ഒരേ വിവരം നൽകുക.')],
 'കൃത്യമായ വിവരങ്ങൾ\nതടസ്സങ്ങൾ ഒഴിവാക്കും', topics.CTAS['pg'][1], theme='tip',
 cap_ml='ഗേറ്റ്വേ കെവൈസി എളുപ്പത്തിൽ പൂർത്തിയാക്കാൻ ശ്രദ്ധിക്കേണ്ട മൂന്ന് കാര്യങ്ങൾ.',
 cap_en='Three things to keep in mind to complete gateway KYC easily.',
 cap_mg='Gateway KYC eluppathil poorthiyakkan shraddhikkanam moonnu karyangal.')

duo('pgd127', 'new_company_pg', 'A', 'gym', 'പുതിയ കമ്പനിക്ക് പേയ്മെന്റ് ഗേറ്റ്വേ\nഈ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ജസ്റ്റിനേ, പുതിയ കമ്പനി തുടങ്ങി.'), ('V', 'V', 'റിയാ, ഗേറ്റ്വേ കിട്ടാൻ വൈകുന്നുണ്ടോ?'), ('A', 'A', 'യുബിഒ വിവരങ്ങൾ നൽകേണ്ടി വരും.'), ('V', 'wide', 'ഉടമസ്ഥരുടെ കണക്ക് കൃത്യമാക്കുക.')],
 'ബിസിനസ് തുടങ്ങുന്ന\nകൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ', topics.CTAS['pg'][0], theme='crm',
 cap_ml='പുതിയ കമ്പനിയുമായി മുന്നോട്ട് പോകുന്ന സുഹൃത്തിന് ഈ വിവരം അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this information to your friend who is moving forward with a new company.',
 cap_mg='Puthiya companyyumayi munnottu pouna suhruthin ee vivaram ayachu kodukku.')

