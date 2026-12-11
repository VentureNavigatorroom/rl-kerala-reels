# nri: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd120', 'gulf_returnee', 'B', 'beach', 'രണ്ട് വർഷം ഗൾഫിൽ കഴിഞ്ഞവർക്ക്\nനാട്ടിൽ ഒരു അവസരം', [('A', 'wide', 'നിഖിലേ, ഗൾഫിൽ നിന്ന് പാക്കപ്പ് ചെയ്ത് വന്നതാണ്, നാട്ടിൽ എന്തെങ്കിലും തുടങ്ങണം.'), ('V', 'V', 'ദിവ്യേ, എന്നാൽ NORKA വഴി NDPREM ലോണിന് ശ്രമിച്ചു നോക്കിക്കൂടേ?'), ('A', 'A', 'അതിന് രണ്ട് വർഷമെങ്കിലും അവിടെ ജോലി ചെയ്ത പ്രവാസി ആയിരിക്കണം.'), ('V', 'wide', 'തിരിച്ചു വന്നവർക്ക് ബാങ്ക് വഴി ലോൺ എടുക്കാൻ ഈ സ്കീം സഹായിക്കും.')],
 'നാട്ടിൽ ബിസിനസ് തുടങ്ങാൻ\nNDPREM നോക്കാം', topics.CTAS['nri'][1], theme='new',
 cap_ml='രണ്ട് വർഷമെങ്കിലും പ്രവാസിയായിരുന്നവർക്ക് നാട്ടിൽ സ്വന്തമായി ബിസിനസ് തുടങ്ങാൻ NORKA വഴി സഹായം ലഭിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയാമോ? സംശയങ്ങൾ ഉണ്ടെങ്കിൽ ചോദിക്കൂ.',
 cap_en='Keralites who returned after at least 2 years abroad can apply for business support through NORKA NDPREM. Do you know the eligibility? Comment your doubts.',
 cap_mg='Randu varshamengilum pravasi ayirunnavarkku naattil business thudangan NORKA vazhi sahayam labhikkum. Ithinekkurichu kooduthal ariyamoo? Pravasi ennu comment cheyyoo.')

duo('pvd121', 'nri_investing', 'B', 'rooftop', 'വിദേശത്തുള്ള കസിൻ\nപൈസ അയച്ചു തന്നു', [('A', 'wide', 'ശ്യാമേ, കസിൻ ബിസിനസിലേക്ക് പൈസ അയച്ചു, പകരം ഷെയർ കൊടുക്കണം.'), ('V', 'V', 'ആര്യേ, അങ്ങനെയാണെങ്കിൽ 30 ദിവസത്തിനുള്ളിൽ FC-GPR ഫയൽ ചെയ്യണം കേട്ടോ.'), ('A', 'A', 'ഇത്ര വേഗം വേണോ? ബാങ്കിൽ പറഞ്ഞാൽ പോരെ?'), ('V', 'wide', 'പോരാ, FEMA നിയമപ്രകാരം ഇത് RBI പോർട്ടലിൽ അറിയിക്കേണ്ടതുണ്ട്.')],
 'വിദേശ നിക്ഷേപം വന്നാൽ\nFEMA നിയമം ശ്രദ്ധിക്കൂ', topics.CTAS['nri'][0], theme='crm',
 cap_ml='നാട്ടിലെ ബിസിനസിലേക്ക് വിദേശത്ത് നിന്ന് നിക്ഷേപം വരുമ്പോൾ ഷെയർ നൽകിയാൽ 30 ദിവസത്തിനുള്ളിൽ FC-GPR ഫയൽ ചെയ്യണം. ഇത് മറന്നാൽ പിഴ വരാം. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en="When receiving foreign investment for shares, FC-GPR must be filed within 30 days under FEMA rules. Don't miss the deadline. Post your questions below.",
 cap_mg='Naattile businessilekku videshathu ninnu nikshepam varumbol share nalkiyal 30 divasathinnu ullil FC-GPR file cheyyannam. Samshayam undo? PRAVASI ennu comment cheyyoo.')

duo('pvd122', 'family_business_nri', 'B', 'home', 'ഷെയർ കൈമാറുമ്പോൾ\n60 ദിവസം ശ്രദ്ധിക്കൂ', [('A', 'wide', 'അരുണേ, നാട്ടിലുള്ള ഷെയറുകൾ ദുബായിലുള്ള സഹോദരന്റെ പേരിൽ മാറ്റുകയാണ്.'), ('V', 'V', 'സ്നേഹേ, അപ്പോൾ 60 ദിവസത്തിനുള്ളിൽ FC-TRS ഫോം സബ്മിറ്റ് ചെയ്യണം.'), ('A', 'A', 'ഇത് ചെയ്യാൻ വൈകിയാൽ പ്രശ്നമാകുമോ?'), ('V', 'wide', 'അതെ, വിദേശത്തേക്ക് പണം തിരിച്ചു കൊണ്ടുപോകാൻ ഇത് തടസ്സമാകും.')],
 'ഷെയർ ട്രാൻസ്ഫർ ചെയ്താൽ\nFC-TRS മറക്കരുത്', topics.CTAS['nri'][0], theme='new',
 cap_ml='നോൺ-റെസിഡന്റ് വ്യക്തിക്ക് ഷെയർ കൈമാറുമ്പോൾ 60 ദിവസത്തിനുള്ളിൽ FC-TRS ഫയൽ ചെയ്തിരിക്കണം. ഇത് ഭാവിയിൽ പണം തിരികെ കൊണ്ടുപോകാൻ അത്യാവശ്യമാണ്. അയച്ചു കൊടുക്കൂ ഇത് വേണ്ടവർക്ക്.',
 cap_en='Transferring shares to a non-resident requires filing FC-TRS within 60 days. This is crucial for future repatriation of funds. Send this to someone who needs it.',
 cap_mg='Non-resident vyakthikku share kaimarumpol 60 divasathinullil FC-TRS file cheyyanam. Ithippol thanne ee video ayachu kodukkoo ithu vendavarkku.')

duo('pvd123', 'mudra_repeat', 'B', 'metro', 'മുദ്ര ലോൺ എടുത്തവർക്ക്\nവീണ്ടും ലോൺ കിട്ടുമോ?', [('A', 'wide', 'കിരണേ, പഴയ മുദ്ര ലോൺ അടച്ചു തീർത്തു, ഇനി 20 ലക്ഷം കിട്ടുമോ?'), ('V', 'V', 'അഞ്ജലീ, തരുൺ ലോൺ അടച്ചു തീർത്തവർക്ക് തരുൺ പ്ലസ് വഴി ശ്രമിക്കാം.'), ('A', 'A', 'അതിന് എന്തെങ്കിലും പ്രത്യേക നിബന്ധനകൾ ഉണ്ടോ?'), ('V', 'wide', 'ഉണ്ട്, ബാങ്കാണ് നിങ്ങളുടെ തിരിച്ചടവ് നോക്കി ലോൺ തീരുമാനിക്കുന്നത്.')],
 'മുദ്ര തരുൺ പ്ലസ്\nബാങ്കാണ് തീരുമാനിക്കുന്നത്', topics.CTAS['nri'][0], theme='faq',
 cap_ml='മുദ്ര തരുൺ ലോൺ കൃത്യമായി അടച്ചു തീർത്തവർക്ക് 20 ലക്ഷം വരെയുള്ള തരുൺ പ്ലസ് ലോണിന് അപേക്ഷിക്കാം. ബാങ്കുകളുടെ നിബന്ധനകൾ പാലിക്കണം. നിങ്ങളുടെ സംശയം കമന്റ് ചെയ്യൂ.',
 cap_en='Those who repaid the Mudra Tarun loan can apply for Tarun Plus up to 20 lakhs. Bank criteria will apply. Comment your doubts below.',
 cap_mg='Mudra Tarun loan krithyamayi adachu theerthavarkku 20 laksham vareyulla Tarun Plus loaninnu apekshikkam. Samshayangal undo? PRAVASI ennu comment cheyyoo.')

duo('pvt124', 'returnee_loan', 'A', 'gym', 'NDPREM ലോൺ എടുക്കാൻ\nഈ 3 കാര്യങ്ങൾ', [('A', 'wide', 'ജസ്റ്റിനേ, നാട്ടിൽ ജിം തുടങ്ങാൻ NORKA ലോൺ ആലോചിക്കുന്നുണ്ട്.'), ('V', 'V', 'റിയാ, ആദ്യം നിങ്ങൾ 2 വർഷം എങ്കിലും പ്രവാസിയായിരുന്നോ എന്ന് നോക്കണം.'), ('A', 'A', 'അതെ, തിരിച്ചുവന്ന് ബിസിനസ് തുടങ്ങുന്നവർക്ക് മാത്രമേ ഇത് കിട്ടൂ.'), ('V', 'wide', 'കൃത്യമായി തിരിച്ചടച്ചാൽ പലിശ ഇളവും 15% സബ്സിഡിയും ബാങ്ക് തരും.')],
 'തിരിച്ചു വന്ന പ്രവാസികൾക്ക്\nഈ സഹായം കിട്ടും', topics.CTAS['nri'][1], theme='tip',
 cap_ml='തിരിച്ചു വന്ന പ്രവാസികൾക്ക് ബിസിനസ് തുടങ്ങാൻ NDPREM സ്കീം വഴി സഹായം ലഭിക്കും. ഇതിന്റെ നിബന്ധനകൾ അറിയാൻ NORKA എന്ന് കമന്റ് ചെയ്യൂ. സംശയങ്ങൾ ചോദിക്കാം.',
 cap_en='Returnee Keralites can get business support through the NDPREM scheme. Comment NORKA to understand the terms. Ask your doubts.',
 cap_mg='Thirichu vanna pravasikalkku business thudangan NDPREM scheme vazhi sahayam labhikkum. Ithinekkurichu kooduthal ariyan NORKA ennu comment cheyyoo.')

