# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd330', 'side_project', 'B', 'office', 'ജോലി വിട്ട് ബിസിനസ്\nതുടങ്ങാറായോ?', [('A', 'wide', 'രാഹുലേ, ജോലിയിൽ നിന്ന് പിരിയുന്നതിന് മുൻപ് ഈ വഴി നോക്കൂ.'), ('V', 'V', 'നേഹ, ജോലി ചെയ്തുകൊണ്ട് തന്നെ ചെറിയ രീതിയിൽ ടെസ്റ്റ് ചെയ്യാമോ?'), ('A', 'A', 'ആദ്യം സൈഡ് പ്രൊജക്റ്റ് ആയി തുടങ്ങി യഥാർത്ഥ ഓർഡർ നോക്കൂ.'), ('V', 'wide', 'റിസ്ക് കുറച്ച് ബിസിനസ് വളർത്താൻ ഇത് സഹായിക്കും.')],
 'ജോലി വിടും മുൻപ്\nസൈഡ് പ്രൊജക്റ്റ് നോക്കൂ.', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ജോലി വിടുന്നതിന് മുൻപ് ബിസിനസ് ഐഡിയ എങ്ങനെ ടെസ്റ്റ് ചെയ്യണം എന്ന് നോക്കാം. ആദ്യ ഘട്ടത്തിൽ റിസ്ക് കുറയ്ക്കാൻ ഇത് സഹായിക്കും. ഈ ആശയം നിങ്ങൾക്ക് ഉപകാരപ്പെട്ടോ?',
 cap_en='How to test your business idea as a side project before quitting your job. Did you find this helpful?',
 cap_mg='Job vitunnu munpu business idea egane test cheyyanam enn nokkam. Ee ashayam ningalkku upayogappetto?')

duo('ivd331', 'build_first', 'B', 'rooftop', 'പരസ്യത്തിന് മുടക്കിയ പണവും\nകിട്ടിയ ഓർഡറും.', [('A', 'wide', 'ശ്യാമേ, പരസ്യത്തിനായി മുടക്കിയ പണവും കസ്റ്റമർ തന്ന തുകയും നോക്കൂ.'), ('V', 'V', 'ആര്യേ, ഓരോ ഓർഡറിലും എത്ര ലാഭം കിട്ടുന്നുണ്ട്?'), ('A', 'A', 'യൂണിറ്റ് കോസ്റ്റും റിപ്പീറ്റ് ഓർഡറും കൃത്യമായി കണക്കാക്കുക.'), ('V', 'wide', 'കണക്കുകൾ കൃത്യമായാൽ മാത്രമേ ബിസിനസ് നിലനിൽക്കൂ.')],
 'കണക്കുകൾ കൃത്യമായാൽ\nബിസിനസ് മുന്നോട്ട് പോകും.', topics.CTAS['idea'][1], theme='new',
 cap_ml='ഓരോ ഓർഡറിലും ഉള്ള ലാഭവും കസ്റ്റമർ റിപ്പീറ്റും എങ്ങനെ കണക്കാക്കണം? ഈ കാര്യം ശ്രദ്ധിക്കുക. നിങ്ങളുടെ ചിന്തകൾ പങ്കുവെക്കൂ.',
 cap_en='How to calculate order margins and repeat customers properly. Share your thoughts below.',
 cap_mg='Oru orderilum ulla labhavum customer repeativum egane kanakkanam? Ee karyam shraddhikkuka. Ningalude chinthakal pankuvekku.')

duo('ivd333', 'occasion_products', 'A', 'home', 'ഗിഫ്റ്റ് ബിസിനസ്\nതുടങ്ങുമ്പോൾ ഇത് നോക്കൂ.', [('A', 'wide', 'അരുണേ, ഫെസ്റ്റിവൽ സീസണിൽ നല്ല ഓർഡർ കിട്ടാറുണ്ട്.'), ('V', 'V', 'സ്നേഹേ, എന്നാൽ സീസൺ കഴിഞ്ഞാൽ ഓർഡർ കിട്ടാറുണ്ടോ?'), ('A', 'A', 'റിപ്പീറ്റ് ഓർഡർ തരുന്ന കസ്റ്റമേഴ്സിനെ കണ്ടെത്തണം.'), ('V', 'wide', 'സീസൺ അല്ലാത്തപ്പോഴും ബിസിനസ് നടക്കുമോ എന്ന് നോക്കുക.')],
 'റിപ്പീറ്റ് ഓർഡർ ഉറപ്പാക്കാൻ\nആദ്യം പരിശോധിക്കുക.', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഗിഫ്റ്റ് ബിസിനസ് തുടങ്ങുമ്പോൾ റിപ്പീറ്റ് ഓർഡർ എത്ര പ്രധാനം എന്ന് നോക്കാം. ഈ സുഹൃത്തിന് ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ.',
 cap_en='Why repeat orders matter when starting a gift business. Send this video to that friend.',
 cap_mg='Gift business thudangumbol repeat order ethra pradhanam enn nokkam. Ee suhruthinu ee video ayachu kodukku.')
