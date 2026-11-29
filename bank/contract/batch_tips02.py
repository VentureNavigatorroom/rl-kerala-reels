# contract tips 02 (30 Nov), theme="tip". Facts only from topics.FACTS_CONTRACT. General information, not legal advice; no prices, no stamp duty amounts.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_CONTRACT, CTA_VENDOR = topics.CTA_CONTRACT, topics.CTA_VENDOR

duo('kct002', 'client_deal', 'A', 'gym', 'ഒരു ബിസിനസിന്\nവേണ്ട\n5 കരാറുകൾ', [('A', 'wide', 'ജസ്റ്റിനേ, ഒരു ചെറിയ ബിസിനസിന് സാധാരണ ഏതൊക്കെ കരാർ വേണം?'), ('V', 'V', 'റിയേ, ഒന്ന്: ക്ലയന്റ് അല്ലെങ്കിൽ സർവീസ് കരാർ. രണ്ട്: വെണ്ടർ അല്ലെങ്കിൽ സപ്ലയർ കരാർ.'), ('A', 'A', 'ബാക്കി മൂന്ന്?'), ('V', 'V', 'മൂന്ന്: ജോലിക്കാരുടെയും കൺസൾട്ടന്റിന്റെയും. നാല്: വാടക കരാർ. അഞ്ച്: ഡിസ്ട്രിബ്യൂട്ടർ അല്ലെങ്കിൽ ഫ്രാഞ്ചൈസി.'), ('A', 'wide', 'എന്റെ ജിമ്മിൽ ഇതിൽ നാലെണ്ണം ഉണ്ട്.'), ('V', 'wide', 'അഞ്ച് ബന്ധം, അഞ്ച് കരാർ.')],
 'അഞ്ച് ബന്ധം,\nഅഞ്ച് കരാർ', CTA_CONTRACT, theme='tip',
 cap_ml='ഒരു ബിസിനസിന് സാധാരണ വേണ്ട 5 കരാറുകൾ: ക്ലയന്റ് / സർവീസ്, വെണ്ടർ / സപ്ലയർ, ജോലിക്കാർ / കൺസൾട്ടന്റ്, വാടക, ഡിസ്ട്രിബ്യൂട്ടർ / ഫ്രാഞ്ചൈസി. നിങ്ങൾക്ക് ഇതിൽ ഏതൊക്കെ ഉണ്ട്?',
 cap_en='Five contracts a business usually needs: client or service, vendor or supplier, employment or consultant, rent or lease, and distributor or franchise. Which ones do you have in writing?',
 cap_mg='Oru business-inu saadhaarana venda 5 karaarukal: client / service, vendor / supplier, staff / consultant, vaadaka, distributor / franchise. Ningalkku ithil ethokke undu?')

duo('kct003', 'client_deal', 'B', 'classroom', 'ഇ-സ്റ്റാമ്പിംഗ്:\nഒപ്പിടും മുമ്പ്\n3 പടി', [('A', 'wide', 'ആദർശേ, ഇ-സ്റ്റാമ്പിംഗ് എന്ന് കേട്ടു. അതെന്താ?'), ('V', 'V', 'നിമ്മീ, കടലാസ് സ്റ്റാമ്പ് പേപ്പറിന് പകരം ഇലക്ട്രോണിക് ആയി സ്റ്റാമ്പ് ഡ്യൂട്ടി അടയ്ക്കുന്ന രീതി. കേരളത്തിൽ ലഭ്യമാണ്.'), ('A', 'A', 'എങ്ങനെ തുടങ്ങും?'), ('V', 'V', 'ഒന്ന്: കരാറിന്റെ തരം ഉറപ്പാക്കുക. രണ്ട്: ഡ്യൂട്ടി ഔദ്യോഗിക പട്ടികയിൽ നോക്കുക. മൂന്ന്: ഒപ്പിടും മുമ്പ് സ്റ്റാമ്പ് ചെയ്യുക.'), ('A', 'wide', 'ഊഹിച്ച തുക വേണ്ട, ഔദ്യോഗിക പട്ടിക മതി.'), ('V', 'wide', 'സ്റ്റാമ്പ് ആദ്യം, ഒപ്പ് പിന്നെ.')],
 'സ്റ്റാമ്പ് ആദ്യം,\nഒപ്പ് പിന്നെ', CTA_CONTRACT, theme='tip',
 cap_ml='ഇ-സ്റ്റാമ്പിംഗ് എന്നാൽ കടലാസ് സ്റ്റാമ്പ് പേപ്പറിന് പകരം ഇലക്ട്രോണിക് ആയി സ്റ്റാമ്പ് ഡ്യൂട്ടി അടയ്ക്കുന്നത്; കേരളത്തിൽ ലഭ്യമാണ്. കരാറിന്റെ തരം ഉറപ്പാക്കി, ഡ്യൂട്ടി ഔദ്യോഗിക പട്ടികയിൽ നോക്കി, ഒപ്പിടും മുമ്പ് സ്റ്റാമ്പ് ചെയ്യുക. നിങ്ങൾ ഇ-സ്റ്റാമ്പ് ഉപയോഗിച്ചിട്ടുണ്ടോ?',
 cap_en='E-stamping means paying stamp duty electronically instead of buying paper stamp paper, and it is available in Kerala. Three steps: confirm the type of agreement, check its duty in the official schedule (never guess), and stamp before you sign. Used it yet?',
 cap_mg='E-stamping ennaal kadalaasu stamp paper-inu pakaram electronic aayi stamp duty adaykkunnathu; Kerala-thil labhyamaanu. Karaarinte tharam urappaakki, duty official pattikayil nokki, oppidum mumpu stamp cheyyuka. Ningal e-stamp upayogichittundo?')

duo('kct004', 'unpaid_dues', 'A', 'hospital', 'വാട്സാപ്പിൽ\nഡീൽ ഉറപ്പിച്ചോ?\nഉടൻ 3 കാര്യം', [('A', 'wide', 'ജോസഫേ, ഒരു ആശുപത്രി കാന്റീനിലേക്ക് സപ്ലൈ വാട്സാപ്പിൽ ഉറപ്പിച്ചു. ഇനി എന്ത് ചെയ്യണം?'), ('V', 'V', 'ലക്ഷ്മീ, ഒന്ന്: ആ ചാറ്റും ഇമെയിലും സ്ക്രീൻഷോട്ട് എടുത്ത് സൂക്ഷിക്കുക. ഡീൽ തെളിയിക്കാൻ അത് സഹായിക്കും.'), ('A', 'A', 'അത് മതിയോ?'), ('V', 'V', 'പോരാ. രണ്ട്: സമ്മതിച്ചതെല്ലാം ഒരു എഴുതിയ കരാറാക്കുക. മൂന്ന്: ശരിയായി സ്റ്റാമ്പ് ചെയ്ത് രണ്ടുപേരും ഒപ്പിടുക.'), ('A', 'wide', 'ചാറ്റ് തുടക്കം, കരാർ ഉറപ്പ്.'), ('V', 'wide', 'സ്ക്രീൻഷോട്ട് സഹായം, ഒപ്പ് ശക്തി.')],
 'സ്ക്രീൻഷോട്ട് സഹായം,\nഒപ്പ് ശക്തി', CTA_VENDOR, theme='tip',
 cap_ml='വാട്സാപ്പിൽ ഡീൽ ഉറപ്പിച്ചാൽ ഉടൻ 3 കാര്യം: ചാറ്റും ഇമെയിലും സൂക്ഷിക്കുക, സമ്മതിച്ചതെല്ലാം എഴുതിയ കരാറാക്കുക, ശരിയായി സ്റ്റാമ്പ് ചെയ്ത് ഒപ്പിടുക. മെസേജുകൾ സഹായിക്കും, ഒപ്പിട്ട കരാർ വളരെ ശക്തം. നിങ്ങളുടെ അവസാന ഡീൽ എവിടെയാണ് ഉറപ്പിച്ചത്?',
 cap_en="Closed a deal on WhatsApp? Three things right away: save the chat and emails, turn everything agreed into a written contract, and stamp it properly and have both sides sign. Messages help prove a deal; a signed contract is far stronger. Where did you close your last deal?",
 cap_mg='WhatsApp-il deal urappichaal udan 3 kaaryam: chat-um email-um sookshikkuka, sammathichathellaam ezhuthiya karaaraakkuka, shariyaayi stamp cheythu oppiduka. Ningalude avasaana deal evideyaanu urappichathu?')

duo('kct005', 'vendor_deal', 'B', 'rooftop', 'കരാറുകൾ\nഎവിടെയൊക്കെയോ?\nഒരു ഷീറ്റ്, 4 കോളം', [('A', 'wide', 'ശ്യാമേ, ഒപ്പിട്ട കരാറുകൾ ഡ്രോയറിലും ഇമെയിലിലും ഒക്കെയായി ചിതറിക്കിടക്കുന്നു.'), ('V', 'V', 'ആര്യേ, ഒരു കരാർ ഷീറ്റ് ഉണ്ടാക്കൂ. ഒന്ന്: ആരുമായി. രണ്ട്: എന്തിന്.'), ('A', 'A', 'ബാക്കി രണ്ട് കോളം?'), ('V', 'V', 'മൂന്ന്: തുടങ്ങിയ തീയതിയും തീരുന്ന തീയതിയും. നാല്: ഒപ്പിട്ട, സ്റ്റാമ്പ് ചെയ്ത കോപ്പി എവിടെ.'), ('A', 'wide', 'ഇൻവെസ്റ്റർ ചോദിച്ചാൽ ഒറ്റ ഫോൾഡർ.'), ('V', 'wide', 'കരാർ ഒപ്പിട്ടാൽ പോരാ, കണ്ടെത്താനാകണം.')],
 'ഒപ്പിട്ടാൽ പോരാ,\nകണ്ടെത്താനാകണം', CTA_VENDOR, theme='tip',
 cap_ml='എല്ലാ കരാറുകൾക്കും ഒരു ഷീറ്റ്, 4 കോളം: ആരുമായി, എന്തിന്, തുടങ്ങിയതും തീരുന്നതുമായ തീയതി, ഒപ്പിട്ട സ്റ്റാമ്പ് ചെയ്ത കോപ്പി എവിടെ. ഡ്യൂ ഡിലിജൻസിൽ ഇൻവെസ്റ്റർമാർ പ്രധാന കരാറുകൾ നോക്കും. നിങ്ങളുടെ കരാറുകൾ ഒരിടത്താണോ?',
 cap_en="Contracts scattered across drawers and inboxes? Keep one sheet with four columns: with whom, for what, start and end dates, and where the signed, stamped copy is. Investors check key customer and vendor contracts during due diligence. Are yours in one place?",
 cap_mg='Ella karaarukalkkum oru sheet, 4 column: aarumaayi, enthinu, thudangiyathum theerunnathumaaya theeyathi, oppitta stamp cheytha copy evide. Ningalude karaarukal oridathaano?')
