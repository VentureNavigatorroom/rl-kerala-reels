# idea: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd219', 'marketplace_idea', 'A', 'classroom', 'കസ്റ്റമറോ സപ്ലയറോ കൂടുതൽ പ്രയാസം?', [('A', 'wide', 'ആദർശേ, മാർക്കറ്റ്പ്ലേസ് ഐഡിയയിൽ ഏത് വശമാണ് കൂടുതൽ ബുദ്ധിമുട്ട്?'), ('V', 'V', 'നിമ്മീ, സാധനങ്ങൾ തരുന്ന സപ്ലയർമാരെ കിട്ടാനാണോ പ്രയാസം?'), ('A', 'A', 'വാങ്ങാൻ എത്തുന്ന കസ്റ്റമർമാരെ കണ്ടെത്താനാണോ ബുദ്ധിമുട്ട്?'), ('V', 'wide', 'നേരിട്ടുള്ള ഓർഡറുകൾ വഴി ഏതാണ് പ്രയാസമെന്ന് തിരിച്ചറിയാം.')],
 'കസ്റ്റമർ തരും മറുപടി\nആദ്യം ടെസ്റ്റ് ചെയ്യൂ', topics.CTAS['idea'][1], theme='new',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് മോഡലിൽ സപ്ലയറാണോ കസ്റ്റമറാണോ കണ്ടെത്താൻ ബുദ്ധിമുട്ടെന്ന് നേരിട്ടുള്ള ഓർഡറുകൾ വഴി മനസ്സിലാക്കാം. ഏതാണ് കൂടുതൽ വെല്ലുവിളി എന്ന് അറിയേണ്ടേ?',
 cap_en='Find out whether getting reliable suppliers or acquiring customers is the harder side by handling initial manual orders. Want to evaluate your model?',
 cap_mg='Marketplace business-il suppliers aano customers aano kooduthal shramakaram ennathu real orders വഴി kandetham. Doubts ullavar comment cheyyu.')

duo('ivt220', 'build_first', 'B', 'beach', '3 കാര്യം: ഐഡിയ ടെസ്റ്റ് ചെയ്യാൻ', [('A', 'wide', 'നിഖിലേ, പുതിയ ബിസിനസ് ഐഡിയ ടെസ്റ്റ് ചെയ്യാൻ 3 കാര്യങ്ങൾ ഓർക്കുക.'), ('V', 'V', 'ദിവ്യേ, ഒന്ന്, ആദ്യം ഒരു നിഷ് മാത്രം തിരഞ്ഞെടുക്കുക.'), ('A', 'A', 'രണ്ട്, ഇൻസ്റ്റാഗ്രാം വഴി നേരിട്ട് ഓർഡറുകൾ നേടുക.'), ('V', 'wide', 'മൂന്ന്, യഥാർത്ഥ ഓർഡറുകൾ വച്ച് മുന്നോട്ട് പോകണോ എന്ന് തീരുമാനിക്കുക.')],
 'ഐഡിയ ആദ്യം ടെസ്റ്റ് ചെയ്യൂ\nപണം ലാഭിക്കൂ', topics.CTAS['idea'][0], theme='tip',
 cap_ml='ഒരു ബിസിനസ് ഐഡിയ വലിയ മുതൽമുടക്കില്ലാതെ ടെസ്റ്റ് ചെയ്യാൻ ഈ 3 കാര്യങ്ങൾ സഹായിക്കും. ഐഡിയ വാലിഡേഷൻ ചെയ്യുന്നതിൽ സംശയമുണ്ടോ? VALIDATE എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='3 essential steps to test your business idea before investing heavily. Focus on one niche and real social media orders. Comment VALIDATE to know more.',
 cap_mg='Business idea test cheyyan ee 3 karyanggal orkkuka. Single niche select chethu real orders valiye test cheyyam. VALIDATE ennu comment cheyyu.')
