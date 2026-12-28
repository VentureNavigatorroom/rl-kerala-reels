# inv: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('vt233', 'founder_raising', 'B', 'classroom', '3 കാര്യം:\nനിക്ഷേപം എടുക്കുന്നതിന് മുൻപ്.', [('A', 'wide', 'ആദർശേ, എല്ലാ നിക്ഷേപകരും ആദ്യം നോക്കുന്നത് രേഖകളാണ്.'), ('V', 'V', 'നിമ്മീ, കമ്പനിയുടെ ഘടനയും അനുയോജ്യമാണോ എന്ന് നോക്കുക.'), ('A', 'A', 'നിയമപരമായ എല്ലാ നടപടികളും കൃത്യമായി പാലിക്കുക.'), ('V', 'wide', 'വിവരങ്ങൾ അറിഞ്ഞ് മാത്രം മുന്നോട്ട് പോവുക.')],
 'കൃത്യമായ തയ്യാറെടുപ്പുകൾ\nവിജയം തരും', topics.CTAS['inv'][0], theme='tip',
 cap_ml='നിക്ഷേപങ്ങൾ സ്വീകരിക്കുന്നതിന് മുൻപ് അറിഞ്ഞിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ. ഈ ടിപ്പ് നിങ്ങളുടെ സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three things to keep in mind before raising investments. Send this to someone starting a business.',
 cap_mg='3 karyangal: Nishedham edukkum munpu ariyendathu. Send this to your friend starting a business.')

desk('vk014', 'angel', 'A', 'ഇസ്മായിൽ ഫണ്ട് എടുത്താൽ\nകുഴപ്പമാകുമോ?', [('W', 'wide', 'ഇസ്മായിൽ ഫണ്ട് എടുത്താൽ കുഴപ്പമാകുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം എടുക്കാനാകൂ.'), ('W', 'close', 'മറ്റ് സ്ഥാപനങ്ങൾക്ക് പറ്റില്ലേ?'), ('K', 'panel:approved', 'അവൻ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി ആയാണ് നിക്ഷേപം സ്വീകരിച്ചത്.'), ('K', 'panel:certificate', 'പാർട്ട്ണർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഷെയറുകൾ നൽകാൻ കഴിയില്ല.'), ('W', 'think:office', 'അപ്പോൾ ആദ്യം കമ്പനി വേണമല്ലേ?'), ('K', 'panel:bank', 'കുടുംബത്തിൽ നിന്ന് പണം വാങ്ങിയാലും കമ്പനി വഴി തന്നെ ചെയ്യണം.'), ('K', 'panel:docs', 'നിയമപരമായ കരാറുകളും ഫയലിംഗും ഇതിനായി നിർബന്ധമാണ്.'), ('W', 'gag:papers', 'എല്ലാം രേഖകളോടെ ചെയ്യണം!'), ('K', 'react:laugh', 'കൃത്യമായ ഘടനയോടെ മുന്നോട്ട് പോകൂ.'), ('W', 'close', 'തീർച്ചയായും ശ്രദ്ധിക്കാം.')],
 'കൃത്യമായ ഘടനയോടെ\nനിക്ഷേപം നേടുക', topics.CTAS['inv'][0], example='ഇസ്മായിൽ', theme='faq', opener='docs',
 cap_ml='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ കഴിയൂ. പാർട്ട്ണർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഷെയറുകൾ നൽകാനാവില്ല. കൃത്യമായ നിയമങ്ങൾ പാലിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Only private limited companies can accept equity investments. Partnerships cannot issue shares. Proper legal documentation and compliance are essential for all investments.',
 cap_mg='പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിക്ക് മാത്രമേ ഇക്വിറ്റി നിക്ഷേപം സ്വീകരിക്കാൻ കഴിയൂ. പാർട്ട്ണർഷിപ്പ് സ്ഥാപനങ്ങൾക്ക് ഷെയറുകൾ നൽകാനാവില്ല. കൃത്യമായ നിയമങ്ങൾ പാലിക്കണം. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?')

desk('vk015', 'founder_raising', 'A', 'ഉമ നിക്ഷേപത്തിന്റെ പണം\nഉടൻ ചെലവാക്കാൻ പാടില്ലേ?', [('W', 'wide', 'ഉമ നിക്ഷേപത്തിന്റെ പണം ഉടൻ ചെലവാക്കാൻ പാടില്ലേ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ പിഎഎസ്-ത്രി ഫയൽ ചെയ്യുന്നത് വരെ ആ പണം തൊടാൻ പാടില്ല.'), ('W', 'close', 'അക്കൗണ്ടിൽ വന്നില്ലേ പിന്നെ എന്താ?'), ('K', 'panel:docs', 'അവൾ നിക്ഷേപകരിൽ നിന്നും പണം സ്വീകരിച്ച ശേഷം കൃത്യസമയത്ത് നടപടികൾ പൂർത്തിയാക്കി.'), ('K', 'panel:clock', 'പണം ലഭിച്ച് നിശ്ചിത ദിവസത്തിനുള്ളിൽ ഷെയർ അലോട്ട്മെന്റ് നടത്തി പിഎഎസ്-ത്രി ഫയൽ ചെയ്യണം.'), ('W', 'think:warning', 'വൈകിയാൽ എന്തെങ്കിലും പ്രശ്നമുണ്ടോ?'), ('K', 'panel:notice', 'സമയത്തിനുള്ളിൽ അലോട്ട് ചെയ്തില്ലെങ്കിൽ പണം തിരികെ നൽകേണ്ടി വരും.'), ('K', 'panel:bank', 'നിക്ഷേപകരുടെ സ്വന്തം ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് മാത്രമായിരിക്കണം പണം വരേണ്ടത്.'), ('W', 'gag:shake', 'വളരെ ശ്രദ്ധയോടെ വേണം കാര്യങ്ങൾ ചെയ്യാൻ!'), ('K', 'wide', 'നിയമപരമായ വഴികൾ മാത്രം പിന്തുടരുക.'), ('W', 'close', 'തീർച്ചയായും മനസ്സിലായി.')],
 'നിയമപരമായ വഴികൾ\nമാത്രം പിന്തുടരുക', topics.CTAS['inv'][1], example='ഉമ', theme='faq', opener='bank',
 cap_ml='നിക്ഷേപമായി ലഭിക്കുന്ന പണം പിഎഎസ്-ത്രി ഫയൽ ചെയ്യുന്നത് വരെ ഉപയോഗിക്കാൻ പാടില്ല. നിക്ഷേപകരുടെ സ്വന്തം ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് മാത്രമാണ് പണം സ്വീകരിക്കേണ്ടത്. കൃത്യസമയത്ത് അലോട്ട്മെന്റ് നടപടികൾ പൂർത്തിയാക്കണം. നിബന്ധനകൾ എന്തൊക്കെയാണ്?',
 cap_en="Funds received from investors cannot be used until PAS-3 is filed. Money must come directly from the investor's bank account, and allotment must be completed within the stipulated time.",
 cap_mg='നിക്ഷേപമായി ലഭിക്കുന്ന പണം പിഎഎസ്-ത്രി ഫയൽ ചെയ്യുന്നത് വരെ ഉപയോഗിക്കാൻ പാടില്ല. നിക്ഷേപകരുടെ സ്വന്തം ബാങ്ക് അക്കൗണ്ടിൽ നിന്ന് മാത്രമാണ് പണം സ്വീകരിക്കേണ്ടത്. കൃത്യസമയത്ത് അലോട്ട്മെന്റ് നടപടികൾ പൂർത്തിയാക്കണം. നിബന്ധനകൾ എന്തൊക്കെയാണ്?')

