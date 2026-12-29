# idea: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd285', 'occasion_products', 'A', 'home', 'ഗിഫ്റ്റ് ബിസിനസ്:\nറിപ്പീറ്റ് ഓർഡർ വരുന്നുണ്ടോ?', [('A', 'wide', 'അരുണേ, വിശേഷ ദിവസങ്ങളിൽ നല്ല ഓർഡർ കിട്ടി, പക്ഷെ പിന്നെ ആരും വരുന്നില്ലല്ലോ.'), ('V', 'V', 'സ്നേഹേ, ഒരിക്കൽ വാങ്ങിയവർ വീണ്ടും വരാത്തതാണോ അതോ പുതിയ കസ്റ്റമർ ഇല്ലാത്തതോ?'), ('A', 'A', 'വിശേഷ ദിവസങ്ങളിലെ ഉൽപ്പന്നങ്ങൾക്ക് റിപ്പീറ്റ് ബയേഴ്സ് ഉണ്ടോ എന്ന് ആദ്യം നോക്കണം.'), ('V', 'wide', 'സ്ഥിരമായി വാങ്ങുന്നവർ ഇല്ലെങ്കിൽ ഈ ബിസിനസ് മുന്നോട്ട് കൊണ്ടുപോകാൻ പാടാണ്.')],
 'കസ്റ്റമർ തിരിച്ചുവരുന്നുണ്ടോ?\nഇന്ന് തന്നെ പരിശോധിക്കൂ', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ഗിഫ്റ്റ് പോലുള്ള ബിസിനസ്സുകളിൽ ഒരേ കസ്റ്റമർ വീണ്ടും വരുന്നുണ്ടോ എന്നത് പ്രധാനമാണ്. സ്ഥിരമായി ഓർഡർ ലഭിക്കുന്ന മോഡൽ ആണോ എന്ന് പരിശോധിക്കണം. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='In businesses like gifting, repeat customers are crucial for survival. Check if your buyers are returning for more orders. Want to know more about this?',
 cap_mg='Gift polulla businessukalil ore customer veendum varunnundo ennath pradhanamaanu. Sthiramayi order labhikunna model aano ennu parishodhikkuka. Ithinekkurichu kooduthal ariyano?')

duo('ivd286', 'career_switch', 'B', 'office', 'ഐഡിയ വാല്യുവേഷൻ:\nവരുമാനം ഇല്ലാതെയും നോക്കാം', [('A', 'wide', 'രാഹുലേ, വരുമാനം വരാത്ത എന്റെ ഐഡിയക്ക് എങ്ങനെ ഒരു വാല്യുവേഷൻ കിട്ടും?'), ('V', 'V', 'നേഹ, പ്രൊജക്ഷനും മാർക്കറ്റ് സാധ്യതയും വെച്ച് വാല്യുവേഷൻ ചെയ്യാൻ പറ്റുമോ?'), ('A', 'A', 'പറ്റും, ബിസിനസ് മോഡലും പ്രൊജക്ഷനും നോക്കി CA വാല്യുവേഷൻ നൽകും.'), ('V', 'wide', 'ഇൻവെസ്റ്റർമാരോട് സംസാരിക്കാൻ ഈ റിപ്പോർട്ട് നിങ്ങളെ സഹായിക്കും.')],
 'വാല്യുവേഷൻ റിപ്പോർട്ട്\nകൃത്യമായ ആവശ്യത്തിന് മാത്രം', topics.CTAS['idea'][1], theme='new',
 cap_ml='വരുമാനം തുടങ്ങുന്നതിന് മുൻപും ബിസിനസ് മോഡൽ അടിസ്ഥാനമാക്കി വാല്യുവേഷൻ റിപ്പോർട്ട് തയ്യാറാക്കാം. ഇത് ഇൻവെസ്റ്റർമാരുമായുള്ള ആദ്യ ചർച്ചകൾക്ക് സഹായകമാകും. നിങ്ങളുടെ ബിസിനസ് ഐഡിയ ഏതാണ്?',
 cap_en='Valuation reports can be prepared based on business models even before revenue starts. This helps in early investor discussions. What is your business idea?',
 cap_mg='Varumanam thudangunnathinu munpum business model adisthanamaakki valuation report thayyaraakkam. Ith investorumaayulla aadya charchakalkku sahayakamaakum. Ningalude business idea ethanu?')

duo('ivd288', 'marketplace_idea', 'A', 'beach', 'പ്രൊപ്രൈറ്റർഷിപ്പ് മതി\nതുടങ്ങാൻ ഉദ്യം മാത്രം', [('A', 'wide', 'നിഖിലേ, ബിസിനസ് ടെസ്റ്റ് ചെയ്യാൻ ഇപ്പോൾ തന്നെ വലിയ കമ്പനി രജിസ്റ്റർ ചെയ്യണോ?'), ('V', 'V', 'ദിവ്യേ, ആവശ്യമില്ല, ആധാർ കാർഡും പാനും ഉണ്ടെങ്കിൽ ഉദ്യം രജിസ്ട്രേഷൻ എടുക്കാം.'), ('A', 'A', 'ഇതിൽ പേഴ്സണൽ ലയബിലിറ്റി വരും എന്നത് മറക്കരുത്, കമ്പനി പോലെയല്ല.'), ('V', 'wide', 'ഐഡിയ ഒന്ന് പച്ചപിടിക്കുന്നത് വരെ ഈ രീതിയിൽ മുന്നോട്ട് പോകാം.')],
 'ഗൾഫിലുള്ള സുഹൃത്തിന്\nഇത് അയച്ചു കൊടുക്കൂ', topics.CTAS['idea'][0], theme='new',
 cap_ml='ബിസിനസ് ഐഡിയ ടെസ്റ്റ് ചെയ്യാൻ തുടക്കത്തിൽ ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള പ്രൊപ്രൈറ്റർഷിപ്പ് മതിയാകും. ഇത് ഗൾഫിലുള്ള സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='A proprietorship with Udyam registration is enough to test your business idea initially. Send this to a friend in the Gulf.',
 cap_mg='Business idea test cheyyan thudakkathil Udyam registration ulla proprietorship mathiyaakum. Ithu Gulf-ulla suhruthinu ayachu kodukkoo.')

duo('ivd289', 'build_first', 'B', 'classroom', 'യൂണിറ്റ് നമ്പറുകൾ:\nഒരു ഓർഡറിൽ ലാഭമുണ്ടോ?', [('A', 'wide', 'ആദർശേ, നല്ല രീതിയിൽ ഓർഡർ വരുന്നുണ്ട്, പക്ഷെ കയ്യിൽ പണമൊന്നും കാണുന്നില്ല.'), ('V', 'V', 'നിമ്മീ, ഒരു കസ്റ്റമറെ കിട്ടാൻ ചെലവാക്കുന്ന പണവും ലാഭവും നോക്കുന്നുണ്ടോ?'), ('A', 'A', 'പരസ്യത്തിന് കൊടുത്ത പണം മാറ്റിവെച്ചാൽ ലാഭം വളരെ കുറവാണ്.'), ('V', 'wide', 'ഓരോ ഓർഡറിലും കിട്ടുന്ന ലാഭം കൃത്യമായി കണക്ക് കൂട്ടണം.')],
 'നമ്പറുകൾ നോക്കൂ\nബിസിനസ് വളർത്തൂ', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഓരോ കസ്റ്റമറെയും നേടാൻ എത്ര പണം ചെലവാക്കുന്നു എന്നും ഒരു ഓർഡറിൽ നിന്ന് എത്ര ലാഭം കിട്ടുന്നു എന്നും നോക്കണം. വെറും ഓർഡർ എണ്ണം മാത്രം നോക്കിയാൽ പോരാ. ഇതിനെക്കുറിച്ച് കൂടുതൽ സംശയമുണ്ടോ?',
 cap_en="Track how much you spend to acquire a customer against the profit from each order. Don't just count the number of orders. Any more doubts on this?",
 cap_mg='Oro customereyum nedan ethra panam chelavaakkunnu ennum oru orderil ninnu ethra laabham kittunnu ennum nokkanam. Ithinekkurichu kooduthal samshayamundo?')

