# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd067', 'home_seller_price', 'A', 'home', 'വീട്ടിൽ ഉണ്ടാക്കുന്ന പലഹാരത്തിന്\nവിലയിടുമ്പോൾ എന്ത് കൂട്ടണം?', [('A', 'wide', 'അരുണേ, സാധനങ്ങൾ വാങ്ങിയ പണം മാത്രം കൂട്ടിയാൽ പോരാ.'), ('V', 'V', 'സ്നേഹേ, അത് ശരിയാണ്, കറണ്ടും വെള്ളവും ആര് നോക്കും?'), ('A', 'A', 'സ്വന്തം സമയവും പാക്കിംഗ് ചെലവും അതിൽ വരണം.'), ('V', 'wide', 'എല്ലാ ചെലവുകളും കൂട്ടിയാൽ മാത്രമേ കണക്ക് ശരിയാകൂ.')],
 'കൃത്യമായ കണക്ക്\nകച്ചവടത്തിന്റെ ജീവൻ', topics.CTAS['price'][0], theme='faq',
 cap_ml='വീട്ടിൽ നിന്ന് കച്ചവടം തുടങ്ങുമ്പോൾ എല്ലാ ചെലവുകളും കണക്കിൽ പെടുത്താൻ മറക്കരുത്. നിങ്ങളുടെ സമയവും പാക്കിംഗ് ചെലവും അതിൽ പ്രധാനമാണ്. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='When pricing homemade products, remember to count every single cost including your time and packaging. What pricing doubts do you have?',
 cap_mg='Veettil ninnu kachavadam thudangumbol ella selavukalum kanakkil peduthan marakkarthu. Ningalude samayavum packing selavum athil pradhanamanu. Ningalkku ithil enthu sanshayamanu?')

duo('pzd068', 'service_pricing', 'B', 'office', 'സേവനങ്ങൾ നൽകും മുൻപ്\nജിഎസ്ടി പറയേണ്ടേ?', [('A', 'wide', 'രാഹുലേ, ക്വൊട്ടേഷൻ നൽകുമ്പോൾ ജിഎസ്ടി തുക വ്യക്തമാക്കണം.'), ('V', 'V', 'നേഹ, ബില്ല് നൽകുമ്പോൾ ജിഎസ്ടി നമ്പർ ഉണ്ടോ എന്ന് നോക്കൂ.'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത സ്ഥാപനം ആണെങ്കിൽ അത് നിർബന്ധമാണ്.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ കൃത്യമായി പറഞ്ഞാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'വ്യക്തമായ ബില്ല്\nവിശ്വാസ്യത നൽകും', topics.CTAS['price'][1], theme='crm',
 cap_ml='സേവനങ്ങൾ നൽകി ബില്ല് നൽകുമ്പോൾ ജിഎസ്ടി ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ എന്ന് വ്യക്തമാക്കണം. ഇത് കസ്റ്റമർമാരുമായുള്ള തെറ്റിധാരണകൾ ഒഴിവാക്കാൻ സഹായിക്കും. ഈ ആശയം ആർക്കാണ് ഉപകാരപ്പെടുക?',
 cap_en='Always make it clear whether your quotes and bills include GST to avoid confusion later. Who needs to see this clear pricing reminder?',
 cap_mg='Sevanangal nalki bill nalkumbol GST ulppaduthittundo ennu vyaktamakanam. Ithu customarumayulla thettidaranakal ozhivakan sahayikkum. Ee ashayam arkaranu upakarapeduka?')

duo('pzd069', 'new_product_price', 'B', 'library', 'പുതിയ ഉൽപ്പന്നത്തിന് വിലയിടുമ്പോൾ\nമാർജിൻ എങ്ങനെ കാണും?', [('A', 'wide', 'അനൂപേ, ചെലവും ലാഭവും കൂട്ടി വിൽപ്പന വില നിശ്ചയിക്കണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, മത്സരമുള്ള വിപണിയിൽ എതിരാളികളുടെ വില നോക്കാറില്ലേ?'), ('A', 'A', 'അതൊരു പരിശോധന മാത്രമാണ്, നമ്മുടെ കണക്കല്ല.'), ('V', 'wide', 'സ്വന്തം ചെലവും ആഗ്രഹിക്കുന്ന ലാഭവുമാണ് പ്രധാനം.')],
 'സ്വന്തം ചെലവ് നോക്കി\nവില നിശ്ചയിക്കുക', topics.CTAS['price'][0], theme='new',
 cap_ml='പുതിയ ഉൽപ്പന്നങ്ങൾ വിപണിയിൽ ഇറക്കുമ്പോൾ എതിരാളികളുടെ വില ഒരു പരിശോധനയ്ക്ക് മാത്രമായി കാണുക. നിങ്ങളുടെ സ്വന്തം ചെലവും മാർജിനും ആണ് പ്രധാനം. നിങ്ങളുടെ അടുത്ത സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='When launching a new product, use competitor prices only as a check, not your final formula. Send this to a friend who is starting a new venture.',
 cap_mg='Puthiya ulppannangal vipaniyilekkumbol ethiralikalude vila oru parishodhanaykku matramayi kanuka. Ningalude swantham selavum marginum anu pradhanamanu. Ningalude adutha suhruthinu ithu ayachu kodukku.')

duo('pzt070', 'discount_trap', 'A', 'beach', '3 കാര്യം: ഡിസ്കൗണ്ട് നൽകും മുൻപ്\nശ്രദ്ധിക്കേണ്ടത്', [('A', 'wide', 'നിഖിലേ, ഓരോ ദിവസവും വില കുറച്ച് വിറ്റാൽ എന്താകും?'), ('V', 'V', 'ദിവ്യേ, പെട്ടെന്ന് കച്ചവടം കൂടാം, പക്ഷേ ലാഭം കുറയും.'), ('A', 'A', 'ഡിസ്കൗണ്ട് നൽകിയാലും ചെലവുകൾ കവിയാൻ പാടില്ല.'), ('V', 'wide', 'ഉൽപ്പന്നത്തിന്റെ വില തകരാതെ നോക്കുക പ്രധാനം.')],
 'ഡിസ്കൗണ്ട് നൽകാം\nപക്ഷേ നഷ്ടത്തിലാകരുത്', topics.CTAS['price'][1], theme='tip',
 cap_ml='എല്ലാ ദിവസവും അമിതമായി ഡിസ്കൗണ്ട് നൽകുന്നത് ദോഷം ചെയ്യും. ഡിസ്കൗണ്ട് നൽകിയാലും അത് നിങ്ങളുടെ ചെലവിനേക്കാൾ താഴെ പോകരുത്. ഈ വിവരം ആർക്കാണ് ഷെയർ ചെയ്യാൻ ആഗ്രഹിക്കുന്നത്?',
 cap_en='Giving daily discounts can harm your business margins. Make sure every discount stays well above your actual cost. Who needs to know this tip?',
 cap_mg='Ella divasavum amithamayi discount nalkunathu dosham cheyyum. Discount nalkiyalum athu ningalude selavinekkal thazhe pokaruthu. Ee vivaram arkaranu share cheyyan agrahikkunnathu?')

duo('pzd071', 'price_raise', 'B', 'rooftop', 'ഉൽപ്പന്നങ്ങളുടെ വില ഉയർത്തുമ്പോൾ\nകസ്റ്റമേഴ്സ് പിണങ്ങുമോ?', [('A', 'wide', 'ശ്യാമേ, ചെലവുകൾ കൂടിയാൽ വില കൂട്ടേണ്ടി വരാറില്ലേ?'), ('V', 'V', 'ആര്യേ, അത് പെട്ടെന്ന് നടപ്പിലാക്കിയാൽ പ്രശ്നമാകില്ലേ?'), ('A', 'A', 'വില കൂട്ടുന്നതിന് മുൻപ് കൃത്യമായ കാരണം പറയണം.'), ('V', 'wide', 'ന്യായമായ മുൻകൂട്ടി അറിയിപ്പ് നൽകിയാൽ മാറ്റങ്ങൾ സ്വീകാര്യമാകും.')],
 'കാരണങ്ങൾ ബോധ്യപ്പെടുത്തിയാൽ\nമാറ്റങ്ങൾ അംഗീകരിക്കപ്പെടും', topics.CTAS['price'][0], theme='faq',
 cap_ml='വില കൂട്ടേണ്ടി വരുമ്പോൾ കസ്റ്റമേഴ്സിനെ മുൻകൂട്ടി അറിയിക്കുകയും കാരണങ്ങൾ വ്യക്തമാക്കുകയും ചെയ്യുക. ഇത് പെട്ടെന്നുള്ള എതിർപ്പുകൾ ഒഴിവാക്കാൻ സഹായിക്കും. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Always give proper notice and a clear reason when raising your prices to maintain trust. What is your biggest doubt about pricing?',
 cap_mg='Vila koottendi varumbol customersine munkooti ariyakkumbol karanangalu vyaktamakshukayum cheyyuka. Ithu pettennulla ethirppukal ozhivakan sahayikkum. Ningalkku ithil enthu sanshayamanu?')
