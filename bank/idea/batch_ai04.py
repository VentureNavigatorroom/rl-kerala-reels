# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd231', 'career_switch', 'B', 'office', 'ജോലി വിട്ട് ബിസിനസ്\nതുടങ്ങാൻ നോക്കുകയാണോ?', [('A', 'wide', 'രാഹുലേ, സേവിങ്സ് തീർന്നു,\nഓർഡറും ഇല്ല.'), ('V', 'V', 'നേഹ, ആദ്യം ജോലി വിടേണ്ട\nആവശ്യം ഉണ്ടോ?'), ('A', 'A', 'ആദ്യമായ് പാർട്ട് ടൈം\nആയി ടെസ്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ\nവഴിയേ മുന്നോട്ട് പോകൂ.')],
 'ജോലി വിടും മുമ്പ്\nഡിമാൻഡ് അറിയൂ.', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ജോലി ഉപേക്ഷിക്കുന്നതിന് മുമ്പ് നിങ്ങളുടെ ഐഡിയ വിപണിയിൽ പരീക്ഷിച്ചു നോക്കൂ. യഥാർത്ഥ ഉപഭോക്താക്കളുടെ പ്രതികരണം അറിയുക.\n\nIDEA എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Test your idea in the market before leaving your job. Check real customer response.\n\nComment IDEA.',
 cap_mg='Job vidunnu munpu idea marketil test cheyyu. Real customer response ariyuka.\n\nComment IDEA.')

duo('ivd232', 'marketplace_idea', 'B', 'metro', 'മാർക്കറ്റ്പ്ലേസ് ആപ്പിന്\nലക്ഷങ്ങൾ മുടക്കണ്ട!', [('A', 'wide', 'കിരണേ, ആപ്പ് ഉണ്ടാക്കി\nആളുകളെ കിട്ടിയില്ല.'), ('V', 'V', 'അഞ്ജലീ, ഇതാണോ നിങ്ങളുടെ\nപ്രശ്നം?'), ('A', 'A', 'ആദ്യം ആപ്പ് വേണ്ട,\nകൈകൊണ്ട് കണക്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'വാട്സ്ആപ്പ് വഴി\nതുടങ്ങി നോക്കൂ.')],
 'ആപ്പിന് മുൻപ്\nഡിമാൻഡ് ഉറപ്പാക്കൂ.', topics.CTAS['idea'][0], theme='new',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്കായി ലക്ഷങ്ങൾ മുടക്കി ആപ്പ് ഉണ്ടാക്കണോ? ആദ്യം വാട്സ്ആപ്പിൽ തുടങ്ങി നോക്കൂ.\n\nVALIDATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Do you need to spend lakhs on an app for a marketplace idea? Start on WhatsApp first.\n\nComment VALIDATE.',
 cap_mg='Marketplace ideakkayi lakhs mudakki app undakkano? First whatsappil thudangi nookku.\n\nComment VALIDATE.')

duo('ivd235', 'career_switch', 'B', 'office', 'ഉദ്യം രജിസ്ട്രേഷൻ\nഎന്തിനാണ് ഫ്രീയായി?', [('A', 'wide', 'രാഹുലേ, ബിസിനസ് തുടങ്ങുമ്പോൾ\nരജിസ്ട്രേഷൻ വേണം.'), ('V', 'V', 'നേഹ, പണം കൊടുത്ത്\nചെയ്യേണ്ടി വരുമോ?'), ('A', 'A', 'സർക്കാർ പോർട്ടൽ\nവഴി സൗജന്യമായി ചെയ്യാം.'), ('V', 'wide', 'തുടക്കത്തിൽ ഈ\nരജിസ്ട്രേഷൻ ധാരാളമാണ്.')],
 'സൗജന്യ ഉദ്യം\nതുടക്കക്കാർക്ക് ഉപയോഗിക്കാം.', topics.CTAS['idea'][0], theme='new',
 cap_ml='ചെറുകിട ബിസിനസുകൾക്കായി സർക്കാർ നൽകുന്ന ഉദ്യം രജിസ്ട്രേഷൻ സൗജന്യമായി എങ്ങനെ ചെയ്യാമെന്ന് അറിയുക.\n\nVALIDATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Learn how to do the free Udyam registration provided by the government for small businesses.\n\nComment VALIDATE.',
 cap_mg='Cherukida businessukalkayi sarkar nalkunna udyam registration സൗജന്യമായി eppadi cheyyamenn ariyuka.\n\nComment VALIDATE.')

duo('ivd236', 'side_project', 'A', 'office', 'കമ്പനി വാല്യുവേഷൻ\nവരുമാനമില്ലാതെ എങ്ങനെ?', [('A', 'wide', 'രാഹുലേ, വരുമാനം ഇല്ലെങ്കിൽ\nവാല്യുവേഷൻ ഇല്ലേ?'), ('V', 'V', 'നേഹ, പ്രൊജക്ഷനും മാർക്കറ്റും\nവച്ച് നോക്കാം.'), ('A', 'A', 'സിഎ സർട്ടിഫിക്കറ്റ്\nആദ്യം സഹായമാകും.'), ('V', 'wide', 'ഉദ്ദേശ്യത്തിനനുസരിച്ച്\nഇത് മാറും.')],
 'വരുമാനമില്ലാത്ത ഐഡിയയുടെ\nവാല്യുവേഷൻ അറിയൂ.', topics.CTAS['idea'][1], theme='crm',
 cap_ml='വരുമാനമില്ലാത്ത സ്റ്റാർട്ടപ്പുകളുടെ വാല്യുവേഷൻ എങ്ങനെ കണക്കാക്കാം? സുഹൃത്തുക്കൾ ആരെങ്കിലും ബിസിനസ് തുടങ്ങുന്നുണ്ടെങ്കിൽ ഈ റീൽ അയച്ചു കൊടുക്കൂ.',
 cap_en='How to calculate valuation for startups with no revenue? Send this reel to a friend starting a business.',
 cap_mg='Varumanamillatha startupinte valuation engane kanakkam? Friendsin ee reel aychu kodukku.')

