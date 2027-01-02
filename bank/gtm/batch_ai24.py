# gtm: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('jmd148', 'first_customers', 'B', 'office', 'ആർക്കാണ് ആദ്യം വിൽക്കേണ്ടത്\nഎന്നറിയാതെ നിൽക്കുന്നുവോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ സാധനം ഇറക്കി, എല്ലാവർക്കും കൊടുത്തു നോക്കി.'), ('V', 'V', 'നേഹ, ആരും തിരിച്ചു വാങ്ങിയില്ലേ?'), ('A', 'A', 'ആദ്യം ഒരേ ഒരു വിഭാഗത്തിന് മാത്രം നൽകി നോക്കൂ.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ആദ്യം ഒരാളെ കണ്ടെത്തൂ\nപിന്നെ വിപണി പിടിക്കാം', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ആർക്കാണ് ആദ്യം വിൽക്കേണ്ടത് എന്ന് നോക്കാം.',
 cap_en='Target your first customers precisely.',
 cap_mg='Aarkkanu adhyam vilkhendathu ennu nokku.')

duo('jmd149', 'local_shop_gtm', 'B', 'library', 'എല്ലാ വഴികളിലൂടെയും പരസ്യം ചെയ്ത്\nപണം കളയുന്നുവോ?', [('A', 'wide', 'അനൂപേ, കട തുറന്ന ഉടനെ എല്ലാത്തിലും പരസ്യം കൊടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നിട്ടും കസ്റ്റമർ വന്നില്ലേ?'), ('A', 'A', 'ഒരു പ്രധാന ചാനൽ മാത്രം ആദ്യം തിരഞ്ഞെടുക്കൂ.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഒരു ചാനൽ നോക്കൂ\nഫലം കാണാം', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ഏത് ചാനൽ ആദ്യം നോക്കണം എന്ന് അറിയാം.',
 cap_en='Choose the right channel first.',
 cap_mg='Oru channel mathram adhyam nokku.')

duo('jmd151', 'b2b_service_gtm', 'A', 'hospital', 'ആദ്യത്തെ വിൽപ്പന നടത്തുന്നതിൽ\nബുദ്ധിമുട്ട് നേരിടുന്നുവോ?', [('A', 'wide', 'ജോസഫേ, ആദ്യം തന്നെ വലിയ സെയിൽസ് ടീമിനെ വെച്ചു.'), ('V', 'V', 'ലക്ഷ്മീ, ആളുകൾക്ക് ഉൽപ്പന്നം മനസ്സിലായില്ലേ?'), ('A', 'A', 'സ്ഥാപകൻ തന്നെ നേരിട്ട് വിറ്റ് അനുഭവം നേടണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'നേരിട്ട് വിൽക്കൂ\nവഴികൾ പഠിക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ആദ്യ വിൽപ്പന എങ്ങനെയെന്ന് നോക്കാം.',
 cap_en='Founder-led sales build the script.',
 cap_mg='Adhyam directayi vilkkanu thudangoo.')

duo('jmd152', 'distributor_route', 'B', 'beach', 'നാട്ടിലെ കടകളിൽ സാധനം വെക്കാൻ എന്ത്\nചെയ്യണം?', [('A', 'wide', 'നിഖിലേ, കടകളിൽ സാധനം വെച്ചു, പക്ഷേ ആരും തിരിഞ്ഞു നോക്കിയില്ല.'), ('V', 'V', 'ദിവ്യേ, കടക്കാർക്ക് വേണ്ട ലാഭം കിട്ടിയോ?'), ('A', 'A', 'ഗൂഗിൾ പ്രൊഫൈലും ലോക്കൽ ലിസ്റ്റും ഉപയോഗിക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ലോക്കൽ കസ്റ്റമറെ നേടൂ\nവളർച്ച തുടങ്ങൂ', topics.CTAS['gtm'][0], theme='faq',
 cap_ml='ലോക്കൽ കടകളിൽ സാധനം എത്തിക്കാം.',
 cap_en='Launch in local shops effectively.',
 cap_mg='Local shop launch eppadi ennariyu.')

duo('jmd153', 'first_customers', 'A', 'classroom', 'പിച്ച് ഡെക്കിൽ ജി.ടി.എം. സ്ലൈഡ്\nവെക്കാൻ വിഷമമാണോ?', [('A', 'wide', 'ആദർശേ, ബാങ്കിൽ കൊടുത്ത പ്രൊജക്റ്റ് റിപ്പോർട്ട് തിരിച്ചുവന്നു.'), ('V', 'V', 'നിമ്മീ, വിപണിയിലെ പദ്ധതി വ്യക്തമല്ലേ?'), ('A', 'A', 'ആർക്കാണ് വിൽക്കുന്നത് എന്ന് കൃത്യമായി എഴുതണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വ്യക്തമായ പ്ലാൻ\nബാങ്കിന് വേണം', topics.CTAS['gtm'][0], theme='new',
 cap_ml='റിപ്പോർട്ടിൽ ജി.ടി.എം. ചേർക്കാം.',
 cap_en='Include GTM in your pitch deck.',
 cap_mg='Pitch deckil GTM slaidu venam.')

duo('jmt154', 'local_shop_gtm', 'B', 'metro', '3 കാര്യം: പുതിയ ബിസിനസ് വിപണിയിൽ\nഇറക്കുമ്പോൾ', [('A', 'wide', 'കിരണേ, ആദ്യം ആരാണ് കസ്റ്റമർ എന്ന് കണ്ടെത്തുക.'), ('V', 'V', 'അഞ്ജലീ, പിന്നീട് ഒരു പ്രധാന ചാനൽ മാത്രം തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'അവസാനം കണക്കുകൾ കൃത്യമായി പരിശോധിക്കുക.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ശരിയായ വഴി\nവിജയം തരും', topics.CTAS['gtm'][1], theme='tip',
 cap_ml='വിപണിയിൽ ഇറങ്ങാൻ മൂന്ന് കാര്യങ്ങൾ.',
 cap_en='Three steps to launch successfully.',
 cap_mg='Moonnu karyangal marketil irangumbol.')

desk('jmk007', 'distributor_route', 'A', 'കച്ചവടം നടന്നു,\nലാഭം കാണുന്നില്ലേ?', [('W', 'wide', 'ഡിസ്ട്രിബ്യൂട്ടർ വഴി സാധനം വിറ്റു, കയ്യിൽ ലാഭമില്ല. ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ വിലയിടുമ്പോൾ പാർട്ണർമാരുടെ ലാഭം നീ കണക്കാക്കിയോ?'), ('W', 'close', 'ഞാൻ കുറഞ്ഞ വിലയ്ക്കാണ് കൊടുത്തത്. അവർക്ക് ലാഭം കിട്ടണ്ടേ?'), ('K', 'panel:bakery', 'ഫിദ ചെയ്തത് നോക്കൂ. അവൾ കടക്കാരന്റെയും ഡിസ്ട്രിബ്യൂട്ടറുടെയും മാർജിൻ മാറ്റിവെച്ചു.'), ('W', 'think:laptop', 'അതായത് വിലയിൽ നിന്ന് പുറകോട്ട് കണക്കാക്കണം എന്നാണോ?'), ('K', 'panel:split', 'അതെ. വിൽക്കുന്ന വിലയിൽ നിന്ന് കടക്കാരുടെ വിഹിതം കുറയ്ക്കണം.'), ('K', 'panel:warning', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? സാധനം വിൽക്കുന്നുണ്ട് പക്ഷേ ലാഭമില്ലാത്ത അവസ്ഥ?'), ('W', 'gag:shake', 'ഞാൻ വെറുതെ കൊടുക്കുകയായിരുന്നു! കണക്ക് ആകെ തെറ്റി.'), ('K', 'react:laugh', 'ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.'), ('W', 'close', 'നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, ഞങ്ങൾ മറുപടി തരാം.')],
 'മാർജിൻ നോക്കി വിലയിടൂ\nബിസിനസ് ലാഭത്തിലാക്കൂ', topics.CTAS['gtm'][0], example='ഫിദ', theme='faq', opener='delivery',
 cap_ml='ഡിസ്ട്രിബ്യൂട്ടർമാർക്കും കടകൾക്കും കൃത്യമായ ലാഭം നൽകാതെ മാർക്കറ്റിൽ പിടിച്ചുനിൽക്കാൻ കഴിയില്ല. നിങ്ങളുടെ പ്രൈസിംഗ് രീതി ശരിയാണോ? സംശയങ്ങൾ കമന്റ് ചെയ്യൂ, ഞങ്ങൾ മറുപടി നൽകാം.',
 cap_en='Are you calculating distributor and shop margins correctly? Pricing should work back from the MRP. Comment your questions about GTM strategy and we will answer.',
 cap_mg='Distributor margins krithyamano? Pricing MRP-yil ninnu thodanganam. Ningalkku ithil enthu samshyamundelumm comment cheyyoo.')

screen('jms001', 'b2b_service_gtm', 'A', 'സീനിയർ മാനേജരെ കണ്ടു.\nഓർഡറില്ല.', [({'t': 'chat', 'name': 'Rahul T.', 'msgs': [[0, 'Ask HR first'], [1, 'HR said ask Finance']]}, 'സീനിയർ മാനേജരെ കണ്ടു സംസാരിച്ചെങ്കിലും തീരുമാനം എടുക്കാൻ ആളില്ല.'), ({'t': 'docs', 'title': 'B2B Pitch', 'items': ['Proposal.pdf', 'Deck.pdf'], 'who': ['Manager', 'HR'], 'q': 'Who decides?'}, 'ആഴ്ചകൾ കഴിഞ്ഞ് ചോദിക്കുമ്പോഴാണ് യഥാർത്ഥ തീരുമാനം എടുക്കുന്നയാളെ കാണാത്ത വിവരം അറിയുന്നത്.'), ({'t': 'sheet', 'title': 'Leads Sheet', 'cols': ['Company', 'Role', 'Status'], 'rows': [['TechCorp', 'Manager', 'Pending'], ['Alpha', 'HR', 'No reply']], 'mark': 0, 'empty': []}, 'ആർക്കാണ് കൃത്യമായി വിൽക്കുന്നത് എന്ന് വ്യക്തമായ ജി.ടി.എം പ്ലാൻ ഇല്ലാത്തതാണ് തെറ്റ്.'), ({'t': 'notify', 'title': 'B2B Pipeline', 'items': [['Followup', '3 weeks past', '0 Closed']]}, 'ഇതുപോലെ ബി2ബി സെയിൽസിൽ സമയം നഷ്ടപ്പെടുന്നത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?'), ({'t': 'title', 'text': 'ഇതിന് ഞങ്ങളുടെ\nകയ്യിൽ പരിഹാരമുണ്ട്'}, 'ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്.')],
 'വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ബി2ബി വിപണിയിൽ തീരുമാനം എടുക്കുന്നയാളെ കണ്ടെത്താൻ ബുദ്ധിമുട്ടുന്നുണ്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Struggling to reach the right decision-maker in your B2B sales? We have a solution for this. Call or WhatsApp us.',
 cap_mg='B2B sales-il decision maker-e kandethan pattunnille? Ithinu njangalude kayyil pariharamund. Vilikkoo allenkil WhatsApp cheyyoo.')
