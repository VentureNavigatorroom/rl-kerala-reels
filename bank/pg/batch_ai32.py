# pg: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pgd157', 'proprietor_pg', 'A', 'office', 'ഓൺലൈൻ പണം വരാൻ\nKYC എന്തുകൊണ്ട്?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് അക്കൗണ്ടിലേക്ക് പണം വരാൻ ഗേറ്റ്\u200cവേ KYC വേണം.'), ('V', 'V', 'നേഹ, ഇത് റിസർവ് ബാങ്ക് നിയമപ്രകാരമുള്ള പരിശോധനയാണ്.'), ('A', 'A', 'ആദ്യം ഐഡന്റിറ്റിയും അഡ്രസ്സ് പ്രൂഫും നൽകണം.'), ('V', 'wide', 'ശരിയായ രേഖകൾ നൽകിയാൽ പണമിടപാടുകൾ എളുപ്പമാകും.')],
 'നിയമങ്ങൾ അറിഞ്ഞ്\nബിസിനസ് ചെയ്യാം', topics.CTAS['pg'][0], theme='faq',
 cap_ml='ഓൺലൈൻ പണം സ്വീകരിക്കാൻ ഗേറ്റ്\u200cവേ KYC എങ്ങനെ സഹായിക്കുന്നു എന്ന് നോക്കൂ. നിങ്ങളുടെ ബിസിനസിൽ ഇത് ചെയ്തിട്ടുണ്ടോ?',
 cap_en='Learn why payment gateway KYC is mandatory for your online business transactions.',
 cap_mg='Online payment gateway-kku KYC ethendu cheyythu ennu nokku. Ningalude business-il ithu cheythittundo?')

duo('pgd159', 'online_seller_pg', 'B', 'rooftop', 'ഗേറ്റ്\u200cവേ അപേക്ഷയിൽ\nപേര് മാറുന്നോ?', [('A', 'wide', 'ശ്യാമേ, പാൻ കാർഡിലെയും ബാങ്ക് അക്കൗണ്ടിലെയും പേര് വ്യത്യാസമുണ്ടോ?'), ('V', 'V', 'ആര്യേ, പേരിൽ ചെറിയ വ്യത്യാസം വന്നാൽ അപേക്ഷ തടസ്സപ്പെടാം.'), ('A', 'A', 'എല്ലാ രേഖകളിലും ബിസിനസ് പേര് ഒരേപോലെ ആയിരിക്കണം.'), ('V', 'wide', 'പേരിലെ ഒരേപോലെയുള്ള കൃത്യത അനുമതി വേഗത്തിലാക്കും.')],
 'പേരിലെ ചെറിയ മാറ്റം\nവലിയ തടസ്സമാകും', topics.CTAS['pg'][0], theme='faq',
 cap_ml='രേഖകളിലെ പേരുകൾ തമ്മിൽ വ്യത്യാസം ഉണ്ടായാൽ എന്ത് സംഭവിക്കും? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='What happens if there is a mismatch in names across documents?',
 cap_mg='Documents-ile perukal thammil vyathyasam undayal enthu sambhavikkum? Ningalude samshayangal comment cheyyu.')

duo('pgd161', 'service_pro_pg', 'B', 'home', 'സെറ്റിൽമെന്റ് അക്കൗണ്ട്\nആരുടെ പേരിൽ വേണം?', [('A', 'wide', 'അരുണേ, ഓൺലൈൻ പണം വരുന്ന അക്കൗണ്ട് ഏത് പേരിൽ ആയിരിക്കണം?'), ('V', 'V', 'സ്നേഹേ, സെറ്റിൽമെന്റ് ബാങ്ക് അക്കൗണ്ട് ബിസിനസിന്റെ പേരിൽ തന്നെ വേണം.'), ('A', 'A', 'വ്യക്തിഗത അക്കൗണ്ട് നൽകിയാൽ അനുമതി ലഭിക്കില്ല.'), ('V', 'wide', 'ബിസിനസ് പേരിൽ അക്കൗണ്ട് ഉണ്ടെന്ന് ഉറപ്പാക്കുക.')],
 'ബാങ്ക് അക്കൗണ്ട്\nബിസിനസ് പേരിൽ തന്നെ', topics.CTAS['pg'][0], theme='crm',
 cap_ml='സെറ്റിൽമെന്റ് ബാങ്ക് അക്കൗണ്ട് ഏത് പേരിൽ ആയിരിക്കണം? നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ, ഞങ്ങൾ മറുപടി നൽകാം.',
 cap_en='Whose name should the settlement bank account be in?',
 cap_mg='Settlement bank account ethu peril ayirikkanam? Ningalude samshayangal comment cheyyu.')

duo('pgd162', 'proprietor_pg', 'B', 'classroom', 'വീഡിയോ കെവൈസിക്ക്\nഈ രേഖകൾ വേണം', [('A', 'wide', 'ആദർശേ, ഗേറ്റ്\u200cവേയ്ക്കായുള്ള വീഡിയോ കെവൈസി ചെയ്യുമ്പോൾ എന്തൊക്കെ വേണം?'), ('V', 'V', 'നിമ്മീ, ഒറിജിനൽ പാൻ കാർഡും ഐഡന്റിറ്റി പ്രൂഫും കയ്യിൽ കരുതണം.'), ('A', 'A', 'മുൻപുള്ള സി കെവൈസി രേഖകൾ ഉണ്ടെങ്കിൽ വേഗത്തിൽ നടക്കും.'), ('V', 'wide', 'എല്ലാ രേഖകളും കൃത്യമായി കാണിച്ചാൽ പരിശോധന പെട്ടെന്ന് തീരും.')],
 'വീഡിയോ പരിശോധന\nലളിതമായി പൂർത്തിയാക്കാം', topics.CTAS['pg'][1], theme='faq',
 cap_ml='വീഡിയോ കെവൈസി ചെയ്യുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? കമന്റ് ചെയ്ത് സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='What are the important things to keep ready during video KYC?',
 cap_mg='Video KYC cheyumbol shraddikkenda pradhana karyangal enthenkayaanu? Comment cheyyu.')
