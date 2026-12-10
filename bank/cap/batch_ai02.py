# cap: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ctd117', 'founder_split', 'B', 'home', 'ഓരോ റൗണ്ടിലും ഷെയർ ശതമാനം കുറയുന്നുവോ?', [('A', 'wide', 'അരുണേ, പുതിയ നിക്ഷേപകർ വരുമ്പോൾ ഷെയർ ശതമാനം കുറയുന്നു.'), ('V', 'V', 'സ്നേഹേ, അത് ഡൈലൂഷൻ എന്ന് അറിയാമോ?'), ('A', 'A', 'ഓരോ ഓഹരിയിറക്കത്തിലും നിലവിലെ ഉടമകളുടെ പങ്ക് കുറയും.'), ('V', 'wide', 'ഇത് മുൻകൂട്ടി കണക്കുകൂട്ടി മുന്നോട്ട് പോവുക.')],
 'ഡൈലൂഷൻ അറിയുക\nകണക്കുകൾ സൂക്ഷിക്കുക', topics.CTAS['cap'][0], theme='faq',
 cap_ml='പുതിയ നിക്ഷേപകർ വരുമ്പോൾ നിലവിലുള്ള ഉടമകളുടെ ഓഹരി ശതമാനം കുറയുന്നതാണ് ഡൈലൂഷൻ. ഇത് തിരിച്ചറിയുക. നിങ്ങൾ ഇത് കണക്കാക്കിയിട്ടുണ്ടോ?',
 cap_en='Dilution happens when existing holders percentage reduces as new investors join. Recognize this. Have you calculated this?',
 cap_mg='Puthiya investors varumbol existing holders percentage kurayunnathanu dilution. Ithu manassilakkuka. Ningal ithu calculate cheythitundo?')

desk('ctk001', 'pre_round', 'A', 'കണക്ക് തെറ്റിയാൽ\nകമ്പനി പൂട്ടേണ്ടി വരുമോ?', [('W', 'wide', 'സത്യം പറ, സിദ്ദിഖ് തന്ന കണക്ക് കമ്പനി പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:shock', 'ഇല്ല. പക്ഷേ ആ ക്യാപ് ടേബിൾ രേഖകളുമായി ഒത്തു നോക്കണം.'), ('W', 'close', 'എക്സൽ ഷീറ്റിൽ ഉള്ളത് തന്നെ അല്ലേ കയ്യിലെ കണക്ക്?'), ('K', 'panel:docs', 'അവൻ രജിസ്റ്റർ ഓഫ് മെമ്പേഴ്സും ഷെയർ സർട്ടിഫിക്കറ്റും വെച്ചു.'), ('K', 'panel:calendar', 'ആർ ഒ സി ഫയലിംഗും കൃത്യമായി നോക്കി വെച്ചു.'), ('W', 'think:search', 'ഓരോ പുതിയ റൗണ്ടിലും ആകെ ശതമാനം കുറയുമോ?'), ('K', 'panel:scale', 'ഓരോ പുതിയ നിക്ഷേപവും നിലവിലുള്ളവരുടെ ശതമാനം കുറയ്ക്കും.'), ('K', 'panel:tick', 'ഇൻവെസ്റ്റർ പരിശോധനയിൽ ഇത് കൃത്യമായി നോക്കും.'), ('W', 'gag:shake', 'അയ്യോ, അതെങ്ങനെ ശരിയാക്കും!'), ('K', 'react:laugh', 'വിഷമിക്കേണ്ട, രേഖകൾ കൃത്യമാക്കിയാൽ മതി.')],
 'രേഖകൾ എല്ലാം\nകൃത്യമായി സൂക്ഷിക്കൂ', topics.CTAS['cap'][1], example='സിദ്ദിഖ്', theme='new', opener='docs',
 cap_ml='കമ്പനി ഷെയർ വിവരങ്ങളും ക്യാപ് ടേബിളും എങ്ങനെ സൂക്ഷിക്കണം എന്ന് നോക്കാം. രേഖകൾ തമ്മിൽ തെറ്റുകൾ വരാതിരിക്കാൻ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? വിശദമായി അറിയാം.',
 cap_en='Learn how to manage company share records and cap tables properly. Avoid mismatched documents during due diligence.',
 cap_mg='ക്യാപ് ടേബിൾ രേഖകൾ ശരിയായി സൂക്ഷിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം.')

desk('ctk002', 'share_transfer', 'A', 'സത്യം പറ,\nപണി തരുമോ?', [('W', 'wide', 'സത്യം പറ, ഇൻവെസ്റ്റർമാർ വന്നാൽ എന്റെ ബിസിനസ് ഞാൻ പൂട്ടേണ്ടി വരുമോ?'), ('K', 'react:mouth', 'ഇല്ല. പക്ഷേ ക്യാപ് ടേബിളും കമ്പനി രേഖകളും ഒരേപോലെ കൃത്യമായിരിക്കണം.'), ('W', 'close', 'പഴയ സഹായികൾക്ക് വാഗ്ദാനം ചെയ്ത ഷെയറുകൾ എങ്ങനെ മാറ്റും?'), ('K', 'panel:docs', 'നൗഫൽ നൽകിയ എല്ലാ വാഗ്ദാനങ്ങളും കൃത്യമായി എഴുതി അപ്രൂവ് ചെയ്തു.'), ('K', 'panel:office', 'ഓരോ ഷെയർ നൽകിയപ്പോഴും കൃത്യമായി ROC ഫയലിംഗുകൾ പൂർത്തിയാക്കി.'), ('W', 'think:laptop', 'ഡ്യൂ ഡിലിജൻസ് സമയത്ത് ഇൻവെസ്റ്റർമാർ ഇത് പരിശോധിക്കുമോ?'), ('K', 'panel:shield', 'അതെ, ചെറിയ കമ്പനികൾ ഒഴികെയുള്ളവ ഡീമാറ്റ് നിയമങ്ങൾ പാലിക്കണം.'), ('K', 'panel:tick', 'പുതിയ ഷെയർ നൽകും മുൻപ് പ്രൊമോട്ടർ ഓഹരികൾ ഡീമാറ്റ് ചെയ്യണം.'), ('W', 'gag:papers', 'രേഖകളിലെ വ്യത്യാസം ഇത്ര വലിയ റെഡ് ഫ്ലാഗ് ആകുമെന്ന് കരുതിയില്ല!'), ('K', 'wide', 'കൃത്യമായ രേഖകൾ സൂക്ഷിക്കുന്നത് നിന്റെ ബിസിനസ് സുരക്ഷിതമാക്കും.')],
 'രേഖകൾ\nശരിയായി സൂക്ഷിക്കൂ.', topics.CTAS['cap'][1], example='നൗഫൽ', theme='new', opener='notice',
 cap_ml='ഷെയർ കൈമാറ്റങ്ങളും ഡീമാറ്റ് നിയമങ്ങളും എങ്ങനെ പാലിക്കണം എന്ന് നോക്കാം. കമ്പനി രേഖകളിൽ എന്തൊക്കെ ശ്രദ്ധിക്കണം? വിശദമായി അറിയാം.',
 cap_en='Understand share transfers and demat rules for private companies. Keep all filings updated.',
 cap_mg='ഷെയർ കൈമാറ്റങ്ങളും ഡീമാറ്റ് നിയമങ്ങളും പരിശോധിക്കുന്നത് എങ്ങനെയെന്ന് നോക്കാം.')

