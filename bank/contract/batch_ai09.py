# contract: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd068', 'client_deal', 'A', 'office', 'വാട്സാപ്പിൽ ഡീൽ ഉറപ്പിച്ചോ? കരാർ\nഎഴുതണം', [('A', 'wide', 'രാഹുലേ, വാട്സാപ്പ് മെസ്സേജിനൊക്കെ വിശ്വാസം ഉണ്ട്, പക്ഷേ ഔദ്യോഗിക കരാർ വേണം.'), ('V', 'V', 'നേഹ, എന്തുകൊണ്ട്? മെസ്സേജ് മാത്രം കോടതിയിൽ ബലമുള്ള തെളിവല്ല.'), ('A', 'A', 'റൈറ്റൻ കരാർ സ്ക്ോപ്പ്, പേയ്മെന്റ്, ഡെഡ്\u200cലൈൻ വ്യക്തമാക്കും. തർക്കം ഒഴിഞ്ഞയാൽ.'), ('V', 'wide', 'മെസ്സേജിനല്ല, പേപ്പറിനാണ് ബലം. ഒപ്പിടൂ.')],
 'മെസ്സേജിനല്ല,\nപേപ്പറിനാണ് ബലം', topics.CTAS['contract'][0], theme='faq',
 cap_ml='വാട്സാപ്പ് ചാറ്റിലെ ഡീലുകൾക്ക് നിയമപരമായ ബലം കുറവാണ്. എഴുതി ഒപ്പിട്ട കരാറാണ് സുരക്ഷിതം. നിങ്ങളുടെ ക്ലയന്റുമായുള്ള ഡീൽ എങ്ങനെയാണ്?',
 cap_en='WhatsApp chats are weak evidence. Signed written contracts are strong. How do you handle your client deals?',
 cap_mg='Whatsapp chats weak evidence. Signed written contracts strong. How you handle client deals?')

duo('kcd069', 'vendor_deal', 'A', 'home', 'സപ്ലയർ വൈകി. നഷ്ടം ആര് വഹിക്കും?', [('A', 'wide', 'അരുണേ, സപ്ലയർ സാധനം വൈകിപ്പിച്ചു. ഞങ്ങളുടെ ക്ലയന്റിനും പ്രശ്നം.'), ('V', 'V', 'സ്നേഹേ, എങ്കിൽ നഷ്ടം ആരാണ് ഏറ്റെടുക്കേണ്ടത്?'), ('A', 'A', 'കരാറിൽ ഡിലിവറി ടൈം, വൈകിയാലുള്ള പെനെൽറ്റി വ്യക്തമാക്കണം.'), ('V', 'wide', 'വൈകുമ്പോൾ ചോദ്യം ഇല്ല. കരാർ പറയും.')],
 'വൈകുമ്പോൾ\nചോദ്യം ഇല്ല', topics.CTAS['contract'][1], theme='crm',
 cap_ml='സപ്ലയർ വൈകുമ്പോൾ നഷ്ടം ആരാണ് ഏറ്റെടുക്കേണ്ടത്? കരാറിൽ വ്യക്തമാക്കണം. നിങ്ങളുടെ സപ്ലയർ കരാറിൽ ഇത് ഉണ്ടോ?',
 cap_en='Who bears the loss when a supplier delays? The contract must be clear. Is this in your supplier agreement?',
 cap_mg='Who bears loss when supplier delays? Contract must be clear. Is this in your supplier agreement?')

duo('kcd070', 'staff_contract', 'A', 'home', 'സ്റ്റാഫ് കരാറിൽ IP ക്ലോസ്\nഒഴിവാക്കരുത്', [('A', 'wide', 'അരുണേ, ജീവനക്കാരൻ വിട്ടുപോയി. അവർ ഡിസൈൻ ചെയ്തത് ഇപ്പോൾ ഉപയോഗിക്കാം?'), ('V', 'V', 'സ്നേഹേ, ശരിയാണോ? അവൻ ചെയ്ത ജോലിതാനേ?'), ('A', 'A', 'നോ, ജോലി ചെയ്തത് കമ്പനിക്കായി. IP ക്ലോസില്ലാതെ അവൻ അവസരം കിട്ടും.'), ('V', 'wide', 'ജോലി കമ്പനിയുടേത്. കരാറിൽ IP വ്യക്തമാക്കൂ.')],
 'ജോലി കമ്പനിയുടേത്.\nIP ക്ലോസ് വേണം', topics.CTAS['contract'][0], theme='new',
 cap_ml='സ്റ്റാഫ് വിട്ടുപോയാൽ അവരുടെ ജോലി നിങ്ങൾക്ക് ഉപയോഗിക്കാമോ? IP ക്ലോസ് വേണം. നിങ്ങളുടെ ജീവനക്കാരെക്കുറിച്ച് ഇത് വായിച്ചിട്ടുണ്ടോ?',
 cap_en='Can you use staff work after they leave? You need an IP clause. Have you read this about your employees?',
 cap_mg='Can you use staff work after they leave? IP clause needed. Have you read this about your employees?')

duo('kcd071', 'client_deal', 'B', 'beach', 'ഇൻവെസ്റ്റർ കരാറുകൾ ചോദിച്ചു. ഞങ്ങൾ\nതകർന്നു', [('A', 'wide', "നിഖിലേ, ഇൻവെസ്റ്റർ മീറ്റിംഗിൽ ചോദിച്ചു: 'വലിയ ക്ലയന്റുകളുടെ കരാർ കാണിക്കൂ'."), ('V', 'V', 'ദിവ്യേ, എന്തുകൊണ്ട്? ക്ലയന്റ് പണം തരുന്നുണ്ടല്ലോ.'), ('A', 'A', 'ഡ്യൂ ഡിലിജൻസിൽ സന്തോഷം കാണിക്കാൻ കരാർ വേണം. ഇല്ലെങ്കിൽ വിശ്വാസം ഇല്ല.'), ('V', 'wide', 'കരാർ രജിസ്റ്റർ നോക്കൂ. ഇൻവെസ്റ്റർ വിശ്വസിക്കും.')],
 'കരാർ രജിസ്റ്റർ\nനോക്കൂ', topics.CTAS['contract'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാർ ക്ലയന്റ്/വെൻഡർ കരാറുകൾ ചോദിക്കും. നല്ല രജിസ്റ്റർ വേണം. നിങ്ങളുടെ കരാർ രജിസ്റ്റർ എങ്ങനെയാണ്?',
 cap_en='Investors ask for client/vendor contracts. Keep a good register. How is your contract register?',
 cap_mg='Investors ask for client/vendor contracts. Keep good register. How is your contract register?')

toon('kcx10', 'client_deal', 'B', {'A': 'ഡെയ്സി', 'B': 'അപ്പൂപ്പൻ', 'C': 'ടോമി'}, 'ഫോണിൽ പറഞ്ഞ മാറ്റം\nകരാറിൽ ഇല്ലെങ്കിൽ?', [('C', 'ഡെയ്സി, ക്ലയന്റ് ഫോണിൽ പറഞ്ഞ മാറ്റങ്ങൾ ചെയ്തു, പക്ഷെ ഇപ്പോൾ അവർ പണം തരുന്നില്ല.'), ('B', 'ടോമി, കരാറിൽ ഇല്ലാത്ത മാറ്റങ്ങൾ വെറും സംസാരത്തിലൂടെ നടപ്പിലാക്കിയാൽ തെളിയിക്കാൻ പ്രയാസമാണ്.'), ('A', 'അവർ വാട്സാപ്പിൽ മെസ്സേജ് അയച്ചിട്ടുണ്ട് അപ്പൂപ്പാ, അത് മതിയോ?'), ('B', 'മെസ്സേജുകൾ തെളിവാകുമെങ്കിലും കരാറിൽ മാറ്റങ്ങൾ വരുത്തി ഒപ്പിടുന്നതാണ് ഏറ്റവും സുരക്ഷിതം.')],
 {'title': 'കരാറിലെ മാറ്റങ്ങൾ', 'rows': [('ഫോൺ വിളി', 'തെളിവ് കുറവ്'), ('മെസ്സേജ്', 'സഹായകരം'), ('ഭേദഗതി', 'ഏറ്റവും മികച്ചത്')], 'total': ('നിർദ്ദേശം', 'എഴുതി ഒപ്പിടുക')},
 ['കരാറിലെ വ്യവസ്ഥകളിൽ മാറ്റം വരുത്തുമ്പോൾ അത് രേഖാമൂലം എഴുതി ഇരുപക്ഷവും ഒപ്പിടണം.', 'ഫോൺ കോളിലെ തീരുമാനങ്ങൾ തെളിയിക്കാൻ പ്രയാസമാണ്; ഇമെയിൽ വഴിയെങ്കിലും സ്ഥിരീകരണം വാങ്ങുക.'],
 'വാക്കാലുള്ള ഉറപ്പുകൾ കോടതിയിൽ\nതെളിയിക്കാൻ വലിയ പ്രയാസമാണ്.', topics.CTAS['contract'][0], mentor='B', series='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ', ep=10, next='സ്ഥലം പാട്ടത്തിന് എടുക്കുമ്പോൾ ശ്രദ്ധിക്കാൻ?', scene='shop', theme='new',
 cap_ml='ഡെയ്സിയുടെ സ്റ്റുഡിയോ കരാർ, എപ്പിസോഡ് 10: കരാറിൽ ഇല്ലാത്ത കാര്യങ്ങൾ ഫോണിലൂടെ മാത്രം ഉറപ്പിക്കുന്നത് ബിസിനസ്സിൽ വലിയ നഷ്ടമുണ്ടാക്കാം. എല്ലാ മാറ്റങ്ങളും എഴുതി ഒപ്പിടാൻ ശ്രദ്ധിക്കുക. ബിസിനസ് കരാറുകളെക്കുറിച്ച് കൂടുതൽ അറിയണോ? CONTRACT എന്ന് കമന്റ് ചെയ്യൂ. അടുത്ത എപ്പിസോഡിനായി ഫോളോ ചെയ്യൂ.',
 cap_en="Daisy's Studio Contract, episode 10: Agreeing to changes over the phone without updating the contract can lead to losses. Ensure all amendments are in writing and signed. Want to know more about business contracts? Comment CONTRACT. Follow for the next episode.",
 cap_mg='Daisy-ude Studio Contract, episode 10: Kararil illatha karyangal phone vazhi mathram urappikkunnath nashtamundakkum. Ella mattangalum ezhuthi oppidan shraddhikkoo. Business kararangale kurichu kooduthal ariyan CONTRACT ennu comment cheyyu. Adutha episodinaayi follow cheyyu.')

