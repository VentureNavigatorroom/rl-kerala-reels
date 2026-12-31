# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd164', 'vendor_deal', 'B', 'library', 'സ്റ്റാമ്പ് ഇല്ലാത്ത കരാർ\nകോടതിയിൽ സ്വീകരിക്കുമോ?', [('A', 'wide', 'അനൂപേ, സ്റ്റാമ്പ് പേപ്പർ ഇല്ലാതെ\nകരാർ ഉണ്ടാക്കി.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് തർക്കത്തിൽ\nഉപയോഗിക്കാമോ?'), ('A', 'A', 'കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച്\nഇത് നടക്കില്ല.'), ('V', 'wide', 'തുക അടച്ചാൽ മാത്രമേ\nതെളിവായി എടുക്കൂ.')],
 'ശരിയായ സ്റ്റാമ്പ്\nനിയമം പാലിക്കൂ', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കേരള സ്റ്റാമ്പ് ആക്ട് അനുസരിച്ച് ശരിയായ സ്റ്റാമ്പ് ഇല്ലാത്ത കരാറുകൾ തർക്കങ്ങളിൽ തടസ്സമാകും.',
 cap_en='Under the Kerala Stamp Act, improperly stamped agreements can be refused as evidence.',
 cap_mg='Kerala Stamp Act anusarichu sariyaya stamp illatha kararangal tarkangalil tadassamakum.')

duo('kcd165', 'freelance_service', 'B', 'rooftop', 'വർക്ക് ചെയ്ത ശേഷവും\nക്ലയന്റ് എക്സ്ട്രാ ചോദിച്ചാൽ?', [('A', 'wide', 'ശ്യാമേ, പറഞ്ഞ ജോലിയും കഴിഞ്ഞു.\nക്ലയന്റ് പുതിയത് പറയുന്നു.'), ('V', 'V', 'ആര്യേ, ഇതിന് അധിക പണം\nചോദിക്കാൻ പറ്റുമോ?'), ('A', 'A', 'കരാറിൽ സ്കോപ്പ് കൃത്യമായി\nപറഞ്ഞിട്ടുണ്ടെങ്കിൽ എളുപ്പമാണ്.'), ('V', 'wide', 'എല്ലാം എഴുതി വെക്കുക\nബിസിനസ് സുരക്ഷിതം.')],
 'സ്കോപ്പ് കൃത്യമാക്കൂ\nതർക്കം തടയൂ', topics.CTAS['contract'][0], theme='new',
 cap_ml='കരാറിൽ ജോലിയുടെ പരിധി വ്യക്തമായി എഴുതുന്നത് അനാവശ്യ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.',
 cap_en='Clearly defining the scope of work in your contract prevents endless extra demands.',
 cap_mg='Kararil joliyude paridhi vyaktamayi ezhutunnu anavashya tarkangal ozhivakkan sahajikkum.')

duo('kcd168', 'client_deal', 'B', 'office', 'ദീർഘകാല വാടകയ്ക്ക്\nരജിസ്ട്രേഷൻ വേണോ?', [('A', 'wide', 'രാഹുലേ, കട മുറി വാടകയ്ക്ക് എടുത്തു.\nകരാർ രജിസ്റ്റർ ചെയ്യണോ?'), ('V', 'V', 'നേഹ, കാലാവധി കൂടുമ്പോൾ\nനിയമം മാറുമോ?'), ('A', 'A', 'ചില നിശ്ചിത കാലാവധിക്ക്\nമേലുള്ള ലീസിന് രജിസ്ട്രേഷൻ വേണം.'), ('V', 'wide', 'ഇത് നിയമപരമായി\nവളരെ പ്രധാനമാണ്.')],
 'രജിസ്ട്രേഷൻ ചെയ്യൂ\nപ്രശ്നങ്ങൾ ഒഴിവാക്കൂ', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ചില പ്രത്യേക കാലാവധಿಗೆ മുകളിലുള്ള വാടക കരാറുകൾ നിർബന്ധമായും രജിസ്റ്റർ ചെയ്തിരിക്കണം.',
 cap_en='Leases above a certain term must be officially registered to remain valid.',
 cap_mg='Chila pratyeka kalavadikku mukalilulla vadaka kararangal nirbandhamayi register cheyyirikkanam.')

duo('kcd169', 'vendor_deal', 'B', 'office', 'ഈ വീഡിയോ ആർക്കാണ്\nതീർച്ചയായും ആവശ്യം?', [('A', 'wide', 'രാഹുലേ, പുതിയതായി ബിസിനസ്\nതുടങ്ങുന്ന സുഹൃത്തുക്കൾ.'), ('V', 'V', 'നേഹ, കരാറുകൾ ഒപ്പിടുമ്പോൾ\nതെറ്റ് പറ്റാതിരിക്കാൻ.'), ('A', 'A', 'ഈ വിവരം അവർക്ക്\nവളരെ ഉപകാരപ്പെടും.'), ('V', 'wide', 'ഇത് അവർക്ക് അയച്ചു കൊടുക്കൂ.')],
 'പുതിയ സംരംഭകൻ\nകൂട്ടുകാരന് അയക്കൂ', topics.CTAS['contract'][0], theme='new',
 cap_ml='ബിസിനസ് കരാറുകളെക്കുറിച്ച് അറിയാൻ ആഗ്രഹിക്കുന്ന നിങ്ങളുടെ കൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this reel to a friend who is starting a new business.',
 cap_mg='Biznes kararangalekkurichu ariyaan agrahikkum ningalude koottukaran ithu ayachu kodukku.')

desk('kck006', 'vendor_deal', 'A', 'സപ്ലയർ കരാർ ഇല്ലാതെ\nസാധനം വാങ്ങാറുണ്ടോ?', [('W', 'wide', 'സപ്ലയർ കരാറിൽ സാധനം വൈകിയാൽ എന്ത് ചെയ്യുമെന്ന് എഴുതണോ?'), ('K', 'react:shock', 'തീർച്ചയായും. അല്ലെങ്കിൽ വൈകുമ്പോഴുള്ള നഷ്ടം നീ തന്നെ സഹിക്കേണ്ടി വരും.'), ('W', 'close', 'സാധനം വൈകിയാൽ നഷ്ടപരിഹാരം കിട്ടില്ലേ?'), ('K', 'panel:docs', 'ജോൺസൺ തന്റെ സപ്ലയറുമായി ഡെലിവറി സമയവും വിലയും എഴുതി ഒപ്പിട്ടു.'), ('W', 'think:calendar', 'ഇങ്ങനെ വ്യവസ്ഥകൾ എഴുതിയാൽ തർക്കങ്ങൾ ഒഴിവാക്കാൻ പറ്റുമോ?'), ('K', 'panel:shield', 'കരാറിൽ ഡെലിവറി തീയതിയും തർക്കങ്ങൾ പരിഹരിക്കാനുള്ള വഴിയും വേണം.'), ('K', 'panel:certificate', 'കേരളത്തിൽ കരാറുകൾ സ്റ്റാമ്പ് ആക്ട് പ്രകാരം സ്റ്റാമ്പ് ചെയ്തിരിക്കണം.'), ('W', 'gag:papers', 'സ്റ്റാമ്പ് ചെയ്യാത്ത കരാർ കോടതിയിൽ തെളിവായി സ്വീകരിക്കില്ലേ!'), ('K', 'react:laugh', 'അതെ, ഡ്യൂട്ടിയും പിഴയും ഒടുക്കാതെ തെളിവായി എടുക്കില്ല.')],
 'സപ്ലയർ കരാറിൽ\nവ്യവസ്ഥകൾ വ്യക്തമാക്കൂ', topics.CTAS['contract'][1], example='ജോൺസൺ', theme='faq', opener='docs',
 cap_ml='വ്യാപാരത്തിൽ സപ്ലയർ കരാറുകൾ വളരെ പ്രധാനമാണ്. ഡെലിവറി തീയതി, ഗുണനിലവാരം എന്നിവ കരാറിൽ വ്യക്തമായി എഴുതണം. സ്റ്റാമ്പ് ചെയ്യാത്ത കരാറുകൾ തെളിവായി സ്വീകരിക്കാൻ ബുദ്ധിമുട്ടാണ്. നിങ്ങളുടെ ബിസിനസ് കരാറുകളിൽ എന്തൊക്കെ സംശയങ്ങളാണ് ഉള്ളത്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും. VENDOR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Vendor agreements must clearly specify delivery timelines and dispute resolution clauses. Under the Kerala Stamp Act, improperly stamped documents face penalties before being admitted as evidence. Comment VENDOR for more info.',
 cap_mg='Vendar kararaukalil delivery samayam enniva krithyamayi ezhuthenam. Kerala Stamp Act prakaram stamp cheyyatha kararukal thelivayi sweekarikkilla. Ningalkku enthanu samshayam? Comment cheyyu. Comment VENDOR for details.')

desk('kck007', 'client_deal', 'A', 'ക്ലയന്റുമായുള്ള ബിസിനസ് കരാറിൽ\nഎക്സ്ട്രാ വർക്ക് എഴുതാറുണ്ടോ?', [('W', 'wide', 'ക്ലയന്റുമായുള്ള ബിസിനസ് കരാറിൽ എക്സ്ട്രാ പണി ചെയ്താൽ പണം ചോദിക്കാമോ?'), ('K', 'react:mouth', 'കരാറിൽ അത് എഴുതിയിട്ടില്ലെങ്കിൽ ക്ലയന്റ് അധിക തുക തരില്ല.'), ('W', 'close', 'പറഞ്ഞ പണിക്ക് പുറമേ ചെയ്യുന്നത് ചോദിക്കാൻ കഴിയില്ലേ?'), ('K', 'panel:laptop', 'സന്ധ്യ തന്റെ സർവീസ് ബിസിനസിൽ കരാർ ഉണ്ടാക്കുമ്പോൾ സ്കോപ്പ് ഓഫ് വർക്ക് കൃത്യമായി എഴുതി.'), ('K', 'panel:docs', 'അധിക ജോലി വന്നാൽ കൂടുതൽ തുകയും സമയവും വേണമെന്ന് കരാറിൽ ചേർത്തതുകൊണ്ട് തർക്കം ഒഴിവായി.'), ('W', 'think:phone', 'ഫോൺ വഴിയോ ഇമെയിൽ വഴിയോ പറഞ്ഞാൽ പോരേ?'), ('K', 'panel:signature', 'മെസ്സേജുകൾ സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട കരാറാണ് ഏറ്റവും ശക്തമായ തെളിവ്.'), ('K', 'panel:approved', 'ഇൻവെസ്റ്റർമാർ വരുമ്പോഴും നിങ്ങളുടെ പ്രധാന ഉപഭോക്തൃ കരാറുകൾ പരിശോധിക്കും.'), ('W', 'gag:shake', 'കരാർ ഇല്ലാതെ പണി ചെയ്താൽ പണി പാളുമെന്ന് സാരം!'), ('K', 'wide', 'അതെ, ജോലി തുടങ്ങും മുമ്പ് കരാർ ഒപ്പിടാൻ ശ്രദ്ധിക്കൂ.')],
 'കരാറിൽ പണിയുടെ\nഅതിര് വ്യക്തമാക്കൂ', topics.CTAS['contract'][0], example='സന്ധ്യ', theme='new', opener='office',
 cap_ml='ക്ലയന്റ് സർവീസ് കരാറുകളിൽ ചെയ്യുന്ന ജോലിയുടെ വ്യാപ്തിയും അധിക ജോലി വന്നാലുള്ള നിരക്കുകളും വ്യക്തമാക്കണം. വാട്സാപ്പ് മെസ്സേജുകളേക്കാൾ ഒപ്പിട്ട കരാറുകളാണ് തെളിവായി നിൽക്കുക. ഇൻവെസ്റ്റർ പരിശോധനയിലും ഇവ പ്രധാനമാണ്. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ! CONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Client agreements should clearly define the scope of work and payment terms for additional work. Signed written contracts are much stronger than chat messages. Comment CONTRACT to know more.',
 cap_mg='Client kararukalil scope of work krithyamayi ezhuthanam. Extra work vannal athinte payment terms kararil undavanam. Signed contract aanu eppozhum nallathu. Comment CONTRACT for info.')

