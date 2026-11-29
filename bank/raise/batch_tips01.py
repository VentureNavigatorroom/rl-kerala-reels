# raise tips 01 (28 Nov night), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PRESEED, CTA_RAISE = topics.CTA_PRESEED, topics.CTA_RAISE

duo('rzt001', 'marketplace_raise', 'B', 'metro', 'മാർക്കറ്റ് സൈസ്:\nവലിയ നമ്പർ\nമാത്രം പോരാ', [('A', 'wide', 'കിരണേ, ഡെക്കിൽ ഇൻഡസ്ട്രി വളരെ വലുതാണെന്നും ഒരു ശതമാനം കിട്ടിയാൽ മതിയെന്നും എഴുതി.'), ('V', 'V', 'അഞ്ജലീ, ഇൻവെസ്റ്റർമാർ അത് ഒരുപാട് കേട്ടിട്ടുണ്ട്.'), ('A', 'A', 'പിന്നെ എന്ത് കാണിക്കണം?'), ('V', 'V', 'ആദ്യ ഘട്ടത്തിൽ എത്താൻ പറ്റുന്ന യഥാർത്ഥ കസ്റ്റമർമാരുടെ എണ്ണം. താഴെ നിന്ന് മുകളിലേക്കുള്ള കണക്ക്.'), ('A', 'wide', 'പ്രശസ്ത ആപ്പുമായി താരതമ്യം ചെയ്താൽ, നിങ്ങൾ എന്തിൽ വ്യത്യസ്തം എന്നും പറയുക.'), ('V', 'wide', 'താഴെ നിന്ന് കണക്ക്.')],
 'താഴെ നിന്ന്\nകണക്ക്', CTA_PRESEED, theme='tip',
 cap_ml='മാർക്കറ്റ് സൈസിൽ വലിയ ഇൻഡസ്ട്രി നമ്പറും ഒരു ശതമാനം കിട്ടിയാൽ മതി എന്നതും മാത്രം പോരാ. ആദ്യ ഘട്ടത്തിൽ എത്താൻ പറ്റുന്ന യഥാർത്ഥ കസ്റ്റമർമാരെ എണ്ണി താഴെ നിന്ന് കണക്കാക്കൂ. നിങ്ങളുടെ ആദ്യ മാർക്കറ്റ് എത്ര വലുതാണ്?',
 cap_en="'Huge industry, we only need 1%' isn't enough. Count the real customers you can reach in your first phase and build the market size from the bottom up; if you compare yourself to a famous app, say what's different. How big is your first market?",
 cap_mg='Market size-il valiya industry number-um oru shathamaanam kittiyaal mathi ennathum maathram poraa. Aadya ghattathil ethaan pattunna real customers-ine enni thaazhe ninnu kanakkaakku. Ningalude aadya market ethra valuthaanu?')

