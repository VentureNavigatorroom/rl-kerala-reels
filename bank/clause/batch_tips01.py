# clause tips 01 (28 Nov night), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_CLAUSE, CTA_REDFLAG = topics.CTA_CLAUSE, topics.CTA_REDFLAG

duo('clt001', 'about_to_sign', 'B', 'metro', 'ഒപ്പിടും മുമ്പ്\n6 റെഡ്\nഫ്ലാഗ്', [('A', 'wide', 'കിരണേ, കരാർ ഒപ്പിടും മുമ്പ് ഏറ്റവും പ്രധാനമായി എന്ത് നോക്കണം?'), ('V', 'V', 'അഞ്ജലീ, വ്യക്തമായ സ്കോപ്പ്, പേയ്മെന്റ് തീയതി, രണ്ട് പക്ഷത്തിനും ടെർമിനേഷൻ.'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'ബാധ്യതയ്ക്ക് പരിധി, IP ആരുടേത്, തർക്കം എവിടെ പരിഹരിക്കും.'), ('A', 'wide', 'അവസാനം ശരിയായ സ്റ്റാമ്പ്.'), ('V', 'wide', 'ആറ് ചോദ്യം, ഒരു ഒപ്പ്.')],
 'ആറ് ചോദ്യം,\nഒരു ഒപ്പ്', CTA_CLAUSE, theme='tip',
 cap_ml='ഒപ്പിടും മുമ്പ് 6 ചോദ്യം: സ്കോപ്പ് വ്യക്തമാണോ, പേയ്മെന്റ് തീയതി ഉണ്ടോ, രണ്ട് പക്ഷത്തിനും ടെർമിനേഷൻ ഉണ്ടോ, ബാധ്യതയ്ക്ക് പരിധി ഉണ്ടോ, IP ആരുടേത്, തർക്കം എവിടെ. പിന്നെ സ്റ്റാമ്പ്. നിങ്ങളുടെ കരാർ എത്ര പാസ്സായി?',
 cap_en='Six questions before you sign: is the scope clear, are there payment dates, can both sides terminate, is liability capped, who owns the IP, and where are disputes settled. Then stamp it. How many does yours pass?',
 cap_mg='Oppidum mumpu 6 chodyam: scope vyakthamaano, payment date undo, randu pakshathinum termination undo, baadhyathaykku paridhi undo, IP aarudethu, tharkkam evide. Pinne stamp. Ningalude karaar ethra paassaayi?')

