# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd347', 'marketplace_idea', 'A', 'library', 'മാർക്കറ്റ്പ്ലേസ് ഐഡിയ\nഉണ്ടോ? ആപ്പ്\nഉടൻ വേണ്ട.', [('A', 'wide', 'അനൂപേ, ഫേസ്ബുക്ക് പോസ്റ്റ്\nമതിയാകും.'), ('V', 'V', 'ഗ്രീഷ്മേ, ആപ്പ് വേണം\nഎന്ന് കരുതിയോ?'), ('A', 'A', 'ആദ്യം ഓർഡറുകൾ\nകണ്ടെത്തൂ.'), ('V', 'wide', 'കൈയോടെ ചെയ്യൂ\nഎല്ലാം.')],
 'ആപ്പ് പണിയും മുമ്പ്\nഓർഡർ നോക്കൂ.', topics.CTAS['idea'][1], theme='faq',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ഐഡിയക്ക് ആദ്യമേ ആപ്പ് ആവശ്യമില്ല. സോഷ്യൽ മീഡിയ വഴി കസ്റ്റമേഴ്സിനെ കണ്ടെത്തൂ. നിങ്ങളുടെ ഐഡിയ എന്താണ്?',
 cap_en="Marketplace ideas don't need an app right away. Find customers via social media first. What is your idea?",
 cap_mg='Marketplace ideakku aadhyame app avashyamilla. Social media vazhi customersine kandethu. Ningalude idea enthanu?')

duo('ivd349', 'occasion_products', 'B', 'home', 'ഗിഫ്റ്റ് ബിസിനസ്\nതുടങ്ങുന്നുവോ?\nഇത് ശ്രദ്ധിക്കൂ.', [('A', 'wide', 'അരുണേ, ഓണക്കാലത്ത്\nനല്ല കച്ചവടം.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്ത്\nസംഭവിക്കും?'), ('A', 'A', 'റിപ്പീറ്റ് ഓർഡർ\nവരുമോ?'), ('V', 'wide', 'സ്ഥിരം കസ്റ്റമർ\nവേണം.')],
 'റിപ്പീറ്റ് ഓർഡർ\nവളരെ പ്രധാനം.', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ഗിഫ്റ്റ് പോലുള്ള ഒക്കേഷൻ പ്രൊഡക്റ്റുകളിൽ സ്ഥിരം കസ്റ്റമേഴ്സ് ഉണ്ടോ എന്ന് പരിശോധിക്കണം. നിങ്ങളുടെ അഭിപ്രായം കമന്റ് ചെയ്യൂ.',
 cap_en='Check for repeat buyers when starting occasion-based gift businesses. Comment your thoughts.',
 cap_mg='Gift ulla occasion productsil sthiram customers undo ennu parisodhikkanam. Ningalude abhiprayam comment cheyu.')

duo('ivt350', 'career_switch', 'A', 'metro', '3 കാര്യം:\nഐഡിയ വാലിഡേഷൻ\nചെയ്യേണ്ടത് എങ്ങനെ?', [('A', 'wide', 'കിരണേ, ഒന്നാമത് ഒരു\nനിഷ് മാത്രം.'), ('V', 'V', 'അഞ്ജലീ, രണ്ടാമത് സോഷ്യൽ\nമീഡിയ ടെസ്റ്റ്.'), ('A', 'A', 'മൂന്നാമത് ആദ്യ\nഓർഡറുകൾ.'), ('V', 'wide', 'ഇതാണ് ശരിയായ\nവഴി.')],
 'ശരിയായ രീതിയിൽ\nതുടങ്ങാം.', topics.CTAS['idea'][1], theme='tip',
 cap_ml='ഐഡിയ വാലിഡേഷൻ ചെയ്യാനുള്ള മൂന്ന് പ്രധാന കാര്യങ്ങൾ. ഇത് സുഹൃത്തുക്കൾക്ക് അയച്ചു കൊടുക്കൂ.',
 cap_en='Three key things for idea validation. Send this to friends who need it.',
 cap_mg='Idea validation cheyyanulla munnu pradhana karyangal. Ithu suhruthukalkku ayachu kodukku.')

duo('ivd352', 'side_project', 'B', 'gym', 'ഉദ്യം രജിസ്ട്രേഷൻ\nഎങ്ങനെ\nസഹായകരമാകും?', [('A', 'wide', 'ജസ്റ്റിനേ, സൗജന്യമായി\nചെയ്യാവുന്നതാണ്.'), ('V', 'V', 'റിയാ, ആധാർ മാത്രം\nമതിയാകുമോ?'), ('A', 'A', 'ആദ്യം ടെസ്റ്റ്\nചെയ്യാൻ ഉത്തമം.'), ('V', 'wide', 'നിയമപരമായ\nശ്രദ്ധ വേണം.')],
 'ഉദ്യം വഴി\nതുടങ്ങാം.', topics.CTAS['idea'][1], theme='new',
 cap_ml='ഉദ്യം രജിസ്ട്രേഷൻ ബിസിനസ് തുടങ്ങാൻ എങ്ങനെ സഹായിക്കുന്നു? നിങ്ങളുടെ സംശയങ്ങൾ താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='How does Udyam registration help start a business? Comment your questions below.',
 cap_mg='Udyam registration business thudangan engane sahayyakkunnu? Ningalude samshayangal thazhe comment cheyu.')

