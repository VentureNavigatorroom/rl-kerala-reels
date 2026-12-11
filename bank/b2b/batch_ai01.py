# b2b: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('bzd026', 'collab_deal', 'A', 'library', 'ജിഎസ്ടി പോർട്ടലിൽ കമ്പനിയെ നോക്കിയോ', [('A', 'wide', 'അനൂപേ, പുതിയ കച്ചവടക്കാരനുമായി ഡീൽ ഒപ്പിട്ടു'), ('V', 'V', 'ഗ്രീഷ്മേ, അവരുടെ ജിഎസ്ടി നമ്പർ പരിശോധിച്ചോ'), ('A', 'A', 'ജിഎസ്ടി പോർട്ടലിൽ നമ്പർ തിരഞ്ഞു നോക്കണം'), ('V', 'wide', 'കമ്പനിയുടെ വിവരങ്ങൾ ഉറപ്പാക്കിയേ ഡീൽ ഒപ്പിടാവൂ')],
 'ജിഎസ്ടി നമ്പർ പരിശോധിക്കൂ\nസുരക്ഷിതമായി ഡീൽ ചെയ്യൂ', topics.CTAS['b2b'][1], theme='faq',
 cap_ml='പുതിയ ബിസിനസ് കൂട്ടാളികളുമായി ഡീൽ ചെയ്യുന്നതിന് മുൻപ് അവരുടെ ജിഎസ്ടി ഐഎൻ നമ്പർ ജിഎസ്ടി പോർട്ടലിൽ പരിശോധിക്കുന്നത് സുരക്ഷിതമാണ്. കമ്പനിയുടെ വിവരങ്ങൾ കൃത്യമാണോ എന്ന് നോക്കുക. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് കൂട്ടുകാർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Before dealing with a new business partner, always check their GSTIN on the GST portal and verify company details. Send this to a friend who is starting out.',
 cap_mg='Puthiya business partner-umayi deal cheyyum munpu GSTIN portal-il check cheyyuka. Send this to a friend starting a shop.')

duo('bzd027', 'supplier_deal', 'B', 'rooftop', 'എംഒയു മാത്രം കയ്യിലുണ്ടോ', [('A', 'wide', 'ശ്യാമേ, എംഒയു ഒപ്പിട്ട സ്ഥിതിക്ക് പണി തുടങ്ങാം'), ('V', 'V', 'ആര്യേ, അത് വെച്ച് മുഴുവൻ ജോലിയും ചെയ്യാൻ പറ്റുമോ'), ('A', 'A', 'എംഒയു പലപ്പോഴും നിയമപരമായ കരാർ ആകില്ല'), ('V', 'wide', 'ഉറപ്പുള്ള കരാർ ഒപ്പിട്ട ശേഷം മാത്രം തുടങ്ങുക')],
 'എംഒയു മാത്രം പോരാ\nവ്യക്തമായ കരാർ വേണം', topics.CTAS['b2b'][0], theme='new',
 cap_ml='എംഒയു അല്ലെങ്കിൽ ലെറ്റർ ഓഫ് ഇന്റന്റ് മാത്രം വെച്ച് മുഴുവൻ ജോലിയും ആരംഭിക്കരുത്. അത് പൂർണ്ണമായ കരാർ ആകണമെന്നില്ല. ഒപ്പിട്ട കരാർ ഇല്ലെങ്കിൽ പിന്നീട് പ്രശ്നങ്ങൾ വരാം. നിങ്ങളുടെ അഭിപ്രായം എന്താണ്?',
 cap_en='Do not start full work based only on an MoU or letter of intent as it may not be legally binding. Always have a signed contract. What are your thoughts on this?',
 cap_mg='MoU mathram vech full work thudangalle. Athu binding aavanam ennilla. Written contract nallathu aanu. Ningalude abhiprayam enthu?')

duo('bzd028', 'distributor_deal', 'A', 'metro', 'നാൽപത് ദിവസമായി പണം കിട്ടിയില്ലേ', [('A', 'wide', 'കിരണേ, ഉദ്യം സപ്ലയർക്ക് പണം വൈകിയോ'), ('V', 'V', 'അഞ്ജലീ, നാൽപത് ദിവസത്തിനകം പണം നൽകണം'), ('A', 'A', 'അല്ലെങ്കിൽ പലിശ നൽകേണ്ടി വരും'), ('V', 'wide', 'എംഎസ്എംഇ സമാധാൻ പോർട്ടലിൽ പരാതിപ്പെടാം')],
 'പണം നൽകാൻ വൈകിയാൽ\nസമാധാൻ പോർട്ടൽ വഴിയുണ്ട്', topics.CTAS['b2b'][1], theme='crm',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ഉള്ള മൈക്രോ അല്ലെങ്കിൽ സ്മാൾ സപ്ലയർമാർക്ക് പറഞ്ഞ സമയത്തിനകം പണം നൽകണം. പരമാവധി നാൽപത് ദിവസത്തിനകം പണം കിട്ടിയിരിക്കണം. ഇത് സംബന്ധിച്ച് നിങ്ങൾക്ക് എന്തെങ്കിലും സംശയങ്ങൾ ഉണ്ടോ?',
 cap_en='Udyam registered micro or small suppliers must be paid within the agreed time, not exceeding forty days, or interest applies. Do you have any doubts about MSME payments?',
 cap_mg='Udyam registered suppliers-ku time-il payment kodukkanam. 45 days-il koodan പാടില്ല. MSME Samadhaan portal-il complaint kodukkam. Do you have doubts?')

duo('bzd029', 'corporate_vendor', 'A', 'hospital', 'ആദായ നികുതി പിടിക്കുന്നത് എന്തിനാണ്', [('A', 'wide', 'ജോസഫേ, ഇൻവോയ്സ് തുകയിൽ കുറവാണ് കിട്ടിയത്'), ('V', 'V', 'ലക്ഷ്മീ, അവിടെ ടാക്സ് ഡിഡക്ഷൻ ബാധകമാണ്'), ('A', 'A', 'ടിഡിഎസ് കൃത്യമായി പരിശോധിക്കണം'), ('V', 'wide', 'ബില്ല് നൽകും മുൻപ് ഇത് ഉറപ്പാക്കുക')],
 'ടിഡിഎസ് നിയമങ്ങൾ അറിഞ്ഞ്\nഇൻവോയ്സ് നൽകുക', topics.CTAS['b2b'][0], theme='faq',
 cap_ml='ബിസിനസ് ഇടപാടുകളിൽ ഇൻവോയ്സ് തുക നൽകുമ്പോൾ ടിഡിഎസ് ബാധകമാണോ എന്ന് പരിശോധിക്കണം. ഇത് കൃത്യമായി മനസ്സിലാക്കിയില്ലെങ്കിൽ കണക്കുകളിൽ വ്യത്യാസം വരാം. നിങ്ങളുടെ ഇടപാടുകളിൽ ഇത് ശ്രദ്ധിക്കാറുണ്ടോ?',
 cap_en='Check if tax deduction at source applies to your business invoices to avoid discrepancies in your accounts. Do you usually look into this during billing?',
 cap_mg='Business invoices-il TDS applicable ano ennariyuka. Accounts-il mistake varathirikkan ithu sradhikkuka. Ningal ithu check cheyyarundo?')

duo('bzt030', 'collab_deal', 'A', 'classroom', 'മൂന്ന് കാര്യം ഡീലിന് മുൻപ് നോക്കണം', [('A', 'wide', 'ആദർശേ, ഡീൽ ഉറപ്പിക്കും മുൻപ് മൂന്ന് കാര്യം നോക്കൂ'), ('V', 'V', 'നിമ്മീ, മറുകക്ഷിയുടെ ജിഎസ്ടി നമ്പറും രേഖകളും'), ('A', 'A', 'ലാഭവിഹിതം വ്യക്തമാക്കുന്ന കരാറും'), ('V', 'wide', 'കൃത്യമായ ഡെലിവറി തീയതിയും ഉറപ്പാക്കുക')],
 'ഈ മൂന്ന് കാര്യം\nഡീലിന് അത്യാവശ്യം', topics.CTAS['b2b'][1], theme='tip',
 cap_ml='ഒരു ബിസിനസ് കൂട്ടായ്മയോ ഡീലോ ഒപ്പിടും മുൻപ് കക്ഷിയുടെ രേഖകളും, ലാഭവിഹിതം പങ്കിടുന്ന രീതിയും, ഡെലിവറി തീയതിയും കൃത്യമായി എഴുതി തയ്യാറാക്കണം. ഈ വിവരം നിങ്ങളുടെ ബിസിനസ്സ് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Before finalising a deal, check partner credentials, profit sharing terms, and delivery schedules in writing. Send this to a business friend.',
 cap_mg='Deal finalise cheyyum munpu documents, profit split, delivery dates check cheyyuka. Send this to a friend starting a business.')

duo('bzd031', 'first_b2b_client', 'B', 'beach', 'ആശയങ്ങൾ പങ്കിടും മുൻപ് എൻഡിഎ', [('A', 'wide', 'നിഖിലേ, പുതിയ ആശയങ്ങൾ വേറെ കമ്പനിയുമായി പങ്കിട്ടു'), ('V', 'V', 'ദിവ്യേ, അത് അവർ വേറെ എവിടെയെങ്കിലും ഉപയോഗിച്ചാലോ'), ('A', 'A', 'ആശയങ്ങൾ പങ്കിടും മുൻപ് എൻഡിഎ ഒപ്പിടണം'), ('V', 'wide', 'രഹസ്യസ്വഭാവം ഉറപ്പാക്കാൻ കരാർ വേണം')],
 'രഹസ്യങ്ങൾ സൂക്ഷിക്കാൻ\nഎൻഡിഎ ഒപ്പിടുക', topics.CTAS['b2b'][0], theme='new',
 cap_ml='പ്രധാനപ്പെട്ട ആശയങ്ങളോ ഡാറ്റയോ മറ്റുള്ളവരുമായി പങ്കിടുന്നതിന് മുൻപ് രഹസ്യസ്വഭാവം ഉറപ്പാക്കുന്ന എൻഡിഎ ഒപ്പിടുന്നത് നല്ലതാണ്. നിങ്ങളുടെ വിവരങ്ങളുടെ സുരക്ഷയ്ക്ക് ഇത് സഹായിക്കും. ഈ ആശയം നിങ്ങൾക്ക് മനസ്സിലായോ?',
 cap_en='Always sign a non-disclosure agreement before sharing sensitive business ideas or data with others to protect your work. Did you find this helpful?',
 cap_mg='Ideas share cheyyum munpu NDA sign cheyyunnathu nallathu aanu. Athu vazhi data safe aayi vakkam. Did you understand this clearly?')

toon('bzx09', 'collab_deal', 'B', {'A': 'ഹരി', 'B': 'അപ്പൂപ്പൻ'}, 'രണ്ട് കമ്പനി ഒന്നിച്ച്\nഒരു ടെൻഡർ.\nലാഭം എങ്ങനെ?', [('A', 'അപ്പൂപ്പേ, രണ്ട് കമ്പനി ഒന്നിച്ച് ഒരു ടെൻഡർ എടുക്കുന്നു.'), ('B', 'ഹരിേ, ആര് എന്ത് നിക്ഷേപിക്കുന്നു, ലാഭം എങ്ങനെ എന്ന് കരാറിൽ വേണം.'), ('A', 'ആര് ഇൻവോയ്സ് ചെയ്യും എന്നതും പറയണോ?'), ('B', 'അതെ, ആര് കസ്റ്റമറിന് ഇൻവോയ്സ് ചെയ്യും, ആര് പിരിവ് നടത്തും എന്ന് എഴുതണം.')],
 {'title': 'കൊളാബ് കരാർ', 'rows': [('നിക്ഷേപം', 'ആര് എന്ത് ചെയ്യുന്നു'), ('ഇൻവോയ്സ്', 'കസ്റ്റമർക്ക് ബില്ല്'), ('ലാഭം', 'പങ്കിടുന്ന രീതി')], 'total': ('കരാർ', 'എഴുതി വെക്കുക')},
 ['ആര് ഇൻവോയ്സ് ചെയ്യും എന്ന് വ്യക്തമാക്കുക.', 'ലാഭം എങ്ങനെ കണക്കാക്കണമെന്ന് എഴുതുക.'],
 'കൊളാബ് ഡീലിൽ വ്യക്തത വേണം.\nഎഴുതി വെച്ചാൽ തർക്കം കുറയും.', topics.CTAS['b2b'][1], mentor='B', series='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ', ep=9, next='കരാറിൽ നിന്ന് പിന്മാറാൻ വഴി ഉണ്ടോ', scene='office', theme='faq',
 cap_ml='ഹരിയുടെ ആദ്യ കമ്പനി ഡീൽ, എപ്പിസോഡ് 9:\nരണ്ട് കമ്പനികൾ ചേർന്ന് ജോലി ചെയ്യുമ്പോൾ ആര് എന്ത് ഇൻവോയ്സ് ചെയ്യും, ലാഭം എങ്ങനെ പകുതിയാക്കും എന്ന് ആദ്യമേ എഴുതണം.\nകൊളാബ് ഡീലുകൾ എങ്ങനെ സുരക്ഷിതമാക്കാം?\nഈ എപ്പിസോഡ് ഉപകാരപ്രദമായെങ്കിൽ MOU എന്ന് കമന്റ് ചെയ്യൂ!',
 cap_en="Hari's First Company Deal, episode 9:\nWhen two companies collaborate, who invoices the customer and how revenue is split must be clear.\nHow to make collab deals safe?\nComment MOU if this was helpful!",
 cap_mg="Hari's First Company Deal, episode 9:\nRandu companiyum chernnu work cheyyumbol aaru invoice cheyyum ennu ezhuthanam.\nCollab deals engane safe aakkam?\nComment MOU if helpful!")

