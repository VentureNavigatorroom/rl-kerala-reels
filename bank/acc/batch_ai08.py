# acc: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('acd047', 'small_trader_acc', 'A', 'beach', 'ഒരാൾ മൂന്ന് വർഷം മറ്റുപറ്റി. \nപോർട്ടൽ ഇപ്പോൾ തുറക്കില്ല.', [('A', 'wide', 'നിഖിലേ, മൂന്ന് വർഷം മുമ്പ് ഒരു റിട്ടേൺ മറ്റുപറ്റി. ഇപ്പോൾ പോർട്ടൽ തുറക്കുന്നില്ല.'), ('V', 'V', 'ദിവ്യേ, എന്താ? ഫയൽ ചെയ്യാൻ വഴിയേ ഇല്ലേ?'), ('A', 'A', 'ജൂലൈ 2025 മുതൽ മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ആകും.'), ('V', 'wide', 'പഴെ റിട്ടേൺ മൂന്ന് വർഷത്തിനുള്ളിൽ കഴിയിക്കണം. മറക്കരുത്.')],
 'മൂന്ന് വർഷം\nലിമിറ്റ് മറക്കരുത്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='മൂന്ന് വർഷം മുമ്പ് റിട്ടേൺ മറ്റുപറ്റിയാൽ ഇന്ന് പോർട്ടൽ തുറക്കില്ല. ജൂലൈ 2025 നൽകിയ മാറ്റം അനുസരിച്ച് റിട്ടേൺ ഡ്യൂ ഡേറ്റ് മുതൽ മൂന്ന് വർഷം കഴിഞ്ഞാൽ ഫയൽ ചെയ്യാൻ പറ്റില്ല. നിങ്ങളുടെ പഴയ റിട്ടേണുകൾ പൂർത്തിയോ?',
 cap_en='If a return was missed 3 years ago, the portal will not open now. Since July 2025, if 3 years pass from the due date, you cannot file it. Are your old returns complete?',
 cap_mg='3 varsham mumpu return mattuparthiyal idink portal thurakill. July 2025 nalkiya maatam anusariye 3 varsham kazhinnaal file cheyyaan pattill. Nijingale pazha returns complete-aho?')

duo('acd048', 'nil_filer', 'A', 'home', 'ഒരു മാസം ഓട്ടമില്ല. \nഅപ്പോ റിട്ടേൺ വേണ്ടേ?', [('A', 'wide', 'അരുണേ, ഇക്കുറി മാസം ഒറ്റ ബില്ലും വന്നില്ല. റിട്ടേൺ കൊടുക്കേണ്ടേ?'), ('V', 'V', 'സ്നേഹേ, അപ്പോ വേണ്ടേ? ക്ഷമിക്കൂ, പേപ്പർ വയ്ക്കേണ്ട.'), ('A', 'A', 'അല്ല, സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ ഡ്യൂ ആണ്.'), ('V', 'wide', 'ഒരു വിൽപന പോലും ഇല്ലെങ്കിലും ഫോം ഫയൽ ചെയ്യണം.')],
 'ശൂന്യം\nമാസം പോലുമില്ല', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ഒരു മാസത്തെയും വിൽപന ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം. അല്ലാത്തപക്ഷം കോംപ്ലയൻസ് പ്രശ്നം ഉണ്ടാകും. നിങ്ങൾ ഇതിനെക്കുറിച്ച് അറിഞ്ഞിരുന്നോ?',
 cap_en='Even if there are no sales in a month, a nil return is due. Failing to file causes compliance issues. Did you know this?',
 cap_mg='Oru maasathayum vilpana illenkilum nil return file cheyyanam. Allathappaksham compliance prashna undakum. Ninge irthiyenka?')

duo('acd049', 'new_company_acc', 'A', 'office', '2026, ഏപ്രിൽ 1 മുതൽ. \nപുതിയ നിയമം വരുന്നെ.', [('A', 'wide', 'രാഹുലേ, ഏപ്രിൽ 1 മുതൽ ഇൻകം ടാക്സ് ആക്ട് മാറുന്നു. നിങ്ങൾ ശ്രദ്ധിച്ചോ?'), ('V', 'V', 'നേഹ, 1961-ലെ ആക്ട് പോയി? എന്താ അർത്ഥം?'), ('A', 'A', "2025-ലെ പുതിയ ആക്ട് വരുന്നു. 'ടാക്സ് യീർ' എന്ന പേരിലും മാറ്റം."), ('V', 'wide', 'സെക്ഷൻ നമ്പറുകൾ മാറുന്നു. പുതിയ നിയമം വായിക്കുക.')],
 'പുതിയ ആക്ട്\nപുതിയ നമ്പറുകൾ', topics.CTAS['acc'][0], theme='new',
 cap_ml="2026 ഏപ്രിൽ 1 മുതൽ ഇൻകം ടാക്സ് ആക്ട്, 2025 പ്രാബല്യമാകും. പുതിയ സെക്ഷൻ നമ്പറുകളും 'ടാക്സ് യീർ' എന്ന പേരിലും മാറ്റം വരും. ഇത് ചെക്കുചെയ്യേണ്ടതുണ്ട്.",
 cap_en="From April 1, 2026, the Income-tax Act, 2025 takes effect. There will be changes in section numbers and the term 'Tax Year'. This needs to be checked.",
 cap_mg="2026 April 1 muthal Income-tax Act, 2025 prabalayamakkum. Puthiya section numbers-um 'Tax Year' enna periylum maatam varum. Idhu check cheyyenduthuundu.")

duo('acd050', 'notice_holder', 'A', 'rooftop', 'GSTR-1-ൽ ബിൽ തെറ്റി. \n3B ഫയൽ ചെയ്യരുത്.', [('A', 'wide', 'ശ്യാമേ, GSTR-1-ൽ ഒരു ബില്ലിന്റെ അക്കം തെറ്റി. 3B ഫയൽ ചെയ്യാൻ പോകുന്നു.'), ('V', 'V', 'ആര്യേ, എടുക്കൂ. 3B-യിൽ മാറ്റം വയ്ക്കാൻ പറ്റില്ല.'), ('A', 'A', 'GSTR-1-ലെ സെയിൽസ് 3B-യിൽ ലോക്ക് ആയിരിക്കും. GSTR-1A-യിൽ മാറ്റം വയ്ക്കണം.'), ('V', 'wide', '1A-യിൽ തിരുത്തിയ ശേഷം മാത്രം 3B ഫയൽ ചെയ്യുക.')],
 '1A-യിൽ മാറ്റം\n3B-ക്ക് മുൻപ്', topics.CTAS['acc'][1], theme='faq',
 cap_ml='GSTR-1-ൽ തീറ്റാൽ 3B-യിൽ അത് ലോക്ക് ആയിരിക്കും. GSTR-1A-യിലൂടെ മാറ്റം വയ്ക്കണം. ഇത് മറന്നാൽ പിന്നീട് ബുദ്ധിമുട്ടാകും.',
 cap_en='If GSTR-1 is wrong, 3B will be locked. You must correct it via GSTR-1A. Forgetting this causes trouble later.',
 cap_mg='GSTR-1-il thettal 3B-il ath lock aayirakkum. GSTR-1A-iloodhe maatam vaykkanaam. Idhu marannaal pinnadhu buddhimuttaakum.')

duo('act051', 'freelancer_itr', 'B', 'metro', '3 കാര്യം: \nഅക്കൗണ്ട് നോട്ടീസ് ഒഴിവാക്കാൻ.', [('A', 'wide', 'കിരണേ, എല്ലാ രീസീപ്റ്റും കണക്കിൽ എത്തിയിട്ടുണ്ടോ? അല്ലെങ്കിൽ നോട്ടീസ് വരും.'), ('V', 'V', 'അഞ്ജലീ, ക്യാഷ് സെയിൽസ് കണക്കിൽ ഇല്ലെങ്കിൽ കഷ്ടം.'), ('A', 'A', 'GSTR-1, 3B, ITR-ലെ അക്കം ഒന്ന് പോകണം.'), ('V', 'wide', '3 ഡോക്യുമെന്റും ഒന്നാണെങ്കിൽ നോട്ടീസ് വരാനില്ല.')],
 '3 ഡോക്യുമെന്റ്\nഒന്നാകണം', topics.CTAS['acc'][1], theme='tip',
 cap_ml='എല്ലാ രീസീപ്റ്റും കണക്കിൽ എത്തണം. GSTR-1, 3B, ITR-ലെ അക്കം ഒന്ന് പോകണം. ഇത് ചെക്കുചെയ്യേണ്ടതുണ്ട്.',
 cap_en='All receipts must reach the books. Figures in GSTR-1, 3B, and ITR must match. This needs to be checked.',
 cap_mg='Ella receipts-um account-il ethanam. GSTR-1, 3B, ITR-le akkam onn pokkanam. Idhu check cheyyenduthuundu.')

desk('ack002', 'small_trader_acc', 'A', 'സെയിൽസ് ഇല്ലെങ്കിൽ\nGST റിട്ടേൺ പോണോ?', [('W', 'wide', 'സത്യം പറ, സെയിൽസ് ഇല്ലെങ്കിലും GST റിട്ടേൺ കൊടുക്കണോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ സെയിൽസ് ഇല്ലാത്ത മാസം പോലും നീ നിൽ റിട്ടേൺ നൽകണം.'), ('W', 'close', 'പേരിൽ മാത്രം ബിസിനസ് നടക്കുമ്പോൾ എന്തിനാണ് ഈ വൈകാരികത?'), ('K', 'panel:docs', 'റോസ്മേരി വിൽപ്പന ഇല്ലാത്ത മാസവും കൃത്യമായി നിൽ റിട്ടേൺ നൽകി.'), ('K', 'panel:calendar', 'മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ അത് ബ്ലോക്ക് ചെയ്യും എന്നും അവൾ അറിഞ്ഞു.'), ('W', 'think:warning', 'അപ്പോൾ വെറുതെ ഇരുന്നാലും കണക്ക് കൊടുക്കണമെന്നാണോ?'), ('K', 'panel:tick', 'സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ വൈകിക്കാൻ പാടില്ല.'), ('K', 'panel:phone', 'ജൂലൈ 2025 തുടങ്ങി നിയമങ്ങൾ കർശനമായി. സമയം തെറ്റിക്കരുത്.'), ('W', 'gag:papers', 'എന്റെ ഡോക്യുമെന്റുകൾ ഒക്കെ ഒന്ന് നോക്കണം! കൃത്യം തീർക്കണം!'), ('K', 'react:laugh', 'ശ്രദ്ധിച്ചു പ്രവർത്തിച്ചാൽ ഈ തരം പ്രശ്നങ്ങൾ ഒഴിവാക്കാം.'), ('W', 'close', 'ശരി, ഇനിമുതൽ എല്ലാ മാസവും കൃത്യമായി നോക്കാം.')],
 'വിൽപ്പന ഇല്ലെങ്കിലും\nറിട്ടേൺ മുടങ്ങരുത്', topics.CTAS['acc'][0], example='റോസ്മേരി', theme='faq', opener='notice',
 cap_ml='സെയിൽസ് ഇല്ലെങ്കിലും നിൽ റിട്ടേൺ നിർബന്ധമാണ്. മൂന്ന് വർഷം കഴിഞ്ഞാൽ പോർട്ടൽ ബ്ലോക്ക് ആകും. നിങ്ങൾ എല്ലാം ചെയ്തുതീർന്നുണ്ടോ?',
 cap_en='Nil GST returns are mandatory even with zero sales. The portal blocks returns after 3 years. Are you compliant?',
 cap_mg='ജി.എസ്.ടി നിൽ റിട്ടേൺ വൈകിയിട്ടുണ്ടോ?')

desk('ack003', 'freelancer_itr', 'A', 'സത്യം പറ, ITR വൈകിയാൽ\nപിഴ അടക്കേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, ITR വൈകിയാൽ പിഴ അടക്കേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഉണ്ട്. പക്ഷേ പുതിയ നിയമങ്ങൾ അറിഞ്ഞു നീ തന്നെ ചെയ്യണം.'), ('W', 'close', 'വരുമാനം കുറവാണെങ്കിലും പിഴ വരുമോ?'), ('K', 'panel:docs', 'ആകാശ് തന്റെ ടാക്സ് കണക്കുകൾ പുതിയ നിയമപ്രകാരം നോക്കി.'), ('K', 'panel:laptop', 'വരുമാനത്തിന് അനുസരിച്ച് ലേറ്റ് ഫീ വരാം.'), ('W', 'think:calendar', 'പുതിയ ഇൻകം ടാക്സ് ആക്ട് വന്നത് ശ്രദ്ധിച്ചില്ലായിരുന്നു.'), ('K', 'panel:tick', 'പുതിയ നിയമത്തിൽ ടാക്സ് ഇയർ സെക്ഷനുകൾ മാറിയിട്ടുണ്ട്.'), ('K', 'panel:scale', 'വ്യവസ്ഥകൾ അനുസരിച്ച് പ്രെസമ്പ്റ്റീവ് ടാക്സേഷൻ പരിശോധിക്കാം.'), ('W', 'gag:shake', 'ഇനി സമയം കളയാതെ കണക്കുകൾ എല്ലാം നോക്കണം!'), ('K', 'wide', 'അതാണ് നല്ലത്, അവസാന നിമിഷം വരെ കാത്തിരിക്കരുത്.'), ('W', 'close', 'ഇന്ന് തന്നെ ടാക്സ് ഫയലിംഗ് വിവരങ്ങൾ നോക്കാം.')],
 'വൈകിയാൽ പിഴ വരാം\nസമയം തെറ്റിക്കണ്ട', topics.CTAS['acc'][0], example='ആകാശ്', theme='faq', opener='notice',
 cap_ml='ഇൻകം ടാക്സ് റിട്ടേൺ വൈകിയാൽ നിശ്ചിത പിഴ വരാം. പുതിയ നിയമങ്ങളും നിബന്ധനകളും അറിഞ്ഞു പ്രവർത്തിക്കുക. നിങ്ങളുടെ ടാക്സ് ഫയലിംഗ് സമയബന്ധിതമായി പൂർത്തിയാക്കുക.',
 cap_en='Late filing of ITR attracts penalties based on income slabs. Keep track of the new tax rules.',
 cap_mg='ഈ വർഷത്തെ ITR ഫയലിംഗ് പൂർത്തിയാക്കിയോ?')

