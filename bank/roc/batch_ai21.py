# roc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rcd135', 'dormant_company', 'A', 'office', 'ബിസിനസ് ഇല്ലെങ്കിലും ROC ഫയലിംഗ് വേണോ?', [('A', 'wide', 'രാഹുലേ, കമ്പനി തുടങ്ങി, പക്ഷേ ഈ വർഷം ഒരു ഓർഡറും വന്നില്ല.'), ('V', 'V', 'നേഹ, പിന്നെ എന്തിനാണ് ബാങ്ക് അക്കൗണ്ടും ഫയലിംഗും ഒക്കെ?'), ('A', 'A', 'ബാലൻസ് ഷീറ്റ് ഇല്ലെങ്കിലും കമ്പനിയുടെ റിട്ടേൺ നൽകണം.'), ('V', 'wide', 'പ്രവർത്തിച്ചില്ലെങ്കിലും വാർഷിക ഫയലിംഗ് മുടക്കരുത്.')],
 'ബിസിനസ് പൂജ്യമാണെങ്കിലും\nഫയലിംഗ് മുടങ്ങരുത്', topics.CTAS['roc'][0], theme='faq',
 cap_ml='ബിസിനസ് നടക്കാത്ത കമ്പനികൾക്കും വാർഷിക റിട്ടേണുകൾ നൽകേണ്ടതുണ്ട്. ഇത് ഒഴിവാക്കാൻ കഴിയാത്ത ഒരു നിയമപരമായ ബാധ്യതയാണ്.\nനിങ്ങളുടെ കമ്പനിയുടെ ഫയലിംഗ് സ്റ്റാറ്റസ് എന്താണ്?',
 cap_en="Companies with zero business activity still need to file their annual returns with the Registrar of Companies. This is a mandatory compliance requirement.\nIs your company's filing up to date?",
 cap_mg='ബിസിനസ് നടക്കാത്ത കമ്പനികൾക്കും വാർഷിക ഫയലിംഗ് ഉണ്ട്. നിങ്ങളുടെ കമ്പനിയുടെ ഫയലിംഗ് സ്റ്റാറ്റസ് എന്താണ്?')

desk('rck003', 'new_company_roc', 'A', 'കമ്പനി രജിസ്റ്റർ ചെയ്തു.\nആദ്യ 6 മാസം മറക്കുന്ന 2 ROC കാര്യം', [('W', 'wide', 'സത്യം പറ, കമ്പനിയുടെ ROC ഫയലിംഗ് വൈകിയാൽ പെട്ടുപോകുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ നീ തന്നെ പിഴ ഒടുക്കേണ്ടി വരും.'), ('W', 'close', 'അതെയോ? എന്തൊക്കെയാണ് ശ്രദ്ധിക്കേണ്ടത്?'), ('K', 'panel:docs', 'ധന്യ കമ്പനി തുടങ്ങി. INC-20A 180 ദിവസത്തിൽ കൊടുത്തു.'), ('K', 'panel:tick', 'അവൾ 30 ദിവസത്തിനുള്ളിൽ ആദ്യ ആഡിറ്ററെയും നിയമിച്ചു.'), ('W', 'think:calendar', 'ഞാനും ഇത് സമയത്ത് ചെയ്യേണ്ടേ?'), ('K', 'panel:clock', 'INC-20A 180 ദിവസത്തിനകം ഫയൽ ചെയ്യണം.'), ('K', 'panel:docs', '30 ദിവസത്തിനകം ആഡിറ്ററെയും നിയമിക്കണം.'), ('W', 'gag:shake', 'ദൈവമേ, ഡേറ്റ് തെറ്റിയാൽ പിന്നെ തീർന്നു!'), ('K', 'react:laugh', 'സാരമില്ല, തീയതികൾ കൃത്യമായി നോക്കുക.'), ('W', 'close', 'ശരി, ഞാൻ നോക്കിക്കോളാം.')],
 'ആദ്യ 6 മാസം\nശ്രദ്ധിക്കുക', topics.CTAS['roc'][1], example='ധന്യ', theme='new', opener='certificate',
 cap_ml='കമ്പനി രജിസ്റ്റർ ചെയ്താൽ INC-20A 180 ദിവസത്തിൽ കൊടുക്കണം. 30 ദിവസം കൊണ്ട് ആഡിറ്റർ നിയമിക്കണം. നിങ്ങളുടെ കമ്പനി വൈകിയില്ലേ?',
 cap_en='After company registration, file INC-20A within 180 days. Appoint first auditor within 30 days. Did you miss these initial ROC deadlines?',
 cap_mg='After company registration, file INC-20A within 180 days. Appoint first auditor within 30 days. Did you miss these initial ROC deadlines?')

