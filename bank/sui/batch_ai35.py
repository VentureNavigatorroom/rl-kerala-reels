# sui: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud239', 'grant_seeker', 'B', 'library', 'DPIIT കിട്ടി.\nപിന്നെ ടാക്സ് ഹോളിഡേ തനിയെ വരുമോ?', [('A', 'wide', 'അനൂപേ, ഞങ്ങൾക്ക് DPIIT അംഗീകാരം ലഭിച്ചു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇനി ടാക്സ് ഒഴിവ് ഓട്ടോമാറ്റിക്കായി കിട്ടുമോ?'), ('A', 'A', 'ഇല്ല, അതൊരു പ്രത്യേക അപേക്ഷയാണ്.'), ('V', 'wide', 'ഇന്റർ-മിനിസ്റ്റീരിയൽ ബോർഡ് അത് അംഗീകരിക്കണം.')],
 'ടാക്സ് ഹോളിഡേ,\nതനിയെ ലഭിക്കില്ല.', topics.CTAS['sui'][1], theme='crm',
 cap_ml='DPIIT കിട്ടിയാൽ ടാക്സ് ഒഴിവ് ഉടൻ ലഭിക്കുമോ?\nഇതിനുള്ള പ്രത്യേക നടപടിക്രമം എന്താണ്?\nനിങ്ങളുടെ സംരംഭത്തിന് ഇത് ബാധകമാണോ?',
 cap_en='Does DPIIT recognition give automatic tax holiday?\nWhat is the separate application process?\nIs this applicable to your startup?',
 cap_mg='DPIIT kittiyal tax holiday automatic aano?\nSeparate application process entannu?\nNingalude startup-inu ithu undo?')

duo('ut243', 'tech_founder', 'A', 'home', '3 കാര്യം:\nDPIIT അംഗീകാരം നൽകുന്ന പ്രധാന ഇളവുകൾ', [('A', 'wide', 'അരുണേ, സ്റ്റാർട്ടപ്പുകൾക്ക് സർക്കാരിൽ നിന്ന് പല അനുകൂല്യങ്ങളുമുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, ഇത് ഏതൊക്കെ കാര്യങ്ങളിലാണ് ലഭിക്കുന്നത്?'), ('A', 'A', 'പേറ്റന്റ് ഫീസിൽ ഇളവ്, സ്വയം സാക്ഷ്യപ്പെടുത്തൽ,'), ('V', 'wide', 'പിന്നെ എളുപ്പത്തിലുള്ള ടെൻഡർ പങ്കാളിത്തം.')],
 'മൂന്ന് പ്രധാന ഇളവുകൾ,\nശ്രദ്ധിക്കുക.', topics.CTAS['sui'][1], theme='tip',
 cap_ml='DPIIT അംഗീകാരം നൽകുന്ന പ്രധാന ഇളവുകൾ എന്തൊക്കെയാണ്?\nഈ ആനുകൂല്യങ്ങൾ എങ്ങനെ പ്രയോജനപ്പെടുത്താം?\nനിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are the main rebates given by DPIIT recognition?\nHow to use these benefits?\nSend this to your friends.',
 cap_mg='DPIIT nalkunna main rebates entannu?\nIthu eppadi use cheyyam?\nIthu friends-inu anuppuka.')

duo('ud244', 'grant_seeker', 'B', 'office', 'തൊഴിൽ നിയമങ്ങൾ.\nDPIIT കമ്പനികൾക്ക് എന്ത് ഇളവ്?', [('A', 'wide', 'രാഹുലേ, തൊഴിൽ, പരിസ്ഥിതി നിയമങ്ങൾ പാലിക്കാൻ പ്രയാസമാണ്.'), ('V', 'V', 'നേഹ, സ്റ്റാർട്ടപ്പുകൾക്ക് എന്തെങ്കിലും ഇളവുണ്ടോ?'), ('A', 'A', 'അതെ, സ്വയം സാക്ഷ്യപ്പെടുത്തൽ സൗകര്യം ലഭിക്കും.'), ('V', 'wide', 'ചില വർഷത്തേക്ക് പരിശോധനകളിൽ ഇളവുണ്ടാകും.')],
 'സ്വയം സാക്ഷ്യപ്പെടുത്തൽ,\nവലിയ ആശ്വാസം.', topics.CTAS['sui'][0], theme='faq',
 cap_ml='തൊഴിൽ നിയമങ്ങളിൽ സ്റ്റാർട്ടപ്പുകൾക്ക് എന്ത് ഇളവുകളാണുള്ളത്?\nസ്വയം സാക്ഷ്യപ്പെടുത്തൽ എങ്ങനെയാണ് പ്രവർത്തിക്കുന്നത്?\nനിങ്ങളുടെ സംരംഭത്തിൽ ഇത് ബാധകമാണോ?',
 cap_en='What labor law relaxations are there for startups?\nHow does self-certification work?\nIs this applicable to your business?',
 cap_mg='Labour law relaxations startup-nukku undo?\nSelf-certification eppadi work cheyyum?\nIthu ningalude business-il undoo?')

desk('uk010', 'grant_seeker', 'A', 'ഡി.പി.ഐ.ഐ.ടി കിട്ടാൻ\nഎന്താണ് വഴി?', [('W', 'wide', 'ഡി.പി.ഐ.ഐ.ടി രജിസ്ട്രേഷൻ കിട്ടാൻ വിഷ്ണുവിന് എന്തൊക്കെ വേണം?'), ('K', 'react:shock', 'എല്ലാം കിട്ടില്ല. പക്ഷേ അവൻ നിബന്ധനകൾ അറിയണം.'), ('W', 'close', 'പ്രൊപ്രൈട്ടർഷിപ്പിന് കിട്ടുമോ?'), ('K', 'panel:docs', 'പ്രൊപ്രൈട്ടർഷിപ്പിന് കിട്ടില്ല, കമ്പനി വേണം.'), ('K', 'panel:scale', 'തുടങ്ങി പത്ത് വർഷത്തിൽ താഴെ ആകണം.'), ('W', 'think:laptop', 'ടേൺഓവർ എത്രയാണ് വേണ്ടത്?'), ('K', 'panel:warning', 'ഇരുനൂറ് കോടിയിൽ താഴെയായിരിക്കണം.'), ('K', 'panel:growth', 'ഇന്നോവേഷൻ അല്ലെങ്കിൽ സ്കേലബിൾ മോഡൽ വേണം.'), ('W', 'gag:papers', 'ഇത്രയും കാര്യങ്ങൾ ശ്രദ്ധിക്കണോ!'), ('K', 'wide', 'ശരിയായി മനസ്സിലാക്കി മുന്നോട്ട് പോകൂ.'), ('W', 'close', 'തീർച്ചയായും നോക്കാം.')],
 'വ്യവസ്ഥകൾ അറിയൂ\nതുടങ്ങാം', topics.CTAS['sui'][0], example='വിഷ്ണു', theme='faq', opener='certificate',
 cap_ml='ഡി.പി.ഐ.ഐ.ടി അംശീകാര വ്യവസ്ഥകൾ എന്തൊക്കെയാണെന്ന് അറിയുക.',
 cap_en='DPIIT recognition criteria for startups.',
 cap_mg='DPIIT recognition criteria.')

