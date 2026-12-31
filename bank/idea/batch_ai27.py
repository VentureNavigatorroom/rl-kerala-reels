# idea: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd343', 'occasion_products', 'B', 'rooftop', 'ഗിഫ്റ്റ് ബിസിനസിൽ ഈ തെറ്റ്\nവരുത്തരുത്', [('A', 'wide', 'ശ്യാമേ, ഓണത്തിനോ വിവാഹ സീസണിലോ ധാരാളം ഓർഡർ കിട്ടും.'), ('V', 'V', 'ആര്യേ, എന്നാൽ സീസൺ കഴിഞ്ഞാൽ ആരുമില്ല.'), ('A', 'A', 'റിപ്പീറ്റ് ഓർഡറുകൾ വരുന്നുണ്ടോ എന്ന് ആദ്യം പരിശോധിക്കൂ.'), ('V', 'wide', 'സീസണൽ അല്ലാത്ത ദിവസങ്ങളിലും വിപണി ഉണ്ടെന്ന് ഉറപ്പാക്കൂ.')],
 'റിപ്പീറ്റ് ഓർഡർ ഇല്ലെങ്കിൽ\nബിസിനസ് ബുദ്ധിമുട്ടാകും', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ഗിഫ്റ്റ് പോലുള്ള ഒക്കേഷൻ പ്രൊഡക്റ്റുകളിൽ സീസണൽ തിരക്ക് മാത്രം പോരാ. റിപ്പീറ്റ് ഓർഡറുകൾ ലഭിക്കുന്നുണ്ടോ എന്ന് പരിശോധിക്കണം.',
 cap_en='Seasonal rush in gift businesses is not enough. Check for repeat buyers early.',
 cap_mg='Gift businessil seasonal rush mathram pora. Repeat orders varunnundo enn aadyame nokkanam.')

duo('ivd345', 'build_first', 'A', 'classroom', 'ആദ്യം വെബ്സൈറ്റ് നിർമ്മിക്കാമോ?', [('A', 'wide', 'ആദർശേ, പലരും ബിസിനസ് തുടങ്ങുമ്പോൾ വലിയ തുക മുടക്കി വെബ്സൈറ്റ് ഉണ്ടാക്കും.'), ('V', 'V', 'നിമ്മീ, എന്നാൽ കസ്റ്റമർ വരുമോ?'), ('A', 'A', 'ആദ്യം സോഷ്യൽ മീഡിയ വഴി ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യൂ.'), ('V', 'wide', 'യഥാർത്ഥ ഓർഡറുകൾ കിട്ടിയ ശേഷം മാത്രം അടുത്ത ഘട്ടത്തിലേക്ക് പോകൂ.')],
 'വെബ്സൈറ്റിന് മുമ്പ്\nയഥാർത്ഥ ഓർഡർ നോക്കൂ', topics.CTAS['idea'][1], theme='new',
 cap_ml='ആദ്യം വെബ്സൈറ്റ് നിർമ്മിക്കാതെ സോഷ്യൽ മീഡിയ വഴി കസ്റ്റമർ ഡിമാൻഡ് പരിശോധിക്കൂ. ഈ സുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Test demand via social media before building a website. Send this to a friend starting a shop.',
 cap_mg='Aadyam website undakkathe social media vazhi demand test cheyyu. ee koottukaranu ayachu kodukku.')

