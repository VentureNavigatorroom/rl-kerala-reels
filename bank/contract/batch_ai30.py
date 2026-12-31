# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd175', 'client_deal', 'B', 'office', 'ക്ലയന്റുമായുള്ള കരാറിൽ\nIP ആരുടെ കൈയിൽ?', [('A', 'wide', 'രാഹുലേ, ക്ലയന്റിന് വർക്ക് ചെയ്തു കൊടുക്കുമ്പോൾ IP ആർക്കെന്ന് എഴുതണം.'), ('V', 'V', 'നേഹ, IP എന്നാൽ എന്താണ്?'), ('A', 'A', 'ഇന്റലക്ച്വൽ പ്രോപ്പർട്ടി, അതായത് ചെയ്ത വർക്കിന്റെ അവകാശം.'), ('V', 'wide', 'കരാറിൽ ഇത് വ്യക്തമാക്കാത്തത് വലിയ പ്രശ്നമാകും.')],
 'കരാറിൽ IP വ്യക്തമാക്കുക,\nതർക്കങ്ങൾ ഒഴിവാക്കാം', topics.CTAS['contract'][0], theme='faq',
 cap_ml='ക്ലയന്റ് കരാറിൽ IP അതായത് വർക്കിന്റെ അവകാശം ആരുടെ കൈയിലാണെന്ന് വ്യക്തമായി എഴുതണം. ഇത് ഭാവിയിലെ തർക്കങ്ങൾ ഒഴിവാക്കാൻ സഹായിക്കും.\n\nCONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Always specify who owns the IP in your client agreements to avoid future disputes.\n\nComment CONTRACT.',
 cap_mg='Client agreement-ൽ IP ആരുടെ കൈയിലാണെന്ന് വ്യക്തമായി എഴുതണം.\n\nComment CONTRACT.')

duo('kcd176', 'vendor_deal', 'B', 'library', 'സപ്ലയറുമായുള്ള കരാറിൽ\nഡെലിവറി സമയം കൃത്യമാണോ?', [('A', 'wide', 'അനൂപേ, സാധനങ്ങൾ വൈകി വന്നാൽ ബിസിനസ് തടസ്സപ്പെടും.'), ('V', 'V', 'ഗ്രീഷ്മേ, അതിന് എന്ത് ചെയ്യണം?'), ('A', 'A', 'ഡെലിവറി സമയവും വൈകിയാൽ ഉള്ള നടപടിയും കരാറിൽ എഴുതണം.'), ('V', 'wide', 'ഇത് സപ്ലയർക്ക് കൃത്യത നൽകും.')],
 'ഡെലിവറി സമയം കൃത്യമാക്കുക,\nബിസിനസ് സുഗമമാക്കുക', topics.CTAS['contract'][1], theme='crm',
 cap_ml='സപ്ലയറുമായുള്ള കരാറിൽ ഡെലിവറി സമയവും വൈകിയാൽ ഉള്ള കാര്യങ്ങളും വ്യക്തമായി എഴുതണം.\n\nVENDOR എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Include delivery timelines and delay terms in your vendor agreements.\n\nComment VENDOR.',
 cap_mg='Vendor agreement-ൽ ഡെലിവറി സമയവും കാര്യങ്ങളും വ്യക്തമായി എഴുതണം.\n\nComment VENDOR.')

duo('kcd178', 'unpaid_dues', 'A', 'home', 'വാട്സാപ്പ് ചാറ്റ് മാത്രം\nകരാറിന് പകരം മതിയോ?', [('A', 'wide', 'അരുണേ, ചാറ്റുകൾ ഡീൽ തെളിയിക്കാൻ സഹായിക്കും.'), ('V', 'V', 'സ്നേഹേ, പക്ഷേ അത് പോരേ?'), ('A', 'A', 'ഒപ്പിട്ട എഴുതപ്പെട്ട കരാർ ആണ് ഏറ്റവും ശക്തമായ തെളിവ്.'), ('V', 'wide', 'ചാറ്റുകൾ മാത്രം ആശ്രയിക്കുന്നത് റിസ്കാണ്.')],
 'വാട്സാപ്പ് ചാറ്റുകൾ പോരാ,\nകരാർ ഒപ്പിടുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='വാട്സാപ്പ് സന്ദേശങ്ങൾ ഡീൽ തെളിയിക്കാൻ സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട എഴുതപ്പെട്ട കരാറാണ് ഏറ്റവും ശക്തം.\n\nCONTRACT എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Chats help prove a deal, but a signed written contract is far stronger.\n\nComment CONTRACT.',
 cap_mg='WhatsApp chats help, but signed written contract is much stronger.\n\nComment CONTRACT.')
