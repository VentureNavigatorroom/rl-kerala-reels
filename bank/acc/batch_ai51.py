# acc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd242', 'nil_filer', 'A', 'office', 'ഒരു മാസം മാത്രം ഓട്ടം. \nറെജിസ്റ്ററിംഗ് ഓഫ്. \nഅപ്പോ റിട്ടേൺ?', [('A', 'wide', 'രാഹുലേ, ഒരു മാസം മാത്രം ഓട്ടം. റെജിസ്റ്ററിംഗ് ഓഫ്.'), ('V', 'V', 'നേഹ, അപ്പോ GSTR-3B ഫയൽ ചെയ്യാണ്ടോ?'), ('A', 'A', 'അതെ. പൂജ്യം ഓട്ടം ആണെങ്കിലും റിട്ടേൺ കടമ. നിർമ്മിച്ചില്ലെങ്കിൽ പിഴ.'), ('V', 'wide', 'ഓട്ടില്ലെങ്കിലും ഫോം നിറയ്ക്കണം. പെട്ടെന്ന് ചെയ്തുവയ്ക്കണം.')],
 'പൂജ്യം ഓട്ടം. \nറിട്ടേൺ മാത്രം.', topics.CTAS['acc'][1], theme='faq',
 cap_ml="ഒരു മാസം മാത്രം ഓട്ടം ഉണ്ടെങ്കിലും GSTR-3B ഫയൽ ചെയ്യേണ്ടത് അത്യാവശ്യമാണ്. ഔദ്യോഗികമായി ഓട്ടം ഇല്ലെന്ന് കാണിക്കുന്ന 'നിൽ റിട്ടേൺ' നൽകണം. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇപ്പോൾ ഓട്ടം ഉണ്ടോ?\n\nACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.",
 cap_en="Even with zero sales in a month, you must file GSTR-3B. You need to submit a 'nil return' to officially show no sales. Do you have any sales this month?\n\nComment ACCOUNTS.",
 cap_mg="Ekan maasam matham ottam undenniliyum GSTR-3B file cheyyandathu athyaavashyam. Audhyogikaavargila ottam illenno kaanikkunna 'nil return' nalakkunaam. Ninge business-ilippoil ottam undo?\n\nComment ACCOUNTS.")

duo('acd243', 'new_company_acc', 'A', 'home', 'കമ്പനി തുടങ്ങി. \nഒരു ബില്ലും ഇല്ല. \nഅക്കൗണ്ടിംഗ് ആവശ്യമാണോ?', [('A', 'wide', 'അരുണേ, കമ്പനി രജിസ്റ്റർ ചെയ്തു. ഇതുവരെ ഒരു ബില്ലും ഇല്ല.'), ('V', 'V', 'സ്നേഹേ, അപ്പോ അക്കൗണ്ടിംഗ് ആവശ്യമില്ലേ?'), ('A', 'A', 'അല്ല. MCA-യ്ക്ക് ചോദ്യങ്ങളുണ്ട്. ക്ലോസ്ഡ് ബില് മാത്രം പോരാ.'), ('V', 'wide', 'ആദ്യ ഓഡിറ്റ് റിപ്പോർട്ട് തയ്യാറാക്കണം. കമ്പനി നിയമം അത് ആവശ്യപ്പെടുന്നു.')],
 'ബില്ലില്ലെങ്കിലും. \nഅക്കൗണ്ട് വേണം.', topics.CTAS['acc'][1], theme='crm',
 cap_ml='കമ്പനി രജിസ്റ്റർ ചെയ്തതിന് ശേഷം ഒരു ബില്ലും ഇല്ലെങ്കിലും അക്കൗണ്ടിംഗ് ആവശ്യമാണ്. MCA-യ്ക്ക് സാമ്പത്തിക വിവരങ്ങൾ നൽകേണ്ടത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ കമ്പനിയിൽ ഇതുവരെ ഓഡിറ്റ് ചെയ്\u200cതോ?\n\nACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Even if your company has no bills yet after registration, you need accounting. Providing financial information to MCA is mandatory. Has your company been audited yet?\n\nComment ACCOUNTS.',
 cap_mg='Company register chethini shesham oru billum illenniliyum accounting avashyam. MCA-ku sampanthika vivarangal nalakkunnaathu athyaavashyam. Ninge company-ilithuvarre audit chetho?\n\nComment ACCOUNTS.')

duo('acd244', 'small_trader_acc', 'A', 'rooftop', 'GSTR-1-ൽ തെറ്റ്. \n3B-ൽ അത് ലോക്ക്. \nഎങ്ങനെ നീക്കം?', [('A', 'wide', 'ശ്യാമേ, GSTR-1-ൽ ഒരു ബിൽ തെറ്റായി ചേർത്തി.'), ('V', 'V', 'ആര്യേ, ഇപ്പോൾ GSTR-3B-ൽ അത് മാറാൻ സാധിക്കില്ല.'), ('A', 'A', 'ശരി. GSTR-1A-യിൽ തിരുത്തിയതിന് ശേഷം മാത്രം 3B ഫയൽ ചെയ്യൂ.'), ('V', 'wide', 'GSTR-1A-യിൽ തിരുത്തൽ ചെയ്യാത്ത ആദ്യം 3B പ്രവേശിക്കരുത്.')],
 '1A-യിൽ തിരുത്തുക. \nപിന്നെ 3B.', topics.CTAS['acc'][1], theme='new',
 cap_ml='GSTR-1-ൽ ഒരു തെറ്റ് സംഭവിച്ചാൽ, അത് GSTR-3B-ൽ ലോക്ക് ചെയ്യപ്പെടും. GSTR-1A-യിൽ തിരുത്തിയതിന് ശേഷം മാത്രം GSTR-3B ഫയൽ ചെയ്യുക. GSTR-1A-യിൽ നിങ്ങൾക്ക് ഏതെങ്കിലും തിരുത്തലുകൾ ആവശ്യമാണോ?\n\nACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='If there is an error in GSTR-1, it gets locked in GSTR-3B. Only file GSTR-3B after correcting it in GSTR-1A. Do you need any corrections in GSTR-1A?\n\nComment ACCOUNTS.',
 cap_mg='GSTR-1-il oru thetth sambhivichalla, athu GSTR-3B-il lock cheyyappethum. GSTR-1A-il thiruthiyathini shesham matham GSTR-3B file cheyyuka. GSTR-1A-il ningalkku ethenkilum thiruthalkal avashyamaano?\n\nComment ACCOUNTS.')

duo('acd246', 'small_trader_acc', 'A', 'beach', 'ഒരു ബില്ലും ഇല്ല. \nപിറ്റേ ദിവസം പോർട്ടൽ. \nഎന്ത് ചെയ്യും?', [('A', 'wide', 'നിഖിലേ, ഇന്നുവരെ ഒരു ബില്ലും ഇല്ല. പിറ്റേ ദിവസം പോർട്ടൽ.'), ('V', 'V', 'ദിവ്യേ, എന്ത് ചെയ്യണം?'), ('A', 'A', 'പൂജ്യം ഓട്ടം കാണിക്കുന്ന ഫോം ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'പൂജ്യം ഓട്ടം കാണിക്കുന്ന ഫോം ഫയൽ ചെയ്യാൻ മറക്കരുത്.')],
 'പൂജ്യം ഓട്ടം. \nഫോം ഫയൽ.', topics.CTAS['acc'][1], theme='new',
 cap_ml='ഒരു ബില്ലും ഇല്ലെങ്കിലും GST പോർട്ടലിൽ ഫോം ഫയൽ ചെയ്യണം. പൂജ്യം ഓട്ടം കാണിക്കുന്ന ഫോം ഫയൽ ചെയ്യാൻ മറക്കരുത്. നിങ്ങളുടെ ബിസിനസ്സിൽ ഇതുവരെ ഓട്ടം ഉണ്ടോ?\n\nACCOUNTS എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Even if you have no bills, you must file a form on the GST portal. Do not forget to file a form showing zero sales. Do you have any sales in your business yet?\n\nComment ACCOUNTS.',
 cap_mg='Oru billum illennilum GST portal-il form file cheyyanam. Poojyam ottam kaanikkunna form file cheyyaan malkaruth. Ninge business-ilithuvarre ottam undo?\n\nComment ACCOUNTS.')

duo('act247', 'freelancer_itr', 'A', 'gym', '3 കാര്യം: \nITR ഫയലിംഗിൽ. \nവൈകാതിരിക്കാൻ.', [('A', 'wide', 'ജസ്റ്റിനേ, ITR ഫയലിംഗ് വൈകാതിരിക്കാൻ 3 കാര്യം.'), ('V', 'V', 'റിയാ, ഏതൊക്കെ?'), ('A', 'A', 'വരുമാനം മനസ്സിലാക്കുക. ഡോക്യുമെന്റുകൾ ഒരുക്കുക. ഫോം പരിശോധിക്കുക.'), ('V', 'wide', 'ഇത് ചെയ്താൽ ITR വൈകില്ല. ലേറ്റ് ഫീ ഒഴിവാക്കാം.')],
 'ITR വൈകാതിരിക്കാൻ. \nഇത് ചെയ്യൂ.', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ITR ഫയലിംഗ് വൈകാതിരിക്കാൻ 3 കാര്യം: വരുമാനം മനസ്സിലാക്കുക, ഡോക്യുമെന്റുകൾ ഒരുക്കുക, ഫോം പരിശോധിക്കുക. ഇത് ചെയ്താൽ ITR വൈകില്ല. നിങ്ങളുടെ ITR ഇതുവരെ ഫയൽ ചെയ്\u200cതോ?\n\nITR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="3 things to avoid ITR delay: understand income, prepare documents, check form. If you do this, ITR won't be late. Have you filed your ITR yet?\n\nComment ITR.",
 cap_mg='ITR filing vaikathirikkaan 3 kaaryam: varumanam manassilaakkuka, documentukal orukkuka, form parishodikkuka. Eth chethaal ITR vaikill. Ninge ITR ithavare file chetho?\n\nComment ITR.')

desk('ack014', 'small_trader_acc', 'A', 'സത്യം പറ,\nGST റിട്ടേൺ വേണോ?', [('W', 'wide', 'സത്യം പറ,\nGST റിട്ടേൺ വേണോ?'), ('K', 'react:shock', 'അതെ. നിൽ റിട്ടേൺ വേണം.'), ('W', 'close', 'വിൽപന ഇല്ലെങ്കിലും വേണോ?'), ('K', 'panel:docs', 'ആരതി സെയിൽസ് ഇല്ലാത്ത മാസവും GST റിട്ടേൺ നൽകി.'), ('K', 'panel:tick', 'പോർട്ടൽ ബ്ലോക്ക് ആകുന്നത് ഒഴിവാക്കാൻ ഇത് സഹായിച്ചു.'), ('W', 'think:calendar', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ എന്ത് സംഭവിക്കും?'), ('K', 'panel:warning', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ റിട്ടേൺ ബ്ലോക്ക് ചെയ്യും.'), ('K', 'panel:clock', 'അതുകൊണ്ട് സമയത്ത് തന്നെ റിട്ടേൺ നൽകാൻ ശ്രദ്ധിക്കുക.'), ('W', 'gag:papers', 'അയ്യോ, ഇത് നേരത്തെ അറിയുമായിരുന്നില്ലേ!'), ('K', 'react:laugh', 'സാരമില്ല, ഇനിമുതൽ സമയം തെറ്റിക്കാതെ നോക്കൂ.'), ('W', 'close', 'ശരി, ഇനിയത് മറക്കില്ല.')],
 'നിൽ റിട്ടേൺ പോലും\nമറക്കരുത്.', topics.CTAS['acc'][1], example='ആരതി', theme='faq', opener='notice',
 cap_ml='സെയിൽസ് ഇല്ലെങ്കിലും ജി.എസ്.ടി റിട്ടേൺ നൽകേണ്ടതുണ്ട്. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ആകാം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ.',
 cap_en='GST returns are mandatory even with nil sales. Missing them for three years can block the portal.',
 cap_mg='Nil returns must be filed even without sales. The portal blocks filings after three years.')

