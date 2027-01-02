# contract: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('kcd206', 'vendor_deal', 'B', 'office', 'സപ്ലയർ കരാറിലെ\nപ്രധാന പിഴവുകൾ', [('A', 'wide', 'രാഹുലേ, സപ്ലയറുമായുള്ള ഡീലിൽ സാധനങ്ങൾ വൈകി വന്നാൽ ആര് നഷ്ടം നോക്കും?'), ('V', 'V', 'നേഹ, കരാറിൽ ഇത് വ്യക്തമായി എഴുതിയിട്ടുണ്ടോ?'), ('A', 'A', 'പലപ്പോഴും ഇത്തരം കാര്യങ്ങൾ ശ്രദ്ധിക്കാതെയാണ് പലരും ഡീൽ ഉറപ്പിക്കുന്നത്.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ നിബന്ധനകൾ കൃത്യമാക്കുക.')],
 'നിബന്ധനകൾ തുടക്കത്തിൽ\nതെന്നെ വ്യക്തമാക്കുക', topics.CTAS['contract'][1], theme='crm',
 cap_ml='സപ്ലയർ കരാറുകളിൽ ഒഴിവാക്കേണ്ട തെറ്റുകൾ എന്തൊക്കെയാണ്? ഈ വിവരം പുതിയ സംരംഭകർക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='What are the mistakes to avoid in supplier contracts? Send this to new entrepreneurs.',
 cap_mg='Supplier contracts-il ozhivaakkenda thettukal enthennaanu? Ee vivaram puthiya sanrambhakarkku ayachu kodukku.')

duo('kct207', 'staff_contract', 'A', 'office', '3 കാര്യം:\nഎംപ്ലോയ്മെന്റ് കരാർ', [('A', 'wide', 'രാഹുലേ, തൊഴിൽ കരാറിൽ ജോലിയുടെ സ്വഭാവം വ്യക്തമായി എഴുതണം.'), ('V', 'V', 'നേഹ, രണ്ടാമതായി, നോട്ടിസ് പിരിയഡ് സംബന്ധിച്ച വ്യവസ്ഥകൾ വേണം.'), ('A', 'A', 'മൂന്നാമതായി, രഹസ്യസ്വഭാവമുള്ള വിവരങ്ങൾ സൂക്ഷിക്കാനുള്ള നിബന്ധനകൾ ഉണ്ടാകണം.'), ('V', 'wide', 'ഈ മൂന്ന് കാര്യങ്ങൾ ഒഴിവാക്കരുത്.')],
 'കരാർ നിയമങ്ങൾ\nഎപ്പോഴും പാലിക്കുക', topics.CTAS['contract'][0], theme='tip',
 cap_ml='എംപ്ലോയ്മെന്റ് കരാറിൽ ഉണ്ടായിരിക്കേണ്ട പ്രധാന കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഇത് മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='What are the key things that should be in an employment contract? Share this with others.',
 cap_mg='Employment contract-il undaayirikkenna pradhaana karyangal enthennaanu? Ithu mattullavarekku ethikku.')

duo('kcd208', 'unpaid_dues', 'A', 'office', 'കരാർ ലംഘനം ഉണ്ടായാൽ\nഎന്ത് ചെയ്യണം?', [('A', 'wide', 'രാഹുലേ, ഒപ്പിട്ട കരാറിലെ വ്യവസ്ഥകൾ പാലിക്കാതെ വരുമ്പോൾ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹ, ഇത്തരം തർക്കങ്ങൾ പരിഹരിക്കാൻ എന്താണ് വഴി?'), ('A', 'A', 'കരാറിൽ പറഞ്ഞിരിക്കുന്ന തർക്ക പരിഹാര മാർഗ്ഗങ്ങൾ നോക്കുക.'), ('V', 'wide', 'നിയമപരമായ വഴിയിലൂടെ മുന്നോട്ട് പോവുക.')],
 'തർക്കങ്ങൾ നിയമപരമായി\nപരിഹരിക്കുക', topics.CTAS['contract'][0], theme='faq',
 cap_ml='കരാർ തർക്കങ്ങൾ പരിഹരിക്കുന്നതിനുള്ള വഴികൾ എന്തൊക്കെയാണ്? നിങ്ങൾക്ക് ഇതുമായി ബന്ധപ്പെട്ട എന്തെങ്കിലും അനുഭവങ്ങൾ ഉണ്ടോ?',
 cap_en='What are the ways to resolve contract disputes? Do you have any experiences related to this?',
 cap_mg='Contract disputes pariharikkunna vazhikal enthennaanu? Ningalkku ithumaayi sambandhappetta enthengilum anubhavangal undo?')

