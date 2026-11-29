# sweat batch 01 (28 Nov night): seed 3D reels. Facts only from topics.FACTS_SWEAT. No prices, no promised results.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_SWEAT, CTA_DEVSHARE = topics.CTA_SWEAT, topics.CTA_DEVSHARE

duo('swd001', 'dev_for_equity', 'A', 'office', 'ആപ്പിന് പകരം\n30% കൊടുത്തു.\nഇൻവെസ്റ്റർ മടിച്ചു', [('A', 'wide', 'രാഹുലേ, ആപ്പ് ഉണ്ടാക്കിയ ഫ്രീലാൻസർക്ക് മുപ്പത് ശതമാനം കൊടുത്തു. ഇപ്പോൾ ഇൻവെസ്റ്റർ മടിക്കുന്നു.'), ('V', 'V', 'നേഹ, ഇപ്പോഴും അയാൾ കമ്പനിയിൽ സജീവമാണോ?'), ('A', 'A', 'ഇല്ല, ആപ്പ് കൊടുത്തിട്ട് പോയി.'), ('V', 'V', 'അതാണ് ഡെഡ് ഇക്വിറ്റി. ഇൻവെസ്റ്റർമാർക്ക് അത് പേടിയാണ്.'), ('A', 'wide', 'ഇക്വിറ്റി ഏറ്റവും ചെലവേറിയ പ്രതിഫലമാകാം. വെസ്റ്റിംഗ് ഇല്ലാതെ ഒരിക്കലും കൊടുക്കരുത്.'), ('V', 'wide', 'ഇന്ന് കൊടുക്കുന്ന ഷെയർ, നാളെ വലിയ നഷ്ടം.')],
 'ഇന്നത്തെ ഷെയർ,\nനാളത്തെ നഷ്ടം', CTA_DEVSHARE, theme='crm',
 cap_ml='പണത്തിന് പകരം ഡെവലപ്പർക്ക് വലിയ ഇക്വിറ്റി കൊടുത്താൽ, അയാൾ പോയ ശേഷം ഡെഡ് ഇക്വിറ്റി ആകും; ഇൻവെസ്റ്റർമാർ മടിക്കും. വെസ്റ്റിംഗ് ഇല്ലാതെ ഇക്വിറ്റി കൊടുക്കരുത്. നിങ്ങൾ ആർക്കെങ്കിലും ഇക്വിറ്റി വാഗ്ദാനം ചെയ്തോ?',
 cap_en="He gave thirty percent to the freelancer who built the app, who then moved on, and now investors hesitate. That's dead equity; equity can be the most expensive way to pay, so never give it without vesting. Have you offered equity to anyone?",
 cap_mg='Panathinu pakaram developer-kku valiya equity koduthaal, ayaal poya shesham dead equity aakum; investors madikkum. Vesting illaathe equity kodukkaruthu. Ningal aarkkenkilum equity vaagdaanam cheytho?')

duo('swd002', 'agency_equity', 'B', 'library', 'ഏജൻസിക്ക്\nസ്വെറ്റ് ഇക്വിറ്റി?\nനിയമം സമ്മതിക്കില്ല', [('A', 'wide', 'അനൂപേ, ഞങ്ങളുടെ ആപ്പ് ഏജൻസിക്ക് സ്വെറ്റ് ഇക്വിറ്റി കൊടുക്കാം എന്ന് കരുതുന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രമാണ്. പുറത്തുള്ള ഏജൻസിക്ക് പറ്റില്ല.'), ('A', 'A', 'പിന്നെ എങ്ങനെ?'), ('V', 'V', 'ശരിയായ വാല്യുവേഷനോടെ ഷെയർ ഇഷ്യൂ, അല്ലെങ്കിൽ കുറച്ച് പണവും ചെറിയ വെസ്റ്റിംഗ് സ്റ്റേക്കും.'), ('A', 'wide', 'ഷെയർ കിട്ടുന്നയാൾക്ക് നികുതിയും വരാം. CA-യോട് ചോദിക്കുക.'), ('V', 'wide', 'പേര് അല്ല, ശരിയായ വഴി.')],
 'പേര് അല്ല,\nശരിയായ വഴി', CTA_SWEAT, theme='faq',
 cap_ml='സെക്ഷൻ 54 പ്രകാരം സ്വെറ്റ് ഇക്വിറ്റി ജീവനക്കാർക്കും ഡയറക്ടർമാർക്കും മാത്രം; രജിസ്റ്റേർഡ് വാല്യുവറും സ്പെഷ്യൽ റെസല്യൂഷനും വേണം. പുറത്തുള്ള ഏജൻസിക്ക് വേറെ വഴി വേണം. നിങ്ങൾ ആർക്കാണ് ഇക്വിറ്റി നൽകാൻ ആലോചിക്കുന്നത്?',
 cap_en="Planning to give 'sweat equity' to your app agency? Under Section 54 it can only go to employees and directors, with a registered valuer and a special resolution. An outside agency needs another route, and the receiver may face tax. Who are you thinking of?",
 cap_mg='Section 54 prakaaram sweat equity jeevanakkaarkkum directors-inum maathram; registered valuer-um special resolution-um venam. Purathulla agency-kku vere vazhi venam. Ningal aarkkaanu equity nalkaan aalochikkunnathu?')

duo('swd003', 'left_halfway', 'A', 'home', 'കോഡ് അവന്റെ\nഗിറ്റ്ഹബ്ബിൽ. ഫോൺ\nഎടുക്കുന്നില്ല', [('A', 'wide', 'അരുണേ, ഇക്വിറ്റിക്ക് ആപ്പ് ഉണ്ടാക്കാമെന്ന് പറഞ്ഞ ഡെവലപ്പർ നാലാം മാസം പോയി. കോഡ് അവന്റെ ഗിറ്റ്ഹബ്ബിലാണ്.'), ('V', 'V', 'സ്നേഹേ, പ്ലേ സ്റ്റോർ അക്കൗണ്ട്?'), ('A', 'A', 'അതും അവന്റെ പേരിൽ.'), ('V', 'V', 'എല്ലാ കോഡും IP-യും കമ്പനിക്ക് എന്ന് ആദ്യ ദിവസം എഴുതണം. അക്കൗണ്ടുകൾ കമ്പനിയുടെ പേരിൽ, നിങ്ങൾ അഡ്മിൻ.'), ('A', 'wide', 'ഷെയർ ഘട്ടം ഘട്ടമായി, പോയാൽ ബാക്കി തിരികെ വാങ്ങാനുള്ള ക്ലോസും.'), ('V', 'wide', 'അക്കൗണ്ട് നിങ്ങളുടേത്, ഷെയർ ഘട്ടം ഘട്ടമായി.')],
 'അക്കൗണ്ട് നിങ്ങളുടേത്,\nഷെയർ ഘട്ടം ഘട്ടമായി', CTA_SWEAT, theme='new',
 cap_ml='ഇക്വിറ്റിക്ക് ജോലി ചെയ്യുന്ന ഡെവലപ്പറുമായി ആദ്യ ദിവസം തന്നെ: IP കമ്പനിക്ക്, ഗിറ്റ്ഹബ്, ഡൊമെയ്ൻ, പ്ലേ സ്റ്റോർ കമ്പനിയുടെ പേരിൽ, ഘട്ടം ഘട്ടമായി വെസ്റ്റിംഗ്, പോയാൽ ബാക്കി ഷെയർ തിരികെ. നിങ്ങളുടെ കോഡ് ആരുടെ അക്കൗണ്ടിലാണ്?',
 cap_en="The developer working for equity left in month four, with the code on his personal GitHub and the Play Store account in his name. From day one: IP assigned to the company, accounts in the company's name with you as admin, vesting, and buy-back of unvested shares. Whose account is your code in?",
 cap_mg='Equity-kku joli cheyyunna developer-umaayi aadya divasam thanne: IP company-kku, GitHub, domain, Play Store company-yude peril, ghattam ghattamaayi vesting, poyaal baakki share thirike. Ningalude code aarude account-ilaanu?')

