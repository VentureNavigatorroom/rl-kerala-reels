# roc: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd155', 'new_company_roc', 'A', 'office', 'പുതിയ കമ്പനിയുടെ\nആദ്യ ഓഡിറ്റർ\nനിയമനം', [('A', 'wide', 'രാഹുലേ, പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്താൽ ആദ്യ ഓഡിറ്ററെ 30 ദിവസത്തിനകം നിയമിക്കണം.'), ('V', 'V', 'നേഹ, ബിസിനസ് തുടങ്ങിയില്ലെങ്കിലും 30 ദിവസത്തിനകം നിയമിക്കണോ?'), ('A', 'A', 'അതേ, പ്രവർത്തനം തുടങ്ങിയോ ഇല്ലയോ എന്നത് ഇതിൽ പ്രശ്നമല്ല.'), ('V', 'wide', 'സമയത്ത് ഓഡിറ്ററെ വെച്ചില്ലെങ്കിൽ നിയമപരമായ പ്രശ്നങ്ങൾ വരാം.')],
 'ഓഡിറ്ററെ നിയമിക്കാൻ\nവൈകരുത്', topics.CTAS['roc'][0], theme='faq',
 cap_ml='പുതിയ കമ്പനി രജിസ്റ്റർ ചെയ്ത ശേഷം 30 ദിവസത്തിനകം ആദ്യ ഓഡിറ്ററെ നിയമിക്കേണ്ടതുണ്ട്. ബിസിനസ് പ്രവർത്തനം ആരംഭിച്ചിട്ടില്ലെങ്കിലും ഈ നിയമനം നിർബന്ധമാണ്. കൂടുതൽ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയേണ്ടതുണ്ടോ?',
 cap_en="After registering a new company, the first auditor must be appointed within 30 days. This applies even if business operations haven't started. Comment for details. Do you need to know more about this?",
 cap_mg='Puthiya company register cheytha sesham 30 divasathinakam aadhya auditor-e niyamikkendathund. Business thudangiyillengilum ithu nirbandham aanu. Kooduthal vivarangalkkayi comment cheyyu. Ithinekkurich kooduthal ariyendathundo?')

duo('rcd156', 'dormant_company', 'B', 'home', 'ബിസിനസ് ഒന്നുമില്ല,\nഎന്തിന് ഫയലിംഗ്?', [('A', 'wide', 'അരുണേ, കമ്പനിയിൽ ബിസിനസ് ഒന്നും നടക്കുന്നില്ലെങ്കിലും ROC ഫയലിംഗ് നിർബന്ധമാണ്.'), ('V', 'V', 'സ്നേഹേ, വരുമാനം ഒന്നും ഇല്ലാത്ത കമ്പനിക്കും ഇത് ചെയ്യണോ?'), ('A', 'A', 'അതേ, വരുമാനം ഇല്ലെങ്കിലും എല്ലാ വർഷവും റിട്ടേൺ സമർപ്പിക്കണം.'), ('V', 'wide', 'തുടർച്ചയായി 3 വർഷം ഫയൽ ചെയ്തില്ലെങ്കിൽ കമ്പനി പൂട്ടിപ്പോകും.')],
 'ബിസിനസ് ഇല്ലെങ്കിലും\nഫയലിംഗ് മുടക്കരുത്', topics.CTAS['roc'][1], theme='crm',
 cap_ml='കമ്പനിയിൽ ബിസിനസ് നടക്കാതിരുന്നാലും ROC ഫയലിംഗ് കൃത്യമായി നടത്തണം. മൂന്ന് വർഷം ഫയൽ ചെയ്യാതിരുന്നാൽ ഡയറക്ടർമാർക്ക് വിലക്ക് വരാൻ സാധ്യതയുണ്ട്. സംശയങ്ങൾക്ക് കമന്റ് ചെയ്യൂ. നിങ്ങളുടെ കമ്പനി കൃത്യമായി ഫയൽ ചെയ്യാറുണ്ടോ?',
 cap_en='Even with zero business operations, ROC filing must be done every year. Non-filing for 3 years can lead to director disqualification. Comment for assistance. Is your company filing up to date?',
 cap_mg='Company-il business nadannillengilum ROC filing krithyamayi nadathanam. 3 varsham file cheythaillengil directors-ne disqualify cheyyam. Samsayangalkk comment cheyyu. Ningalude company filing up-to-date aano?')

duo('rcd157', 'late_filer', 'A', 'rooftop', 'കമ്പനിയുടെ ROC\nഫയലിംഗ് വൈകിയാൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'ശ്യാമേ, കമ്പനിയുടെ ROC ഫയലിംഗ് വൈകിയാൽ ഓരോ ദിവസവും പെനാൽറ്റി കൂടും.'), ('V', 'V', 'ആര്യേ, ഇതിന് അവസാനം ഒരു പരിധി ഉണ്ടാകില്ലേ?'), ('A', 'A', 'ഇല്ല, ഈ തുകയ്ക്ക് നിശ്ചിത പരിധി ഒന്നും ഉണ്ടായിരിക്കില്ല.'), ('V', 'wide', 'കമ്പനിയുള്ള നിങ്ങളുടെ പങ്കാളിക്ക് ഇത് അയച്ചു കൊടുക്കൂ.')],
 'കമ്പനി പങ്കാളിക്ക്\nഅയച്ചു കൊടുക്കൂ', topics.CTAS['roc'][0], theme='new',
 cap_ml='ROC ഫയലിംഗ് വൈകിയാൽ ദിവസേന പെനാൽറ്റി തുക വർദ്ധിച്ചുകൊണ്ടിരിക്കും. ഇതിന് നിശ്ചിത പരിധി ഇല്ലാത്തതിനാൽ സമയത്ത് ഫയൽ ചെയ്യാൻ ശ്രദ്ധിക്കുക. കമ്പനി നടത്തുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Late ROC filing attracts daily penalty with no upper cap. Timely compliance helps avoid unnecessary accumulation. Share this video with a friend who runs a company.',
 cap_mg='ROC filing vaikiyaal dhivasena penalty thuga vadhichukondirikkm. Ithin upper cap illatha kardhathal samayathu file cheyyuka. Company nadathunna ningalude koottukaranu ithu share cheyyu.')

duo('rct160', 'new_company_roc', 'A', 'classroom', '3 കാര്യം:\nപുതിയ കമ്പനിയുടെ\nROC ഡ്യൂ ഡേറ്റ്', [('A', 'wide', 'ആദർശേ, പുതിയ കമ്പനിയുടെ ആദ്യ ഓഡിറ്ററെ 30 ദിവസത്തിനുള്ളിൽ നിയമിക്കണം.'), ('V', 'V', 'നിമ്മീ, ബിസിനസ് തുടങ്ങാൻ 180 ദിവസത്തിനകം INC-20A കൊടുക്കണം.'), ('A', 'A', 'AGM കഴിഞ്ഞ് 30 ദിവസത്തിനകം AOC-4 ഫയൽ ചെയ്യണം.'), ('V', 'wide', 'ഈ സമയപരിധികൾ കൃത്യമായി പാലിക്കാൻ ശ്രദ്ധിക്കൂ.')],
 'സമയപരിധികൾ\nഓർത്തു വെക്കൂ', topics.CTAS['roc'][0], theme='tip',
 cap_ml='പുതിയ കമ്പനികൾ പാലിക്കേണ്ട മൂന്ന് പ്രധാന ഡ്യൂ ഡേറ്റുകൾ ഇവയാണ്: ഓഡിറ്റർ നിയമനം (30 ദിവസം), INC-20A (180 ദിവസം), AOC-4 (AGM കഴിഞ്ഞ് 30 ദിവസം). കൂടുതൽ വിവരങ്ങൾക്കായി കമന്റ് ചെയ്യൂ. ഈ ഡേറ്റുകൾ നോട്ട് ചെയ്തു വെച്ചോ?',
 cap_en='Three vital ROC deadlines for new companies: Auditor appointment (30 days), INC-20A (180 days), and AOC-4 (30 days post AGM). Comment to get full guidance. Have you noted these dates?',
 cap_mg='Puthiya company-kal paalikkenda 3 pradhana due dates ivayaanu: Auditor niyamanam (30 days), INC-20A (180 days), AOC-4 (30 days post AGM). Kooduthal vivarangalkkayi comment cheyyu. Ee dates note cheytho?')

