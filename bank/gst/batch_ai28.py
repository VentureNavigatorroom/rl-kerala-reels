# gst: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('gd243', 'online_seller', 'B', 'home', 'ഓൺലൈനിൽ വസ്ത്രങ്ങൾ വിൽക്കാൻ\nGST വേണോ?', [('A', 'wide', 'അരുണേ, ഓൺലൈനായി വസ്ത്രങ്ങൾ വിൽക്കാൻ GST നിർബന്ധമാണോ?'), ('V', 'V', 'സ്നേഹേ, എല്ലാ ഓൺലൈൻ കച്ചവടക്കാർക്കും GST വേണമെന്നില്ല.'), ('A', 'A', 'കേരളത്തിനകത്ത് മാത്രം വിൽക്കുന്നവർക്ക് പാൻ അടിസ്ഥാനമാക്കിയ എൻറോൾമെൻ്റ് നമ്പർ ഉപയോഗിക്കാം.'), ('V', 'wide', 'ലിമിറ്റിന് താഴെയുള്ളവർക്ക് മാർക്കറ്റ് പ്ലേസ് സപ്പോർട്ട് ചെയ്താൽ ഇത് സാധ്യമാണ്.')],
 'സംസ്ഥാനത്തിനകത്ത് വിൽക്കാൻ\nപാൻ എൻറോൾമെൻ്റ് മതി', topics.CTAS['gst'][1], theme='faq',
 cap_ml='കോഴിക്കോട്ടെ ഒരു ബോട്ടീക്ക് ഉടമ ചോദിച്ച ചോദ്യമാണിത്. എല്ലാ ഓൺലൈൻ വിൽപ്പനക്കാർക്കും ആദ്യ വിൽപ്പന മുതൽ ജിഎസ്തി വേണമെന്നില്ല. കേരളത്തിന് ഉള്ളിൽ മാത്രം വിൽക്കുന്നവർക്ക് ലിമിറ്റിന് താഴെയാണെങ്കിൽ പാൻ നമ്പർ ഉപയോഗിച്ച് വിൽക്കാം. ഓൺലൈൻ ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഇത് ഷെയർ ചെയ്യൂ.',
 cap_en='Do you need GST to sell clothes online? Not all online sellers require GST from day one. Intra-state sellers below the threshold limit can use a PAN-based enrolment number if supported by the marketplace. Send this to a friend starting an online shop.',
 cap_mg='Online aayi vasthrangal vilkkaan GST venamo? Ellavarum GST edukkenam ennilla. Kerala thinnakathe vilkkunnavarkku turnover limitil thazhe aanegil PAN enrolment number upayogikkam. Online shop thudangunna suhruthinidhu share cheyyu.')

duo('gd244', 'service_pro', 'A', 'rooftop', 'GST നോട്ടീസിന് മറുപടി നൽകാൻ\nഎത്ര ദിവസമുണ്ട്?', [('A', 'wide', 'ശ്യാമേ, അപേക്ഷയിലെ GST REG 03 നോട്ടീസിന് എത്ര ദിവസത്തിനുള്ളിൽ മറുപടി നൽകണം?'), ('V', 'V', 'ആര്യേ, നോട്ടീസ് കിട്ടിയാൽ വൈകിക്കരുത്.'), ('A', 'A', 'ഏഴ് പ്രവൃത്തി ദിവസത്തിനുള്ളിൽ GST REG 04 ഫോമിൽ മറുപടി നൽകണം.'), ('V', 'wide', 'മറുപടി നൽകിയില്ലെങ്കിൽ അപേക്ഷ നിരസിക്കാൻ ഓഫീസർക്ക് അധികാരമുണ്ട്.')],
 'നോട്ടീസ് കിട്ടിയാൽ\nഏഴ് ദിവസത്തിനകം മറുപടി നൽകണം', topics.CTAS['gst'][0], theme='new',
 cap_ml='ജിഎസ്തി അപേക്ഷയിൽ സംശയങ്ങൾ ഉണ്ടെങ്കിൽ ഓഫീസർ ക്വറി അയക്കാറുണ്ട്. ഫോം ജിഎസ്തി ആർഇജി 03 വഴി നോട്ടീസ് വന്നാൽ ഏഴ് പ്രവൃത്തി ദിവസത്തിനകം മറുപടി നൽകണം. കൃത്യമായി മറുപടി നൽകിയില്ലെങ്കിൽ അപേക്ഷ നിരസിക്കപ്പെടാം. നിങ്ങളുടെ ബിസിനസ് ആവശ്യങ്ങൾക്ക് ഇത് ഓർത്തു വെക്കൂ?',
 cap_en='Received a GST REG-03 query on your application? You must respond in FORM GST REG-04 within 7 working days. Failure to reply may lead to the rejection of your application. Are your application documents in order?',
 cap_mg='GST registration applicationil query vannal enth cheyyum? REG 03 notice vannal 7 working daysinullil REG 04 formil marupadi nalkanam. Repy നല്കിയില്ലെങ്കില് application reject aakam. Ningalude doubt comment cheyyu.')

duo('gd245', 'new_company', 'B', 'beach', 'വാടകക്കട്ടിടത്തിന് GST എടുക്കാൻ\nഓണറുടെ NOC വേണോ?', [('A', 'wide', 'നിഖിലേ, വാടകക്കട്ടിടത്തിൽ GST എടുക്കാൻ ഉടമസ്ഥന്റെ NOC വേണമെന്നുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, ഇല്ല, അത്തരം ധാരണ തെറ്റാണ്.'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം മേൽവിലാസ രേഖയായി കൊടുത്താൽ മതിയാകും.'), ('V', 'wide', 'നിയമപ്രകാരമുള്ള ലിസ്റ്റിൽ ഇല്ലാത്ത രേഖകൾ ചോദിക്കാൻ ഓഫീസർമാർക്ക് അധികാരമില്ല.')],
 'വാടകക്കരാർ മാത്രം മതി\nഓണറുടെ NOC വേണ്ട', topics.CTAS['gst'][0], theme='crm',
 cap_ml='വാടകക്കട്ടിടത്തിൽ ബിസിനസ് തുടങ്ങുമ്പോൾ ജിഎസ്തി രജിസ്ട്രേഷന് ബിൽഡിംഗ് ഓണറുടെ എൻഒസി നിർബന്ധമില്ല. രജിസ്റ്റർ ചെയ്ത വാടകക്കരാർ മാത്രം സമർപ്പിച്ചാൽ മതിയാകും. അനാവശ്യ രേഖകൾ അധികൃതർ ആവശ്യപ്പെടരുതെന്ന് വ്യക്തമായ നിർദേശമുണ്ട്. നിങ്ങളുടെ ബിസിനസ് സംശയങ്ങൾ കമൻ്റ് ചെയ്യൂ?',
 cap_en="Do you need the landlord's NOC for GST registration in a rented space? A registered rent agreement alone is sufficient proof of business address. Officers cannot ask for documents outside the prescribed list. Got questions about GST rules?",
 cap_mg='Vadaka kettidathil GST edukkaan ownerde NOC venamo? Aavasyamilla. Registered rent agreement mathram mathiyaakum. Additional documents mindatoy alla. Ningalude GST doubts parayu?')

duo('gd246', 'trader', 'B', 'metro', 'വിൽക്കൽ വാങ്ങലുകൾ ഇല്ലെങ്കിലും\nGST റിട്ടേൺ നൽകണോ?', [('A', 'wide', 'കിരണേ, കച്ചവടം ഒന്നുമില്ലാത്ത മാസത്തിലും GST റിട്ടേൺ ഫയൽ ചെയ്യണോ?'), ('V', 'V', 'അഞ്ജലീ, തീർച്ചയായും, അത് നിർബന്ധമാണ്.'), ('A', 'A', 'വിൽപ്പനയില്ലാത്ത മാസങ്ങളിൽ നിൽ റിട്ടേൺ സമർപ്പിക്കണം.'), ('V', 'wide', 'വൈകിയാൽ പ്രതിദിനം ഇരുപത് രൂപ പിഴയും നൽകേണ്ടി വരും.')],
 'വിൽപ്പനയില്ലെങ്കിലും\nനിൽ റിട്ടേൺ നിർബന്ധം', topics.CTAS['gst'][0], theme='faq',
 cap_ml='കച്ചവടമില്ലാത്ത മാസങ്ങളിൽ ജിഎസ്തി റിട്ടേൺ സമർപ്പിക്കേണ്ടതില്ലെന്ന് കരുതുന്നവർ നിരവധിയാണ്. എന്നാൽ വിൽപ്പനയില്ലെങ്കിലും നിൽ റിട്ടേൺ ഫയൽ ചെയ്യണം. വൈകുന്ന ഓരോ ദിവസത്തിനും പിഴ ഈടാക്കുന്നതാണ്. കൂടുതൽ വിവരങ്ങൾക്ക് കമൻ്റ് ചെയ്യൂ?',
 cap_en='Do you need to file GST returns even when there are no sales? Yes, filing nil returns is mandatory. Delaying it will attract a late fee of 20 rupees per day. Have you filed your pending returns?',
 cap_mg='Sales onnum illatha masathil GST return file cheyyano? Athe, nil return compulsory aanu. Vaikiyaal daily 20 rupees late fee varum. Ningalude GST return file cheytho?')

duo('gd247', 'nri_business', 'B', 'library', 'GST സമയത്ത് അടച്ചില്ലെങ്കിൽ\nഎത്ര പിഴ വരും?', [('A', 'wide', 'അനൂപേ, GST എടുക്കേണ്ട സമയത്ത് എടുത്തില്ലെങ്കിൽ വലിയ പിഴ വരുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അതെ, കൃത്യമായി നിയമങ്ങൾ പാലിക്കണം.'), ('A', 'A', 'നികുതി തുകയും പതിനെട്ട് ശതമാനം പലിശയും അടയ്ക്കണം.'), ('V', 'wide', 'കൂടാതെ പതിനായിരം രൂപ അല്ലെങ്കിൽ നികുതിയുടെ പത്ത് ശതമാനം പിഴ വരും.')],
 'സമയത്ത് GST എടുത്തില്ലെങ്കിൽ\nപിഴ പതിനായിരം രൂപ മുതൽ', topics.CTAS['gst'][0], theme='crm',
 cap_ml='ജിഎസ്തി രജിസ്ട്രേഷൻ പരിധി കഴിഞ്ഞിട്ടും എടുക്കാതിരുന്നാൽ വലിയ തുക പിഴയായി നൽകേണ്ടി വരും. നികുതി തുകയും പലിശയും കൂടാതെ പതിനായിരം രൂപയോ അല്ലെങ്കിൽ നികുതിയുടെ പത്ത് ശതമാനമോ പിഴ ഈടാക്കാം. കൃത്യസമയത്ത് കാര്യങ്ങൾ പൂർത്തിയാക്കാൻ ശ്രദ്ധിക്കുക. സംശയങ്ങൾ കമൻ്റ് ചെയ്യൂ?',
 cap_en="What happens if you don't take GST registration on time? You will have to pay the tax due, 18% interest, and a penalty of 10,000 rupees or 10% of the tax, whichever is higher. Need clarification on GST limits?",
 cap_mg='GST edukkaathirunnaal enthaanu penalty? Tax thukayum 18% paliasayum nadakkanam. Koode 10,000 rupees allel taxinte 10% penalty varum. Ningalude doubts comment cheyyu?')
