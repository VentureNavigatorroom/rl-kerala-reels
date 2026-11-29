# sweat tips 01 (28 Nov night), theme="tip".
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_SWEAT, CTA_DEVSHARE = topics.CTA_SWEAT, topics.CTA_DEVSHARE

duo('swt001', 'tech_cofounder', 'B', 'metro', 'ഇക്വിറ്റി\nകൊടുക്കും മുമ്പ്\n5 ചെക്ക്', [('A', 'wide', 'കിരണേ, ഡെവലപ്പർക്ക് ഇക്വിറ്റി കൊടുക്കും മുമ്പ് എന്ത് നോക്കണം?'), ('V', 'V', 'അഞ്ജലീ, ആദ്യം: അയാൾ ശരിക്കും കോ-ഫൗണ്ടറാണോ, അതോ പണത്തിന് പകരം ഷെയർ വാങ്ങുന്ന വെണ്ടറോ?'), ('A', 'A', 'പിന്നെ?'), ('V', 'V', 'വെസ്റ്റിംഗ്, IP കമ്പനിക്ക്, അക്കൗണ്ടുകൾ കമ്പനിയുടെ പേരിൽ, ബൈ-ബാക്ക് ക്ലോസ്.'), ('A', 'wide', 'ശരിയായ നിയമ വഴിയും നികുതിയും CA-യോട് ചോദിക്കുക.'), ('V', 'wide', 'അഞ്ച് ചെക്ക്, ഒരു സുരക്ഷിത ക്യാപ് ടേബിൾ.')],
 'അഞ്ച് ചെക്ക്,\nസുരക്ഷിത ക്യാപ് ടേബിൾ', CTA_SWEAT, theme='tip',
 cap_ml='ഇക്വിറ്റി കൊടുക്കും മുമ്പ് 5 ചെക്ക്: കോ-ഫൗണ്ടറോ വെണ്ടറോ, വെസ്റ്റിംഗ്, IP കമ്പനിക്ക്, അക്കൗണ്ടുകൾ കമ്പനിയുടെ പേരിൽ, ബൈ-ബാക്ക് ക്ലോസ്. പിന്നെ നിയമ വഴിയും നികുതിയും. നിങ്ങൾ ഏതൊക്കെ ചെയ്തു?',
 cap_en="Five checks before giving equity for work: co-founder or vendor, vesting, IP assigned to the company, accounts in the company's name, and a buy-back clause. Then the legal route and tax. Which have you done?",
 cap_mg='Equity kodukkum mumpu 5 check: co-founder-o vendor-o, vesting, IP company-kku, accounts company-yude peril, buy-back clause. Pinne niyama vazhiyum tax-um. Ningal ethokke cheythu?')

