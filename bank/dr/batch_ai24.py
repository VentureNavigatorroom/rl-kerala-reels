# dr: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('drd150', 'raising_first', 'B', 'office', 'ആദ്യ ഫണ്ടിംഗിന് ഡാറ്റ റൂം\nതയ്യാറാക്കുമ്പോൾ', [('A', 'wide', 'രാഹുലേ, ആദ്യ റൗണ്ട് ഫണ്ടിംഗിന് ഡാറ്റ റൂം ആവശ്യമാണ്.'), ('V', 'V', 'നേഹ, ഇൻവെസ്റ്റർ ലിങ്ക് ചോദിച്ചാൽ എന്ത് നൽകും?'), ('A', 'A', 'രേഖകൾ സുരക്ഷിതമായി സൂക്ഷിക്കുന്ന ഓൺലൈൻ ഫോൾഡർ.'), ('V', 'wide', 'ഇൻവെസ്റ്റർമാർ പരിശോധിക്കുന്നത് കൃത്യമായ വിവരങ്ങളാണ്.')],
 'ഫണ്ടിംഗിനായി ഡാറ്റ റൂം\nകൃത്യമായി തയ്യാറാക്കൂ', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ആദ്യ ഫണ്ടിംഗിനായി ഡാറ്റ റൂം തയ്യാറാക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. കൂടുതൽ വിവരങ്ങൾക്ക് ഡാറ്റ റൂം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Important things to keep in mind when preparing a data room for your first funding round.',
 cap_mg='First funding roundinu data room prepare cheyyumbozhaulla karyangal. Comment cheyyu DATAROOM.')

duo('drd152', 'loan_dd', 'B', 'library', 'ബാങ്ക് ലോണിന് ഡാറ്റ റൂം ചോദിച്ചാൽ', [('A', 'wide', 'അനൂപേ, ബാങ്ക് ലോണിനും എൻബിഎഫ്സി ലോണുകൾക്കും ഇത് വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, സാമ്പത്തിക രേഖകളും ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റും പ്രധാനമാണ്.'), ('A', 'A', 'കമ്പനിയുടെ ടാക്സ് ഫയലിംഗും ഇതിൽ ഉൾപ്പെടുന്നു.'), ('V', 'wide', 'ലോൺ നടപടികൾ വേഗത്തിലാക്കാൻ ഇത് സഹായിക്കും.')],
 'ബാങ്ക് ലോണിനായി\nരേഖകൾ തയ്യാറാക്കുക', topics.CTAS['dr'][0], theme='faq',
 cap_ml='ബാങ്ക് ലോണുകൾക്കും എൻബിഎഫ്സി ലോണുകൾക്കും ഡാറ്റ റൂം എങ്ങനെ സഹായിക്കുന്നു? ഡാറ്റ റൂം എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How data rooms help with bank and NBFC loans. Comment DATAROOM.',
 cap_mg='Bank loanum NBFC loanum data room engane sahikkum? Comment cheyyu DATAROOM.')

duo('drd155', 'messy_docs', 'A', 'classroom', 'ഡാറ്റ റൂമിലെ രേഖകൾ തെറ്റിയാൽ', [('A', 'wide', 'ആദർശേ, ക്യാപ് ടേബിളും ഷെയർ രേഖയും തമ്മിൽ മാറ്റമുണ്ട്.'), ('V', 'V', 'നിമ്മീ, സെക്രട്ടേറിയൽ രേഖകൾ അപൂർണ്ണമായി കിടക്കുന്നു.'), ('A', 'A', 'ഇൻവെസ്റ്റർ പരിശോധനയിൽ ഇത് ചോദ്യങ്ങൾ ഉണ്ടാക്കും.'), ('V', 'wide', 'തെറ്റായ രേഖകൾ ഡ്യൂ ഡിലിജൻസ് വൈകിപ്പിക്കും.')],
 'രേഖകളിലെ തെറ്റുകൾ\nഉടൻ തിരുത്തുക', topics.CTAS['dr'][1], theme='crm',
 cap_ml='ഡാറ്റ റൂമിലെ രേഖകളിലെ തെറ്റുകൾ എങ്ങനെ ഒഴിവാക്കാം? DILIGENCE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='How to avoid mistakes in data room documents? Comment DILIGENCE.',
 cap_mg='Data roomile rekhakalile thettukal engane ozhivakkam? Comment cheyyu DILIGENCE.')

desk('drk003', 'investor_asked', 'A', 'ഡാറ്റ റൂം ലിങ്ക് ചോദിച്ചു.\nകയ്യിൽ രേഖകൾ ഇല്ലെങ്കിൽ?', [('W', 'wide', 'സത്യം പറ, ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ലിങ്ക് ചോദിച്ചു, ഞാൻ ബിസിനസ് പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ഷാഹിന തന്നെ ഫോൾഡറുകൾ ശരിയാക്കണം.'), ('W', 'close', 'ലിങ്ക് ചോദിച്ചപ്പോൾ രേഖകൾ ഒന്നും കയ്യിലില്ല.'), ('K', 'panel:docs', 'ഇൻകോർപ്പറേഷൻ രേഖകളും എം.ഒ.എയും ആദ്യം വെക്കുക.'), ('K', 'panel:bank', 'കണക്കുകളും ബാങ്ക് സ്റ്റേറ്റ്\u200cമെന്റുകളും ചേർക്കുക.'), ('W', 'think:notice', 'പെൻഡിംഗ് ഫയലിംഗ് ഉണ്ടെങ്കിൽ ഇൻവെസ്റ്റർ കാണില്ലേ?'), ('K', 'panel:cross', 'ജി.എസ്ടി, ആർ.ഒ.സി ഫയലിംഗ് മുടങ്ങിയിട്ടുണ്ടെങ്കിൽ തീർക്കുക.'), ('K', 'panel:tick', 'ടീം വിവരങ്ങളും പ്രൊജക്ഷൻസും ഒപ്പം ചേർക്കുക.'), ('W', 'gag:papers', 'അയ്യോ ഫോൾഡർ മുഴുവൻ ചിതറിക്കിടക്കുന്നു!'), ('K', 'react:laugh', 'സാരമില്ല, സുരക്ഷിതമായി രേഖകൾ ക്രമീകരിക്കാം.'), ('W', 'close', 'ശരി, ഞാൻ ഉടൻ തന്നെ ഫയലുകൾ ഒപ്പിച്ചു വെക്കാം.')],
 'ഡാറ്റ റൂം റെഡി\nരേഖകൾ കൃത്യം', topics.CTAS['dr'][1], example='ഷാഹിന', theme='faq', opener='notice',
 cap_ml='ഇൻവെസ്റ്റർ ഡാറ്റ റൂം ചോദിക്കുമ്പോൾ എന്തൊക്കെ രേഖകൾ വേണം എന്ന് നോക്കൂ. ഇൻകോർപ്പറേഷൻ രേഖകളും ജി.എസ്ടി ഫയലിംഗും കൃത്യമാക്കുക. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='Know what documents to keep ready when an investor asks for a data room. Organize incorporation and compliance files properly.',
 cap_mg='ഡാറ്റ റൂം രേഖകൾ എങ്ങനെ ക്രമീകരിക്കാം?')

