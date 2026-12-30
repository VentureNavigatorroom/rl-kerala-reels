# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd125', 'client_deal', 'A', 'office', 'ക്ലയന്റ് വാട്സാപ്പിൽ വർക്ക്\nഉറപ്പിച്ചു പക്ഷേ പണം തരാൻ\nമടിക്കുന്നു', [('A', 'wide', 'രാഹുലേ, മെസ്സേജിൽ ഡീൽ ഉറപ്പിച്ചത് കോടതിയിൽ തെളിവ് ആകുമോ?'), ('V', 'V', 'നേഹ, ചാറ്റുകൾ കൈവശം ഉണ്ടെങ്കിലും പ്രശ്നമല്ലേ?'), ('A', 'A', 'ഔദ്യോഗിക കരാർ ഇല്ലാതെ പണം ചോദിക്കാൻ പ്രയാസമാണ്.'), ('V', 'wide', 'കൃത്യമായ കരാർ ഇല്ലാത്ത ഡീലുകൾ എപ്പോഴും റിസ്കാണ്.')],
 'എഴുതി തയ്യാറാക്കിയ കരാർ\nഎപ്പോഴും സുരക്ഷിതമാണ്', topics.CTAS['contract'][0], theme='crm',
 cap_ml='വാട്സാപ്പ് ചാറ്റുകൾ ബിസിനസിൽ ഡീൽ ഉറപ്പിക്കാൻ സഹായിക്കുമെങ്കിലും ഒപ്പിട്ട കരാറിന് വലിയ നിയമസാധുതയുണ്ട്. ക്ലയന്റുകളുമായി സംസാരിച്ച് കൃത്യമായ നിബന്ധനകളിൽ കരാർ ഉണ്ടാക്കുക. ഈ വിവരം ഒരു ഫ്രണ്ട് ബിസിനസ് തുടങ്ങാൻ ഉദ്ദേശിക്കുന്നുണ്ടെങ്കിൽ അയച്ചുകൊടുക്കൂ.',
 cap_en='Chat confirmations help, but a signed written contract provides much stronger legal protection for your business deals. Send this to a friend who is starting a business.',
 cap_mg='WhatsApp chats help prove a deal, but a signed written contract is far stronger. Send this to a friend who is starting a business.')

duo('kcd126', 'vendor_deal', 'B', 'library', 'വെൻഡർ സാധനം വൈകിപ്പിച്ചാൽ\nനഷ്ടം ആര് വഹിക്കണം', [('A', 'wide', 'അനൂപേ, പറഞ്ഞ സമയത്ത് സാധനങ്ങൾ കിട്ടിയില്ലെങ്കിൽ എന്ത് ചെയ്യും?'), ('V', 'V', 'ഗ്രീഷ്മേ, കരാറിൽ ഡെലിവറി തീയതി കൃത്യമായി എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'വ്യക്തമായ ഡെലിവറി വ്യവസ്ഥകൾ ഇല്ലെങ്കിൽ തർക്കം ഉണ്ടാകാം.'), ('V', 'wide', 'ടൈംലൈൻ വ്യക്തമാക്കാത്ത കരാറുകൾ ഒഴിവാക്കുക.')],
 'കൃത്യമായ ടൈംലൈൻ\nവ്യാപാരത്തിന് അത്യാവശ്യം', topics.CTAS['contract'][1], theme='faq',
 cap_ml='വെൻഡർമാരുമായി കരാർ ഉണ്ടാക്കുമ്പോൾ ഡെലിവറി തീയതിയും വൈകിയാൽ ഉള്ള നടപടികളും വ്യക്തമായി എഴുതണം. ഈ വിവരം ബിസിനസ് നടത്തുന്ന സുഹൃത്തിന് അയച്ചുകൊടുക്കൂ.',
 cap_en='Always include delivery timelines and delay clauses in your vendor agreements. Send this to a friend who runs a business.',
 cap_mg='Always include delivery timelines and delay clauses in your vendor agreements. Send this to a friend who runs a business.')

duo('kcd129', 'vendor_deal', 'B', 'metro', 'ഇൻവെസ്റ്റർ വരുമ്പോൾ കരാറുകൾ\nപരിശോധിക്കുന്നത് എങ്ങനെയെന്ന്\nഅറിയാമോ', [('A', 'wide', 'കിരണേ, ഡ്യൂ ഡിജിലിൻസ് സമയത്ത് പ്രധാന കരാറുകൾ ചോദിക്കാറുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, കമ്പനിയുടെ പ്രധാന കസ്റ്റമർ, വെൻഡർ കരാറുകൾ നോക്കില്ലേ?'), ('A', 'A', 'കരാറുകൾ കൃത്യമായി സൂക്ഷിക്കാൻ ഒരു രജിസ്റ്റർ വേണം.'), ('V', 'wide', 'നിയമപരമായ രേഖകൾ എപ്പോഴും പുതുതായി സൂക്ഷിക്കുക.')],
 'കൃത്യമായ കരാർ രജിസ്റ്റർ\nബിസിനസിന് കരുത്ത്', topics.CTAS['contract'][1], theme='faq',
 cap_ml='നിക്ഷേപകർ വരുമ്പോൾ കമ്പനിയുടെ പ്രധാന കരാറുകളും രേഖകളും സൂക്ഷ്മമായി പരിശോധിക്കും. അതിനാൽ കരാറുകൾ കൃത്യമായി സൂക്ഷിക്കുക.',
 cap_en='Investors thoroughly check customer and vendor contracts during due diligence.',
 cap_mg='Investors thoroughly check customer and vendor contracts during due diligence.')

duo('kcd130', 'staff_contract', 'A', 'classroom', 'കരാർ കാലാവധി കഴിഞ്ഞിട്ടും\nജോലി തുടർന്നാൽ എന്ത് സംഭവിക്കും', [('A', 'wide', 'ആദർശേ, കാലാവധി തീർന്ന അഗ്രിമെന്റ് വീണ്ടും പുതുക്കേണ്ടേ?'), ('V', 'V', 'നിമ്മീ, പഴയ നിബന്ധനകൾ തന്നെയാണോ പിന്നീട് ബാധകമാകുന്നത്?'), ('A', 'A', 'കാലഹരണപ്പെട്ട കരാറുകൾ പുതിയ പ്രശ്നങ്ങൾ ഉണ്ടാക്കാം.'), ('V', 'wide', 'കൃത്യസമയത്ത് കരാർ പുതുക്കുന്നത് സുരക്ഷിതമാണ്.')],
 'കരാറുകൾ പുതുക്കുക\nനിയമപരമായ ബാധ്യതയാണ്', topics.CTAS['contract'][0], theme='new',
 cap_ml='കരാർ കാലാവധി അവസാനിച്ച ശേഷം അതേ വ്യവസ്ഥകളിൽ മുന്നോട്ട് പോകുമ്പോൾ പുതിയ കരാർ ഒപ്പിടുന്നത് നല്ലതാണ്.',
 cap_en='Renewing expired contracts on time prevents legal ambiguities.',
 cap_mg='Renewing expired contracts on time prevents legal ambiguities.')

