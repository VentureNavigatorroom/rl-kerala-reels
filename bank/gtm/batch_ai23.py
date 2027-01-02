# gtm: written by a free AI (groq / openai/gpt-oss-120b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('jmd142', 'first_customers', 'A', 'office', 'ആദ്യ ഉപഭോക്താവിനുള്ള GTM', [('A', 'wide', 'രാഹുലേ, ആദ്യ ഉപഭോക്താവിനുള്ള GTM, ഒരു നിശ്ചിത നഗരത്തിൽ മാത്രം പരീക്ഷിച്ചു'), ('V', 'V', 'നേഹ, അത് മതിയെന്ന് കരുതിയോ?'), ('A', 'A', 'ഒരു നിഷ്, ഒരു നഗരം, ഒരു പ്രശ്നം മാത്രം ലക്ഷ്യമിടേണ്ടതാണ്'), ('V', 'wide', 'ഇത് നിങ്ങളും നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം')],
 'നിഷ് തിരഞ്ഞെടുക്കൂ\nവിപണി പിടിച്ചു', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='ആദ്യ ഉപഭോക്താവിനെ കണ്ടെത്താൻ GTM പ്ലാൻ വേണ്ടേ? നിങ്ങളുടെ ബിസിനസ് ആരംഭിക്കാൻ ഇത് സഹായിക്കും. നിങ്ങൾക്ക് എന്താണ് ചോദ്യമെന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Need a GTM plan to find your first customer? It can help launch your business. What’s your question? Comment below.',
 cap_mg='First customer-ne kittan GTM plan venam? Ithu ningalude business start cheyyan sahayikkum. Question undo? Comment cheyyu.')

duo('jmd145', 'b2b_service_gtm', 'B', 'metro', 'B2B സേവനത്തിന്റെ GTM', [('A', 'wide', 'കിരണേ, B2B സേവനത്തിന്റെ GTM, തീരുമാനക്കാരനെ കണ്ടെത്താൻ സമയം ചെലവഴിച്ചു'), ('V', 'V', 'അഞ്ജലീ, എന്താണ് തെറ്റ്?'), ('A', 'A', 'നിർണ്ണയക്കാരനെ നേരിട്ട് കണ്ടെത്തി, പൈലറ്റ്, റഫറൻസ് ഉറപ്പാക്കണം'), ('V', 'wide', 'ഇത് നിങ്ങളും നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം')],
 'നിർണ്ണയക്കാരനെ കണ്ടെത്തൂ\nപൈലറ്റ് സജ്ജമാക്കൂ', topics.CTAS['gtm'][0], theme='crm',
 cap_ml='B2B സേവനത്തിന് GTM പ്ലാൻ ആവശ്യമാണോ? തീരുമാനക്കാരനെ നേരിട്ട് സമീപിക്കുക. നിങ്ങളുടെ ചോദ്യങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Need a GTM plan for B2B services? Approach the decision maker directly. Comment your questions.',
 cap_mg='B2B service-ine GTM plan venam? Decision maker-ne direct ayi approach cheyyu. Question undo? Comment cheyyu.')

duo('jmd147', 'local_shop_gtm', 'A', 'home', 'സുഹൃത്തിന് GTM പ്ലാൻ ആവശ്യമോ', [('A', 'wide', 'അരുണേ, സുഹൃത്തിന് GTM പ്ലാൻ, കട തുറക്കാൻ വഴിയില്ല'), ('V', 'V', 'സ്നേഹേ, അവന്\u200d എന്ത് ചെയ്യണം?'), ('A', 'A', 'ഒരു നിഷ്, ഒരു ചാനൽ, സ്ഥാപകൻ തന്നെ ആദ്യ സെയിൽസ് ചെയ്യണം'), ('V', 'wide', 'ഇത് നിങ്ങളും നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം, നിങ്ങളുടെ സുഹൃത്ത് കട തുടങ്ങുന്നവന്\u200d')],
 'പ്ലാൻ പങ്കിടൂ\nകൂടി വിജയിക്കുക', topics.CTAS['gtm'][0], theme='new',
 cap_ml='നിങ്ങളുടെ സുഹൃത്തിന് കട ആരംഭിക്കാൻ GTM പ്ലാൻ ആവശ്യമാണോ? ഈ reel അയച്ച് സഹായിക്കുക. ഈ reel നിങ്ങളുടെ സുഹൃതിന് അയക്കൂ.',
 cap_en='Does your friend need a GTM plan to start a shop? Send this reel to help them. Send this reel to your friend.',
 cap_mg='Friend-ine shop start cheyyan GTM plan venam? Ee reel send cheyyu sahayikkan. Ee reel ningalude friend-ine send cheyyu.')
