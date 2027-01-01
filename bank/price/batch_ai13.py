# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd086', 'home_seller_price', 'A', 'office', 'വീട്ടുസാധനങ്ങൾക്ക് വിലയിടുമ്പോൾ\nപാർട്ട് ടൈം ജോലി സമയം കൂട്ടാറുണ്ടോ?', [('A', 'wide', 'രാഹുലേ, ഓൺലൈൻ വഴി ഉൽപ്പന്നങ്ങൾ വിൽക്കുന്നു.'), ('V', 'V', 'നേഹ, സ്വന്തം സമയം ഫ്രീ ആണോ?'), ('A', 'A', 'ഓരോ ദിവസത്തെയും സ്വന്തം സമയത്തിന്റെ കൂലിയും കൂടി കണക്കിൽ കൂട്ടണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ കച്ചവടത്തിൽ ലാബം കിട്ടില്ല.')],
 'സ്വന്തം സമയം\nവിലമതിക്കാനാവാത്തതാണ്', topics.CTAS['price'][0], theme='crm',
 cap_ml='വീട്ടിലിരുന്ന് കച്ചവടം ചെയ്യുമ്പോൾ സ്വന്തം ജോലി സമയം കൂടി ചെലവായി കണക്കാക്കണം. ഓരോ ചെലവും കൃത്യമായി എഴുതിവെക്കൂ. നിങ്ങളുടെ ബിസിനസിൽ ഈ രീതി പിന്തുടരാറുണ്ടോ?',
 cap_en='When pricing home business products, do you account for your own working time? Track every single cost carefully. How do you calculate your margins?',
 cap_mg='Veettilirunnu kachavadam cheyyumbol swantham joli samayam koodi chelavaayi kanakkanam. Oru chelavum krishtamaayi ezhuthivekku. Ningalude businessil ee reethi pinthudararundo?')

duo('pzd087', 'service_pricing', 'A', 'library', 'സർവീസ് ജോലികൾക്ക് മണിക്കൂർ\nനോക്കിയാണോ തുക നിശ്ചയിക്കുന്നത്?', [('A', 'wide', 'അനൂപേ, ക്ലയന്റിന് ലഭിക്കുന്ന ഗുണം വലുതാണ്.'), ('V', 'V', 'ഗ്രീഷ്മേ, അപ്പോൾ മണിക്കൂർ നോക്കി കൂലി വാങ്ങാമോ?'), ('A', 'A', 'ഫലം എത്രത്തോളം മൂല്യമുള്ളതാണെന്ന് നോക്കി വില നിശ്ചയിക്കണം.'), ('V', 'wide', 'മൂല്യം അറിഞ്ഞ് നിരക്ക് ഇടുക.')],
 'മണിക്കൂറല്ല\nമൂല്യമാണ് പ്രധാനം', topics.CTAS['price'][1], theme='faq',
 cap_ml='സേവനങ്ങൾ നൽകമ്പോൾ സമയമല്ല, കസ്റ്റമറിന് ലഭിക്കുന്ന ഗുണമാണ് വില നിശ്ചയിക്കേണ്ടത്. നിങ്ങളുടെ സേവനങ്ങൾ എങ്ങനെയാണ് വിലയിടുന്നത്?',
 cap_en='For services, price based on customer value rather than just hours. How do you price your service offerings?',
 cap_mg='Sevanangal nalkumbol samayamalla, customarinu labhikkuna gunamanu vila nishchayikkendathu. Ningalude sevanangal enganeyanu vila idunnathu?')

duo('pzt088', 'price_raise', 'A', 'classroom', '3 കാര്യം: വില കൂട്ടും മുൻപ്\nകസ്റ്റമേഴ്സിനെ എങ്ങനെ അറിയിക്കണം?', [('A', 'wide', 'ആദർശേ, സ്റ്റാഫ് ശമ്പളവും ചെലവും കൂടി.'), ('V', 'V', 'നിമ്മീ, ഇനി എങ്ങനെ വില കൂട്ടും?'), ('A', 'A', 'കാര്യങ്ങൾ വ്യക്തമാക്കി കൃത്യമായ മുൻകൂട്ടി അറിയിപ്പ് നൽകണം.'), ('V', 'wide', 'വിശ്വസ്തരായ കസ്റ്റമേഴ്സ് ഒപ്പം നിൽക്കും.')],
 'കാരണങ്ങൾ പറഞ്ഞാൽ\nകസ്റ്റമേഴ്സ് മനസ്സിലാക്കും', topics.CTAS['price'][0], theme='tip',
 cap_ml='വില കൂട്ടേണ്ടി വരുമ്പോൾ കൃത്യമായ മുന്നറിയിപ്പും കാരണവും നൽകുക. നിങ്ങളുടെ ബിസിനസിൽ ഈ രീതി നോക്കാറുണ്ടോ?',
 cap_en='When raising prices, always give prior notice and clear reasons. Do you follow this practice?',
 cap_mg='Vila koottendi varumbol krithyamaya munariyappum kaaranavum nalkuka. Ningalude businessil ee reethi nokkarundo?')

duo('pzd089', 'service_pricing', 'A', 'metro', 'ജിഎസ്ടി ഉൾപ്പെടുത്തിയാണോ ക്ലയന്റിന്\nപ്രൈസ് കോട്ട് നൽകുന്നത്?', [('A', 'wide', 'കിരണേ, ബില്ലിൽ തുക നൽകി.'), ('V', 'V', 'അഞ്ജലീ, അതിൽ ജിഎസ്ടി ഉണ്ടോ?'), ('A', 'A', 'രജിസ്റ്റർ ചെയ്ത ബിസിനസ് ഇൻവോイスസിൽ ഇത് വ്യക്തമാക്കണം.'), ('V', 'wide', 'ടാക്സ് കൃത്യമായി രേഖപ്പെടുത്തുക.')],
 'ബില്ലിലെ കണക്കുകൾ\nപൂർണ്ണമായി വ്യക്തമാകണം', topics.CTAS['price'][1], theme='faq',
 cap_ml='ബില്ലുകളിൽ ജിഎസ്ടി ഉൾപ്പെടുത്തിയിട്ടുണ്ടോ എന്ന് എപ്പോഴും പരിശോധിക്കുക. ഈ വിഷയത്തിൽ എന്താണ് നിങ്ങളുടെ സംശയം?',
 cap_en='Always verify if taxes are included in your business quotes. What is your doubt regarding this?',
 cap_mg='Billukalil GST ulppaduthriyittundo ennu eppozhum parisodhikkuka. Ee vishayathil enthanu ningalude samshayam?')

duo('pzd090', 'home_seller_price', 'B', 'gym', 'മാർജിനും മാർക്കപ്പും\nഒന്നുതന്നെയാണെന്ന്\nതെറ്റിദ്ധരിക്കാറുണ്ടോ?', [('A', 'wide', 'ജസ്റ്റിനേ, വില കണക്കാക്കാൻ നോക്കുന്നു.'), ('V', 'V', 'റിയാ, രണ്ടും തമ്മിൽ വ്യത്യാസമുണ്ടോ?'), ('A', 'A', 'മാർജിൻ സെല്ലിംഗ് പ്രൈസിലാണ്, മാർക്കപ്പ് കോസ്റ്റിലാണ് കണക്കാക്കുന്നത്.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായി അറിയുക.')],
 'ലാഭം കാണാൻ\nകണക്കുകൾ പഠിക്കണം', topics.CTAS['price'][0], theme='new',
 cap_ml='മാർജിനും മാർക്കപ്പും തമ്മിലുള്ള വ്യത്യാസം മനസ്സിലാക്കുന്നത് ബിസിനസ് വളർച്ചയ്ക്ക് അത്യാവശ്യമാണ്. കമന്റ് ചെയ്ത് സംശയങ്ങൾ ചോദിക്കൂ.',
 cap_en='Understanding the difference between margin and markup is vital for growth. Drop your doubts in comments.',
 cap_mg='Marginum markappum thammilulla vyathyasam manassilakkunathu business valarchakku athyavasyamanu. Comment cheythu samshayangal chodikku.')

