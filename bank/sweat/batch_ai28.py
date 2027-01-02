# sweat: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('swd174', 'agency_equity', 'A', 'rooftop', 'പ്രൊജക്റ്റ് തുകയ്ക്ക് പകരം ഷെയർ\nചോദിക്കുന്നു', [('A', 'wide', 'ശ്യാമേ, പണത്തിന് പകരം കമ്പനിയുടെ ഷെയർ നൽകാമോ എന്ന് ഏജൻസി ചോദിച്ചപ്പോൾ.'), ('V', 'V', 'ആര്യേ, ഇങ്ങനെ നൽകുന്നത് സുരക്ഷിതമാണോ?'), ('A', 'A', 'പുറത്തുനിന്നുള്ള ഏജൻസികൾക്ക് സ്വെറ്റ് ഇക്വിറ്റി നൽകാൻ നിയമമില്ല.'), ('V', 'wide', 'വ്യക്തമായ കരാറുകൾ ഇല്ലാതെ ഷെയർ നൽകരുത്.')],
 'ഏജൻസിക്ക് ഷെയർ നൽകും മുൻപ്\nനിയമങ്ങൾ പരിശോധിക്കുക', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='പുറത്തുനിന്നുള്ള ഏജൻസികൾക്ക് ഷെയർ നൽകുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? ഈ വിഷയം നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='Send this to a friend who is dealing with agencies and equity.',
 cap_mg='ഈ വിഷയം ബിസിനസ് ചെയ്യുന്ന നിങ്ങളുടെ സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.')

duo('swd176', 'left_halfway', 'A', 'metro', 'പാതിവഴിയിൽ പോയ പാർട്ണർ', [('A', 'wide', 'കിരണേ, കമ്പനി തുടങ്ങി കുറച്ചു മാസങ്ങൾക്കകം പാർട്ണർ പണി നിർത്തി പോയി.'), ('V', 'V', 'അഞ്ജലീ, അയാൾക്ക് നൽകിയ ഷെയർ തിരികെ കിട്ടുമോ?'), ('A', 'A', 'വെസ്റ്റിംഗ് നിബന്ധനകൾ ഇല്ലാതിരുന്നതിനാൽ ഷെയർ മുഴുവൻ അയാളുടെ കൈയിലാണ്.'), ('V', 'wide', 'തുടക്കത്തിൽ തന്നെ നിയമങ്ങൾ കൃത്യമാക്കണം.')],
 'വെസ്റ്റിംഗ് ഇല്ലാതെയുള്ള ഷെയർ\nകമ്പനിയെ തകർക്കാം', topics.CTAS['sweat'][1], theme='crm',
 cap_ml='പാർട്ണർമാർ പാതിവഴിയിൽ ഇറങ്ങിപ്പോയാൽ കമ്പനിക്ക് എന്ത് സംഭവിക്കും? നിയമപരമായ മുൻകരുതലുകൾ എടുക്കുക.',
 cap_en='What happens when a co-founder leaves early without vesting terms.',
 cap_mg='Partner പാതിവഴിയിൽ പോയാൽ ഉണ്ടാകുന്ന പ്രശ്നങ്ങൾ.')

duo('swd177', 'dev_for_equity', 'B', 'gym', 'കോഡ് അവന്റെ ഗിറ്റ്ഹബ്ബിൽ', [('A', 'wide', 'ജസ്റ്റിനേ, ആപ്പിന്റെ കോഡും അക്കൗണ്ടുകളും ഡെവലപ്പറുടെ പേരിൽ ആണോ?'), ('V', 'V', 'റിയാ, ഇത് വലിയൊരു റിസ്ക് അല്ലേ?'), ('A', 'A', 'എല്ലാ ഐപിയും അക്കൗണ്ടുകളും കമ്പനിയുടെ പേരിൽ തന്നെ ആയിരിക്കണം.'), ('V', 'wide', 'ഇല്ലെങ്കിൽ പിന്നീട് വലിയ തിരിച്ചടി നേരിടേണ്ടി വരും.')],
 'ഡിജിറ്റൽ ആസ്തികൾ എപ്പോഴും\nകമ്പനിയുടെ പേരിൽ രജിസ്റ്റർ\nചെയ്യുക', topics.CTAS['sweat'][0], theme='faq',
 cap_ml='ആപ്പ് കോഡും ഡെവലപ്പറും തമ്മിലുള്ള ബന്ധവും കമ്പനിയുടെ സുരക്ഷിതത്വവും.',
 cap_en="Why company digital assets must remain in the company's name.",
 cap_mg='App code-ഉം accounts-ഉം company-യുടെ പേരിൽ ആയിരിക്കണം.')

duo('swd178', 'tech_cofounder', 'A', 'home', 'ഫുൾടൈം അല്ലാത്ത കോ-ഫൗണ്ടർ', [('A', 'wide', 'അരുണേ, മുഴുവൻ സമയവും ജോലി ചെയ്യാത്ത ഒരാൾക്ക് കോ-ഫൗണ്ടർ പദവി നൽകலாமா?'), ('V', 'V', 'സ്നേഹേ, ഇത് മറ്റുള്ളവരെ ബാധിക്കില്ലേ?'), ('A', 'A', 'പ്രവർത്തിക്കാത്ത ആളുകൾക്ക് വലിയ ഓഹരി നൽകുന്നത് ഒഴിവാക്കണം.'), ('V', 'wide', 'കൃത്യമായ സംഭാവന ഉറപ്പാക്കുക.')],
 'സജീവമല്ലാത്ത പങ്കാളികൾക്ക്\nകൂടുതൽ ഓഹരി നൽകരുത്', topics.CTAS['sweat'][1], theme='new',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സിൽ ഫുൾടൈം അല്ലാത്ത പങ്കാളികളെ ഉൾപ്പെടുത്തുമ്പോൾ ശ്രദ്ധിക്കേണ്ടത്.',
 cap_en='Things to consider before giving shares to part-time partners.',
 cap_mg='Full-time അല്ലാത്ത partners-ന് shares കൊടുക്കുമ്പോൾ.')
