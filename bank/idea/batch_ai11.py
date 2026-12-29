# idea: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ivd266', 'side_project', 'A', 'home', 'ജോലി വിടരുത്.\nസൈഡ് പ്രൊജക്റ്റ് ആക്കി\nടെസ്റ്റ് ചെയ്യൂ.', [('A', 'wide', 'അരുണേ, ഞാൻ ജോലി വിട്ട് ബിസിനസ് തുടങ്ങാൻ ഡിസിഷൻ എടുത്തു.'), ('V', 'V', 'സ്നേഹേ, എങ്ങനെ? ആദ്യം സൈഡ് പ്രൊജക്റ്റ് ആക്കി ഓർഡർ നോക്കൂ.'), ('A', 'A', 'രാത്രി സമയം ഓർഡർ കിട്ടിയാണെങ്കിൽ മാത്രമേ ജോലി വിടൂ.'), ('V', 'wide', 'ഓർഡർ വരെയട്ടെ. അതിനു ശേഷം മാത്രം റിസൈഗ്നേഷൻ.')],
 'ഓർഡർ വരെയ്ക്കൂ.\nഅതിനു ശേഷം മാത്രം.', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ജോലി വിട്ട് ബിസിനസ് തുടങ്ങുന്നത് വലിയ ഒരു തീരുമാനമാണ്. ആദ്യം സൈഡ് പ്രൊജക്റ്റ് ആക്കി യഥാർത്ഥ ഓർഡറുകളുടെ എണ്ണം നോക്കുക. ഓർഡറുകൾ സ്ഥിരതയുള്ളതാണെങ്കിൽ മാത്രം ജോലി വിടുക. നിങ്ങളുടെ സൈഡ് പ്രൊജക്റ്റ് ഓർഡർ കിട്ടുന്നുണ്ടോ?',
 cap_en='Quitting your job for a business is a big decision. First, test it as a side project and check for real orders. Only quit once the orders are consistent. Are you getting orders for your side project?',
 cap_mg='Joli viduth business thudangunthottu valiya ekku theerumanamaanu. Aadhyam side project aakki yathartham order-enakku nokku. Orders consistent ayirunnal maram jol vidu. Ningalude side project order kittunundo?')

duo('ivd267', 'marketplace_idea', 'B', 'metro', 'മാർക്കറ്റ്പ്ലേസ് ഐഡിയ.\nആപ്പ് വേണ്ട.\nഒരു ഫേസ്ബുക്ക് പോസ്റ്റ് മതി.', [('A', 'wide', 'കിരണേ, എന്റെ മാർക്കറ്റ്പ്ലേസ് ആപ്പ് ഡെവലപ് ചെയ്യാൻ കാത്തിരിക്കുന്നു.'), ('V', 'V', 'അഞ്ജലീ, ആപ്പ് വേണ്ട. ഒരു ഫേസ്ബുക്ക് പോസ്റ്റ് പോസ്റ്റ് ചെയ്യൂ.'), ('A', 'A', 'പോസ്റ്റിന് റിയാക്ഷൻ വന്നാൽ മാത്രം ആപ്പ് ബിൽഡ് ചെയ്യൂ.'), ('V', 'wide', 'പണം ചെലവാക്കുന്നതിന് മുൻപ് ഡിമാൻഡ് നോക്കൂ.')],
 'പണം ചെലവാക്കേണ്ട.\nഡിമാൻഡ് നോക്കൂ.', topics.CTAS['idea'][1], theme='new',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ആപ്പ് നിർമ്മിക്കാൻ വലിയ തുകയ്ക്ക് മുകളിൽ ചെലവ് വരും. ആദ്യം ഒരു സോഷ്യൽ മീഡിയ പോസ്റ്റിലൂടെ ഡിമാൻഡ് ടെസ്റ്റ് ചെയ്യുക. യഥാർത്ഥ ഡിമാൻഡ് ഉണ്ടെങ്കിൽ മാത്രം ആപ്പ് ബിൽഡ് ചെയ്യുക. നിങ്ങളുടെ ഐഡിയ ഡിമാൻഡ് ഉണ്ടെന്ന് ഉറപ്പാക്കാൻ ഒരു പോസ്റ്റ് ചെയ്തുണ്ടോ?',
 cap_en='Building a marketplace app costs a lot. First, test demand with a simple social media post. Only build the app if there is real demand. Have you posted to check demand for your idea?',
 cap_mg='Marketplace app nirminikkavum valiya thukaykku moolil chelav varum. Aadhyam ekku social media postiloode demand test cheyyu. Yathartham demand undennal maram app build cheyyu. Ningalude idea demand undenu urppaakkaanu ekku post cheythundo?')

duo('ivd268', 'build_first', 'B', 'office', 'ആപ്പ് നിർമ്മിച്ചു.\nഓർഡർ പൂജ്യം.\nഇത് ചെയ്യണം.', [('A', 'wide', 'രാഹുലേ, ഞാൻ ആപ്പ് നിർമ്മിച്ചു, പക്ഷേ ഓർഡർ ഒന്നും ഇല്ല.'), ('V', 'V', 'നേഹ, ആപ്പ് ബിൽഡ് ചെയ്യുന്നതിന് മുൻപ് ഓർഡർ കിട്ടിയില്ലേ?'), ('A', 'A', 'ആപ്പ് ഇല്ലാതെ തന്നെ വാട്സ്ആപ്പിലൂടെ ഓർഡർ എടുക്കൂ.'), ('V', 'wide', 'ഓർഡർ വന്നാൽ മാത്രം ആപ്പ് ബിൽഡ് ചെയ്യൂ.')],
 'ആപ്പ് ഇല്ല.\nഓർഡർ വരെയ്ക്കൂ.', topics.CTAS['idea'][1], theme='crm',
 cap_ml='ആപ്പ് നിർമ്മിക്കുന്നത് വലിയ ഒരു ചെലവാണ്. ആപ്പ് ഇല്ലാതെ തന്നെ വാട്സ്ആപ്പിലൂടെ ഓർഡറുകൾ എടുത്ത് ബിസിനസ് ടെസ്റ്റ് ചെയ്യാം. ഓർഡറുകൾ സ്ഥിരതയുള്ളതാണെങ്കിൽ മാത്രം ആപ്പ് ബിൽഡ് ചെയ്യുക. നിങ്ങളുടെ ബിസിനസ് ഓർഡർ കിട്ടുന്നുണ്ടോ?',
 cap_en='Building an app is a huge cost. You can test the business by taking orders on WhatsApp without an app. Only build the app if orders are consistent. Are you getting orders for your business?',
 cap_mg='App nirminikkavum valiya ekku chelavaanu. App illathe thannu WhatsAppiloode orders eduth business test cheyyam. Orders consistent ayirunnal maram app build cheyyu. Ningalude business order kittundo?')

duo('ivd269', 'occasion_products', 'A', 'rooftop', 'ഓണത്തിന് ഓർഡർ കിട്ടി.\nപിന്നെ ആരുമില്ല.\nഇത് നോക്കൂ.', [('A', 'wide', 'ശ്യാമേ, ഓണത്തിന് ഓർഡർ നിറഞ്ഞു, പക്ഷേ ഇപ്പോൾ ആരും ഇല്ല.'), ('V', 'V', 'ആര്യേ, ഗിഫ്റ്റ് ബിസിനസ്സിൽ റിപ്പീറ്റ് കസ്റ്റമർ ഉണ്ടോ എന്ന് നോക്കിയില്ലേ?'), ('A', 'A', 'ഒരു തവണ വാങ്ങുന്നവർ മാത്രമാണോ, വീണ്ടും വാങ്ങുന്നവർ ഉണ്ടോ?'), ('V', 'wide', 'റിപ്പീറ്റ് കസ്റ്റമർ ഇല്ലെങ്കിൽ ബിസിനസ് തുടരാൻ പാടില്ല.')],
 'റീപീറ്റ് കസ്റ്റമർ ഇല്ലെങ്കിൽ\nതുടരരുത്.', topics.CTAS['idea'][1], theme='faq',
 cap_ml='ഓക്കേഷൻ പ്രോഡക്റ്റുകളിൽ ഓണത്തോടൊപ്പം ഓർഡർ കിട്ടും, പക്ഷേ പിന്നെ ആരും ഇല്ല. റിപ്പീറ്റ് കസ്റ്റമർ ഉണ്ടോ എന്ന് നോക്കുക. റിപ്പീറ്റ് കസ്റ്റമർ ഇല്ലെങ്കിൽ ബിസിനസ് തുടരാൻ പാടില്ല. നിങ്ങളുടെ ബിസിനസിൽ റിപ്പീറ്റ് കസ്റ്റമർ ഉണ്ടോ?',
 cap_en="Occasion products get orders during Onam, but then nobody is there. Check if you have repeat customers. If there are no repeat customers, don't continue the business. Do you have repeat customers in your business?",
 cap_mg='Occasion products Onam-oddham order kittum, paxhe pinne arum illa. Repeat customer undo ennu nokku. Repeat customer illenkil business thudarapadilla. Ningalude business-il repeat customer undo?')

duo('ivd270', 'marketplace_idea', 'B', 'beach', 'സപ്ലയർ കണ്ടെത്താൻ പ്രയാസം.\nകസ്റ്റമർ കൂടുതൽ പ്രയാസമോ?\nഇത് നോക്കൂ.', [('A', 'wide', 'നിഖിലേ, സപ്ലയർ കണ്ടെത്താൻ പ്രയാസമാണ്, കസ്റ്റമർ കൂടുതൽ പ്രയാസമാണോ?'), ('V', 'V', 'ദിവ്യേ, ഏത് വശമാണ് കൂടുതൽ പ്രയാസമെന്ന് സർവേ ചെയ്യൂ.'), ('A', 'A', 'സപ്ലയർ കൂടുതൽ പ്രയാസമാണെങ്കിൽ ആ സപ്ലയറെ ബിൽഡ് ചെയ്യൂ.'), ('V', 'wide', 'കസ്റ്റമർ കൂടുതൽ പ്രയാസമാണെങ്കിൽ മാർക്കറ്റിംഗ് ഫോക്കസ് ചെയ്യൂ.')],
 'ഏത് വശമാണ് പ്രയാസം?\nഅത് ബിൽഡ് ചെയ്യൂ.', topics.CTAS['idea'][1], theme='new',
 cap_ml='മാർക്കറ്റ്പ്ലേസ് ബിസിനസ്സിൽ സപ്ലയറോ കസ്റ്റമറോ കണ്ടെത്താൻ പ്രയാസമുണ്ടാകാം. ഏത് വശമാണ് കൂടുതൽ പ്രയാസമെന്ന് സർവേ ചെയ്യുക. ആ വശം ബിൽഡ് ചെയ്യുക. നിങ്ങളുടെ ബിസിനസിൽ ഏത് വശമാണ് കൂടുതൽ പ്രയാസം?',
 cap_en='In a marketplace business, it can be hard to find suppliers or customers. Survey which side is harder. Build that side. Which side is harder in your business?',
 cap_mg='Marketplace business-il supplier-oo customer-oo kandettanu prayasam unnaakam. Eth vashaman kooduthal prayasam ennu survey cheyyu. A vasham build cheyyu. Ningalude business-il eth vashaman kooduthal prayasam?')

