# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd085', 'agency_equity', 'A', 'rooftop', 'കോഡ് മുഴുവൻ അവരുടെ\nകയ്യിലാണോ?', [('A', 'wide', 'ശ്യാമേ, ഡെവലപ്പർക്ക് ഷെയർ കൊടുത്തു, പക്ഷെ കോഡ് അവരുടെ ഗിറ്റ്ഹബ്ബിലാണ്.'), ('V', 'V', 'ആര്യേ, ആപ്പും ഡൊമെയ്നും ആരുടെ പേരിലാണ് രജിസ്റ്റർ ചെയ്തിരിക്കുന്നത്?'), ('A', 'A', 'എല്ലാം അവരുടെ പേരിലാണ്, നമുക്ക് അഡ്മിൻ ആക്സസ് പോലും ഇല്ല.'), ('V', 'wide', 'ഐപിയും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ ആയിരിക്കണം.')],
 'ഡിജിറ്റൽ ആസ്തികൾ\nകമ്പനിയുടെ പേരിൽ ആക്കുക', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='ഡെവലപ്പർക്ക് ഷെയർ നൽകുമ്പോൾ ഗിറ്റ്ഹബ് റിപ്പൊസിറ്ററിയും ആപ്പ് സ്റ്റോർ അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ സൂക്ഷിക്കുക. അല്ലാത്തപക്ഷം ഭാവിയിൽ വലിയ പ്രതിസന്ധി ഉണ്ടായേക്കാം.',
 cap_en="Keep code repositories and app store accounts in the company's name, not the developer's, even when giving equity. Protect your digital assets.",
 cap_mg='Developerukku share nalkumbol github repositoryum app store accountukalum companyude peril thanne sookshikkuka.')

duo('swd087', 'tech_cofounder', 'B', 'metro', 'വെസ്റ്റിംഗ് എന്നാൽ\nഎന്താണ്?', [('A', 'wide', 'കിരണേ, പാർട്ണർക്ക് തുടക്കത്തിൽ തന്നെ മുഴുവൻ ഷെയറും നൽകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'അഞ്ജലീ, ചിലപ്പോൾ ഏതാനും മാസങ്ങൾക്കുള്ളിൽ അവർ കമ്പനി വിട്ടുപോയേക്കാം.'), ('A', 'A', 'പോയ ആളുടെ കയ്യിൽ വലിയൊരു ഓഹരി അങ്ങനെ തന്നെ നിലനിൽക്കും.'), ('V', 'wide', 'ഘട്ടം ഘട്ടമായി ഷെയർ നൽകുന്ന വെസ്റ്റിംഗ് രീതിയാണ് ഇതിന് പരിഹാരം.')],
 'കാലാവധി അനുസരിച്ച്\nമാത്രം ഷെയർ നൽകുക', topics.CTAS['sweat'][1], theme='faq',
 cap_ml='തുടക്കത്തിൽ തന്നെ എല്ലാവർക്കും മുഴുവൻ ഷെയറും നൽകിയാൽ കമ്പനി വിട്ടുപോകുന്നവരുടെ കയ്യിൽ ഓഹരി കെട്ടിക്കിടക്കും. വെസ്റ്റിംഗ് വഴി ഇത് ഒഴിവാക്കാം.',
 cap_en='Giving all shares upfront without vesting leads to dead equity if someone leaves early. Use milestone or time-based vesting.',
 cap_mg='Thudakkathil thanne ellavarkkum muzhuvan shareum nalkiyal company vittupokunnavarude kayyil ohari kettikiddum.')
