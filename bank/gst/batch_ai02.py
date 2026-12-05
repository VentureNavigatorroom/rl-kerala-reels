# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd110', 'trader', 'B', 'library', 'കച്ചവടം വളരുമ്പോൾ\nപരിധി എത്രായി?', [('A', 'wide', 'അനൂപേ, കേരളത്തിൽ ചരക്ക് വിൽപന നടത്തുന്ന കടയ്ക്ക് പരിധി എന്ത്?'), ('V', 'V', 'ഗ്രീഷ്മേ, വർഷം നാൽപത് ലക്ഷം കവിയുമ്പോൾ രജിസ്ട്രേഷൻ വേണം.'), ('A', 'A', 'ഈ പരിധി കണക്കാക്കുന്നത് എങ്ങനെയാണ്?'), ('V', 'wide', 'മൊത്തത്തിലുള്ള വിൽപന തുക അടിസ്ഥാനമാക്കിയാണ് ഇത്.')],
 'വിൽപന പരിധി\nശ്രദ്ധയോടെ നോക്കുക', topics.CTAS['gst'][0], theme='new',
 cap_ml='കേരളത്തിൽ ചരക്ക് വിൽപന നടത്തുന്ന സ്ഥാപനങ്ങളുടെ വിൽപന നാൽപത് ലക്ഷം കവിയുമ്പോൾ ജി.എസ്.ടി. രജിസ്ട്രേഷൻ എടുക്കണം. നിങ്ങളുടെ ബിസിനസ് ഈ പരിധിക്ക് മുകളിലാണോ?',
 cap_en='For businesses selling goods in Kerala, GST registration is required when aggregate turnover exceeds 40 lakhs. Is your business above this limit?',
 cap_mg='Keralathil charakku vilpana nadathunna sthapanangalude vilpana 40 lakh kaviyumbol GST registration edukkanam. Ningalude business ee limitukku mukalilano?')

duo('gd111', 'service_pro', 'B', 'rooftop', 'സേവന മേഖലയിലാണോ?\nപരിധി എത്രയാണ്?', [('A', 'wide', 'ശ്യാമേ, സർവീസ് നൽകുന്ന ബിസിനസുകൾക്ക് പരിധി എത്രയാണ്?'), ('V', 'V', 'ആര്യേ, ഇരുപത് ലക്ഷം രൂപയാണ് സേവനങ്ങൾക്കുള്ള പരിധി.'), ('A', 'A', 'ഈ തുക കവിഞ്ഞാൽ ഉടൻ നടപടി എടുക്കണം.'), ('V', 'wide', 'സേവനങ്ങൾക്ക് ഈ നിയമം കൃത്യമായി പാലിക്കുക.')],
 'സേവന പരിധി\nമനസ്സിലാക്കി ചെയ്യുക', topics.CTAS['gst'][1], theme='faq',
 cap_ml='സേവനങ്ങൾ നൽകുന്ന ബിസിനസുകൾക്ക് വാർഷിക വിൽപന ഇരുപത് ലക്ഷം കവിയുമ്പോഴാണ് ജി.എസ്.ടി. രജിസ്ട്രേഷൻ ആവശ്യമായി വരുന്നത്. നിങ്ങളുടെ സേവനങ്ങൾ എന്തൊക്കെയാണ്?',
 cap_en='For service providers, GST registration is needed when annual turnover crosses 20 lakhs. What kind of services do you offer?',
 cap_mg='Sevanangal nalkunna businessukalkku varshika vilpana 20 lakh kaviyumbolanu GST registration avashyamayi varunnathu. Ningalude sevanangal entrespective anoo?')

duo('gd112', 'new_company', 'B', 'metro', 'പുതിയ കമ്പനി തുടങ്ങിയോ?\nരേഖകൾ തയ്യാറാണോ?', [('A', 'wide', 'കിരണേ, രജിസ്ട്രേഷന് ആവശ്യമായ പ്രധാന രേഖകൾ ഏവയാണ്?'), ('V', 'V', 'അഞ്ജലീ, പാൻ കാർഡും ആധാർ നമ്പറും നിർബന്ധമാണ്.'), ('A', 'A', 'കൂടാതെ ബിസിനസ് വിലാസവും ബാങ്ക് വിവരങ്ങളും വേണം.'), ('V', 'wide', 'എല്ലാ രേഖകളും കൃത്യമായി കയ്യിൽ കരുതുക.')],
 'ശരിയായ രേഖകൾ\nസമയം ലാഭിക്കും', topics.CTAS['gst'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് രജിസ്ട്രേഷന് പാൻ, ആധാർ, വിലാസ തെളിവ്, ബാങ്ക് വിവരങ്ങൾ എന്നിവ ആവശ്യമാണ്. ആവശ്യമായ രേഖകൾ എന്തൊക്കെയാണെന്ന് അറിയാൻ കമന്റ് ചെയ്യൂ.',
 cap_en='PAN, Aadhaar, address proof, and bank details are needed for new registration. Comment below to know the required documents.',
 cap_mg='Puthiya business registrationinu PAN, Aadhaar, vilasa thelivu, bank விவரങ്ങൾ enniva avashyamanu. Avashyamaaya rekhakal enthennu ariyân comment cheyyoo.')

duo('gd113', 'nri_business', 'B', 'home', 'പ്രവാസി സംരംഭകർക്ക്\nഅറിയാൻ ഒരു കാര്യം', [('A', 'wide', 'അരുണേ, പുറത്തുനിന്ന് ബിസിനസ് നടത്തുമ്പോൾ ജി.എസ്.ടി. വേണോ?'), ('V', 'V', 'സ്നേഹേ, ഇടപാടുകളുടെ സ്വഭാവം അനുസരിച്ചാണ് ഇത് വരുന്നത്.'), ('A', 'A', 'അന്തർ സംസ്ഥാന സേവനങ്ങൾ പ്രത്യേകം പരിശോധിക്കണം.'), ('V', 'wide', 'നിയമങ്ങൾ അറിഞ്ഞ് മാത്രം മുന്നോട്ട് പോവുക.')],
 'പ്രവാസി സംരംഭകർ\nനിയമങ്ങൾ അറിയുക', topics.CTAS['gst'][1], theme='faq',
 cap_ml='പ്രവാസികൾ നാട്ടിൽ നടത്തുന്ന ബിസിനസുകൾക്ക് ജി.എസ്.ടി. ബാധകമാകുന്നത് എപ്പോഴാണെന്ന് അറിയാമോ? സംശയങ്ങൾ താഴെ ചോദിക്കൂ.',
 cap_en='Do you know when GST becomes applicable for businesses started by NRIs back home? Ask your doubts below.',
 cap_mg='Pravasigal nattil nadathunna businessukalkku GST badhakamakunathu eppozhanennu ariyamo? Sanchayangal thazhe chodikku.')

duo('gd114', 'trader', 'B', 'office', 'റിട്ടേൺ നൽകാൻ\nവൈകിയാൽ എന്ത്?', [('A', 'wide', 'രാഹുലേ, മാസാവസാന റിട്ടേൺ വൈകിയാൽ പിഴയുണ്ടോ?'), ('V', 'V', 'നേഹ, ദിവസേനയുള്ള ലേറ്റ് ഫീ നൽകേണ്ടി വരും.'), ('A', 'A', 'വിൽപന ഇല്ലാത്ത മാസത്തിലും റിട്ടേൺ വേണം.'), ('V', 'wide', 'കൃത്യസമയത്ത് റിട്ടേൺ സമർപ്പിക്കുക.')],
 'സമയബന്ധിതമായി\nറിട്ടേൺ നൽകുക', topics.CTAS['gst'][0], theme='new',
 cap_ml='ജി.എസ്.ടി. റിട്ടേൺ സമർപ്പിക്കാൻ വൈകിയാൽ ലേറ്റ് ഫീ നൽകേണ്ടി വരും. വിൽപ്പന ഇല്ലെങ്കിലും നിശ്ചിത റിട്ടേൺ നൽകേണ്ടതുണ്ട്.',
 cap_en='Delaying GST returns will attract late fees. Returns must be filed even in months with no sales.',
 cap_mg='GST return samarpikkan vaikiyaal late fee nalkendi varum. Vilpana illenkilum nishchitha return nalkendathu undu.')

duo('gt115', 'service_pro', 'A', 'classroom', '3 കാര്യം:\nജി.എസ്.ടി. രജിസ്ട്രേഷൻ', [('A', 'wide', 'ആദർശേ, ആദ്യം പരിധി കൃത്യമായി മനസ്സിലാക്കുക.'), ('V', 'V', 'നിമ്മീ, രണ്ടാമത് ആവശ്യമായ രേഖകൾ ശേഖരിക്കുക.'), ('A', 'A', 'മൂന്നാമത് സമയത്തിന് അപേക്ഷ നൽകുക.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ശ്രദ്ധിക്കുക.')],
 'കൃത്യമായ അറിവ്\nവിജയത്തിലേക്ക് നയിക്കും', topics.CTAS['gst'][1], theme='tip',
 cap_ml='ജി.എസ്.ടി. രജിസ്ട്രേഷൻ എടുക്കുമ്പോൾ അറിഞ്ഞിരിക്കേണ്ട പ്രധാനപ്പെട്ട മൂന്ന് കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കൂ. ഈ വിവരങ്ങൾ ഉപകാരപ്രദമായോ?',
 cap_en='Look at the three important things to know while taking GST registration. Did you find this useful?',
 cap_mg='GST registration edukkumbol arinjirikkanḍa pradhanappetta moonnu karyangal enthennu nokku. Ee vivarangal upakarapradamayo?')
