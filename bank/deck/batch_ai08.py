# deck: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('dkd161', 'sales_deck', 'A', 'office', '12 പേജുള്ള ഡെക്ക് അയച്ചു\nപക്ഷേ ക്ലയന്റ് നോക്കിയില്ല', [('A', 'wide', 'രാഹുലേ, സെയിൽസ് ഡെക്കിൽ വലിയ വിവരങ്ങൾ കൊടുത്തു.'), ('V', 'V', 'നേഹ, ക്ലയന്റിന് ഇത് വായിക്കാൻ സമയമുണ്ടാകുമോ?'), ('A', 'A', 'അവരുടെ പ്രശ്നവും നമ്മുടെ പരിഹാരവും വേണം.'), ('V', 'wide', 'ചെറിയ ഡെക്ക് കാണുമ്പോൾ തീരുമാനം എളുപ്പമാകും.')],
 'വലിയ വിവരങ്ങൾ വേണ്ട\nചെറിയ ഡെക്ക് മതി', topics.CTAS['deck'][0], theme='crm',
 cap_ml='ക്ലയന്റുകൾക്ക് മുന്നിൽ സെയിൽസ് ഡെക്ക് അവതരിപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ.',
 cap_en="Keep your sales deck short and focused on the client's problem.",
 cap_mg='Clientsinu mumbil sales deck present cheyyumbol sradhikkenda karyangal.')

duo('dkd162', 'grant_deck', 'A', 'library', 'ഗ്രാന്റ് ഡെക്കിൽ വലിയ സ്വപ്നങ്ങൾ\nപക്ഷേ പണം എന്തിന്?', [('A', 'wide', 'അനൂപേ, ആശയങ്ങൾ മാത്രം എഴുതിയാൽ ഗ്രാന്റ് കിട്ടുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇൻക്യുബേറ്ററുകൾക്ക് വ്യക്തത വേണം.'), ('A', 'A', 'പണം എവിടെ ചെലവഴിക്കും എന്ന് കാണിക്കണം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാൻ ഉണ്ടായാൽ അംഗീകാരം ഉറപ്പാണ്.')],
 'തുകയുടെ ഉപയോഗം വ്യക്തമാക്കുക\nഗ്രാന്റ് അടുത്തെത്തും', topics.CTAS['deck'][1], theme='faq',
 cap_ml='ഗ്രാന്റിനും ഇൻക്യുബേറ്ററുകൾക്കും വേണ്ടിയുള്ള ഡെക്കിൽ എന്തൊക്കെ ഉൾപ്പെടുത്തണം?',
 cap_en='How to structure your grant and incubator application deck properly.',
 cap_mg='Grantum incubatorsinum vendiyulla deckil enthenkilum ulkkollanam.')

duo('dkd164', 'bank_deck', 'B', 'home', 'ബാങ്ക് ലോണിനായി ഇൻവെസ്റ്റർ ഡെക്ക്\nകൊടുത്താൽ നടക്കുമോ?', [('A', 'wide', 'അരുണേ, ബാങ്ക് മാനേജർക്ക് ലാഭവിഹിതം കാണണോ?'), ('V', 'V', 'സ്നേഹേ, അവർക്ക് തിരിച്ചടവ് ശേഷിയാണ് പ്രധാനം.'), ('A', 'A', 'ക്യാഷ് ഫ്ലോയും സെക്യൂരിറ്റിയും വേണം.'), ('V', 'wide', 'ബാങ്കിന് വേണ്ടത് പ്രൊജക്റ്റ് റിപ്പോർട്ടാണ്.')],
 'ബാങ്കിന് പ്രൊജക്റ്റ്\nറിപ്പോർട്ട് ഇൻവെസ്റ്റർക്ക്\nപിച്ച് ഡെക്ക്', topics.CTAS['deck'][1], theme='crm',
 cap_ml='ബാങ്ക് ലോണിനും നിക്ഷേപകർക്കും നൽകേണ്ട ഡെക്കുകൾ തമ്മിലുള്ള വ്യത്യാസം.',
 cap_en='Know the difference between a bank lender deck and an investor deck.',
 cap_mg='Bank loaninum nikshepakarkkum nalkേണ്ട deckukal thammilulla vyathyasam.')

duo('dkd167', 'first_raise_deck', 'B', 'office', 'സംരംഭം തുടങ്ങുന്ന കൂട്ടുകാരന്\nഡെക്ക് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'രാഹുലേ, പുതിയ സംരംഭകർ ഡെക്ക് തയ്യാറാക്കുമ്പോൾ ബുദ്ധിമുട്ടാറുണ്ട്.'), ('V', 'V', 'നേഹ, എല്ലാ കാര്യങ്ങളും ഒന്നിച്ച് ഉൾപ്പെടുത്താൻ നോക്കും.'), ('A', 'A', 'ആവശ്യമായ സ്ലൈഡുകൾ മാത്രം വെക്കുക.'), ('V', 'wide', 'ഇത് സ്റ്റാർട്ടപ്പ് തുടങ്ങുന്ന കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ.')],
 'ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന്\nഈ വിവരം അയച്ചു തരൂ', topics.CTAS['deck'][0], theme='crm',
 cap_ml='പുതിയ സംരംഭം തുടങ്ങുന്ന നിങ്ങളുടെ സുഹൃത്തിന് ഈ ഡെക്ക് വിവരങ്ങൾ അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this pitch deck guide with a friend who is starting a business.',
 cap_mg='Puthiya samrambham thudangunna ningalude suhruthinu ee deck vivarangal ayachu kodukku.')

