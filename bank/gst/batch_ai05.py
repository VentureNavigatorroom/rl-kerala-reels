# gst: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('gd130', 'online_seller', 'A', 'home', 'പാൻ നമ്പർ മാത്രം മതിയോ\nഓൺലൈൻ വിൽക്കാൻ?', [('A', 'wide', 'അരുണേ, ആമസോണിൽ കച്ചവടം തുടങ്ങി മൂന്ന് മാസം.'), ('V', 'V', 'സ്നേഹേ, പാൻ നമ്പർ മതിയോ എന്ന് നോക്കുകയാണ്.'), ('A', 'A', 'കേരളത്തിനകത്ത് മാത്രമാണെങ്കിൽ പാൻ എൻറോൾമെന്റ് മതി.'), ('V', 'wide', 'മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് ആണെങ്കിൽ ജി.എസ്.ടി. വേണം.')],
 'ഓൺലൈൻ വിൽപ്പനയിൽ\nസംസ്ഥാനം പ്രധാനം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ഓൺലൈൻ വഴി സാധനങ്ങൾ വിൽക്കുമ്പോൾ ജി.എസ്.ടി. നിയമങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം. ഇത് നിങ്ങളുടെ ബിസിനസിന് സഹായകരമാകും.',
 cap_en="Let's check the GST rules for online selling of goods. This will help your business.",
 cap_mg='Online vazhi sadhanam vilkkumbol GST rules enthenn nokkam. Ith ningalude businessinu sahajakamakum.')

duo('gd131', 'trader', 'A', 'office', 'ജി.എസ്.ടി. പരിധി കടന്നാൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, കച്ചവടം അറുപത് ലക്ഷം കടന്നു.'), ('V', 'V', 'നേഹ, ഇനി രജിസ്ട്രേഷൻ എടുക്കണോ?'), ('A', 'A', 'നാൽപ്പത് ലക്ഷം കവിഞ്ഞാൽ സാധനങ്ങൾക്ക് ജി.എസ്.ടി. നിർബന്ധമാണ്.'), ('V', 'wide', 'വൈകാതെ അപേക്ഷ നൽകുക.')],
 'പരിധി കഴിഞ്ഞാൽ\nഉടൻ രജിസ്റ്റർ ചെയ്യുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='കച്ചവടം പരിധി കടക്കുമ്പോൾ ജി.എസ്.ടി. എടുക്കേണ്ടതിന്റെ ആവശ്യകത എന്താണ്? നിങ്ങളുടെ സംശയങ്ങൾക്ക് ഉത്തരങ്ങൾ അറിയാം.',
 cap_en='Why is it necessary to take GST when turnover crosses the limit? Get answers to your doubts.',
 cap_mg='Kachavadam paridhi kadakkumbol GST edukkendathinte aavashyakat enthanu? Ningalude sanshayangalkk utharangal ariyam.')

duo('gd133', 'new_company', 'B', 'library', 'ജി.എസ്.ടി. അപ്രൂവൽ\nകിട്ടാൻ എത്ര ദിവസം?', [('A', 'wide', 'അനൂപേ, പുതിയ കമ്പനിക്ക് ജി.എസ്.ടി. കൊടുത്തു.'), ('V', 'V', 'ഗ്രീഷ്മേ, അനുമതി കിട്ടാൻ എത്ര നാളാകും?'), ('A', 'A', 'കുറഞ്ഞ റിസ്ക് ഉള്ള അപേക്ഷകൾ മൂന്ന് ദിവസത്തിൽ കിട്ടും.'), ('V', 'wide', 'മറ്റുള്ളവയ്ക്ക് ഏഴ് ദിവസം വരെയാകാം.')],
 'കൃത്യമായ രേഖകൾ\nവേഗത്തിൽ അനുമതി', topics.CTAS['gst'][0], theme='faq',
 cap_ml='ജി.എസ്.ടി. അപേക്ഷയ്ക്ക് എത്ര ദിവസത്തിനകം അംഗീകാരം ലഭിക്കും? പുതിയ നിയമങ്ങളിലെ വിവരങ്ങൾ നോക്കാം.',
 cap_en="Within how many days will approval for a GST application be received? Let's look at the new rules.",
 cap_mg='GST abekshakk ethu divasathinakam angikaram labhikkum? Puthiya niyamangalile vivarangal nokkam.')

duo('gd134', 'nri_business', 'A', 'metro', 'മറ്റ് സംസ്ഥാനത്തേക്ക്\nസേവനം നൽകിയാൽ?', [('A', 'wide', 'കിരണേ, ദുബായിലുള്ള ക്ലയന്റിന് പ്രോജക്റ്റ് ചെയ്തു.'), ('V', 'V', 'അഞ്ജലീ, ഇതൊരു ജി.എസ്.ടി. പ്രശ്നമാകുമോ?'), ('A', 'A', 'ഇടത്തരം സേവനങ്ങൾ ഇരുപത് ലക്ഷം വരെ ഒഴിവാക്കിയിട്ടുണ്ട്.'), ('V', 'wide', 'എന്നാൽ സാധനങ്ങൾക്ക് ഇത് ബാധകമല്ല.')],
 'മറ്റ് സംസ്ഥാന സേവനം\nനിയമങ്ങൾ അറിയുക', topics.CTAS['gst'][0], theme='crm',
 cap_ml='മറ്റ് സംസ്ഥാനങ്ങളിലേക്ക് സേവനം നൽകുമ്പോൾ ജി.എസ്.ടി. ബാധകമാകുന്നത് എങ്ങനെയെന്ന് പരിശോധിക്കാം.',
 cap_en="Let's check how GST becomes applicable when providing services to other states.",
 cap_mg='Matt sthalamkalilekku sevanam nalkumbol GST badhakamakuna eganeyenn parisodhikkam.')

duo('gt136', 'online_seller', 'A', 'gym', '3 കാര്യം:\nരജിസ്ട്രേഷൻ രേഖകൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ജി.എസ്.ടി. എടുക്കാൻ എന്തൊക്കെ വേണം?'), ('V', 'V', 'റിയാ, പാനും ആധാറും മാത്രം മതിയോ?'), ('A', 'A', 'പാൻ, ആധാർ, ബാങ്ക് രേഖകൾ എന്നിവ നിർബന്ധമാണ്.'), ('V', 'wide', 'സ്ഥലത്തിന്റെ ഉടമസ്ഥാവകാശ രേഖയും വേണം.')],
 'കൃത്യമായ രേഖകൾ\nഎളുപ്പത്തിൽ രജിസ്ട്രേഷൻ', topics.CTAS['gst'][1], theme='tip',
 cap_ml='ജി.എസ്.ടി. രജിസ്ട്രേഷന് ആവശ്യമായ പ്രധാന രേഖകൾ എന്തൊക്കെയാണെന്ന് അറിയാമോ? ഈ ടിപ്സ് ഉപകാരപ്പെടും.',
 cap_en='Do you know the main documents required for GST registration? These tips will be useful.',
 cap_mg='GST registration-u aavashyaya pradhana രേഖകൾ enthenn ariyamovo? Ee tips upakarappadum.')
