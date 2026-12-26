# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd043', 'new_product_price', 'B', 'rooftop', 'പുതിയ ഉൽപ്പന്നത്തിന്റെ വില എങ്ങനെ\nകൂട്ടാം?', [('A', 'wide', 'ശ്യാമേ, പുതിയ സാധനം വിപണിയിൽ ഇറക്കുമ്പോൾ വില നിശ്ചയിക്കാൻ ബുദ്ധിമുട്ടാണ്.'), ('V', 'V', 'ആര്യേ, മറ്റുള്ളവരുടെ വില കണ്ട് അതുപോലെ ഇടാമോ?'), ('A', 'A', 'മുൻകാല ചെലവും സ്വന്തം മാർജിനും കൂട്ടിയാണ് വില ഇടേണ്ടത്.'), ('V', 'wide', 'ജിഎസ്ടി ഉൾപ്പെടെയുള്ള തുക കൃത്യമായി രേഖപ്പെടുത്തണം.')],
 'ചെലവ് കണക്കാക്കൂ\nവില നിശ്ചയിക്കൂ', topics.CTAS['price'][0], theme='new',
 cap_ml='പുതിയ ഉൽപ്പന്നം ഇറക്കുമ്പോൾ എല്ലാ ചെലവുകളും മാർജിനും കണക്കാക്കി വില ഇടുക.\nപുതിയ ഉൽപ്പന്നത്തിന്റെ വില നിശ്ചയിക്കാൻ നിങ്ങൾ എന്തൊക്കെ നോക്കാറുണ്ട്?',
 cap_en='Calculate all costs and margins when pricing a new product.\nWhat factors do you consider for new pricing?',
 cap_mg='Puthiya product irakkumbol ellam costsum marginum kooti vilayiduka.\nNingal enganeya puthiya product price fix cheyyum?')

duo('pzd044', 'discount_trap', 'A', 'library', 'എല്ലാ ദിവസവും ഡിസ്കൗണ്ട് കൊടുത്താൽ\nഎന്ത് സംഭവിക്കും?', [('A', 'wide', 'അനൂപേ, കച്ചവടം കൂട്ടാൻ വേണ്ടി നിരന്തരം വില കുറച്ചു കൊടുക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എന്നിട്ടും കയ്യിൽ ബാക്കി തുക കിട്ടുന്നില്ലല്ലോ.'), ('A', 'A', 'ചെലവിനേക്കാൾ താഴെ ഡിസ്കൗണ്ട് കൊടുത്താൽ നഷ്ടമാണ്.'), ('V', 'wide', 'ഓഫർ നൽകും മുൻപ് ഓരോ ചെലവും പരിശോധിക്കണം.')],
 'ഡിസ്കൗണ്ട് നൽകും മുൻപ്\nചെലവ് നോക്കൂ', topics.CTAS['price'][1], theme='crm',
 cap_ml='അധികം ഡിസ്കൗണ്ട് നൽകുന്നത് കച്ചവടത്തെ ദോഷകരമായി ബാധിക്കാം.\nനിങ്ങളുടെ കടയിൽ സ്ഥിരമായി ഓഫറുകൾ ഉണ്ടാകാറുണ്ടോ?',
 cap_en='Frequent discounts without checking costs can hurt your business.\nDo you run regular offers in your shop?',
 cap_mg='Sthiram discounts koduthaal businessinu nashtam varam.\nNingalude shopil offer nalkarundo?')

duo('pzd045', 'price_raise', 'A', 'metro', 'വില കൂട്ടിയപ്പോൾ കസ്റ്റമേഴ്സ്\nപിന്മാറുന്നുണ്ടോ?', [('A', 'wide', 'കിരണേ, സാധനങ്ങളുടെ വില കൂട്ടിയപ്പോൾ പലരും വാങ്ങാൻ വരുന്നില്ല.'), ('V', 'V', 'അഞ്ജലീ, മുൻകൂട്ടി അറിയിക്കാതെ പെട്ടെന്ന് വില കൂട്ടിയതുകൊണ്ടാകാം.'), ('A', 'A', 'വില കൂട്ടുന്നതിന് കൃത്യമായ കാരണവും മുൻകൂട്ടി അറിയിപ്പും വേണം.'), ('V', 'wide', 'ഉചിതമായ സമയത്ത് കൃത്യമായ കാരണം പറഞ്ഞു വില കൂട്ടാം.')],
 'കാരണസഹിതം അറിയിക്കുക\nവിശ്വാസം നിലനിർത്തുക', topics.CTAS['price'][0], theme='faq',
 cap_ml='വില കൂട്ടാൻ ഉദ്ദേശിക്കുമ്പോൾ കസ്റ്റമേഴ്സിനെ മുൻകൂട്ടി കാരണം സഹിതം അറിയിക്കുക.\nഅവസാനമായി എപ്പോഴാണ് നിങ്ങളുടെ ഉൽപ്പന്നങ്ങളുടെ വില കൂട്ടിയത്?',
 cap_en='Always give notice and a reason before raising prices.\nWhen was the last time you raised your prices?',
 cap_mg='Vila kootumbol mumbuthe thanne karanam ariyikkuka.\nLast eppozhanu ningal vilakal kootiyathu?')

duo('pzd046', 'service_pricing', 'B', 'library', 'ബിസിനസ് തുടങ്ങാൻ തയ്യാറെടുക്കുന്ന\nസുഹൃത്തിന് ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'അനൂപേ, പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ വില എങ്ങനെ ഇടണം എന്ന് അറിയാതെ വിഷമിക്കുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ചെലവുകൾ ഒന്നും കണക്കാക്കാതെ മറ്റുള്ളവരെ കണ്ട് വില ഇടാമോ?'), ('A', 'A', 'ഓരോ ചെലവും കൃത്യമായി കൂട്ടി അതിനൊപ്പം മാർജിൻ വെക്കണം.'), ('V', 'wide', 'മത്സര വില നോക്കാം, പക്ഷേ സ്വന്തം കണക്ക് തെറ്റരുത്.')],
 'ബിസിനസ് തുടങ്ങുന്ന ആ\nസുഹൃത്തിന് അയച്ചു കൊടുക്കൂ', topics.CTAS['price'][0], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങാൻ ആഗ്രഹിക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരം പങ്കുവെക്കൂ.\nഈ റീൽ പുതിയ ബിസിനസ് തുടങ്ങുന്ന ആ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Share this important pricing tip with your friends who are starting a business.\nSend this reel to a friend starting a shop.',
 cap_mg='Puthiya business thudangunna friendsinu ee reel share cheyyoo.\nFriend starting a shop ku ee video anuppu.')



