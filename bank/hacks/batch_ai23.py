# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkd092', 'idea_stage', 'A', 'rooftop', 'ഹോം ബേക്കർ സ്റ്റോക്ക് വാങ്ങും മുൻപ്\nആളുകളോട് ചോദിച്ചോ?', [('A', 'wide', 'ശ്യാമേ, ആളുകളോട് ചോദിക്കാതെ സ്റ്റോക്ക് വാങ്ങിയാൽ?'), ('V', 'V', 'ആര്യേ, എന്താ പ്രശ്നം, ആളുകൾ വാങ്ങില്ലേ?'), ('A', 'A', 'CB ഇൻസൈറ്റ്സ് പഠനം പറയുന്നത് കാണുക.'), ('V', 'wide', 'മാർക്കറ്റിൽ ആവശ്യക്കാർ ഇല്ലെന്നതാണ് പരാജയം.')],
 'വിപണി അറിയൂ\nതുടക്കം പിഴയ്ക്കില്ല', topics.CTAS['hacks'][0], theme='new',
 cap_ml='ബിസിനസ് തുടങ്ങും മുൻപ് വിപണി മനസ്സിലാക്കുക. സി ബി ഇൻസൈറ്റ്സ് പഠനം പറയുന്നത് ശ്രദ്ധിക്കൂ. നിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്?',
 cap_en='Talk to customers before stocking up. What do you think?',
 cap_mg='Business thudangum munp market ariyuka. CB Insights study nokku.')

duo('hkd093', 'freelancer', 'B', 'home', 'ബിസിനസ് പണവും പേഴ്സണൽ പണവും\nഒരേ അക്കൗണ്ടിലാണോ?', [('A', 'wide', 'അരുണേ, എല്ലാം ഒരു അക്കൗണ്ടിലൂടെയാണ് നടക്കുന്നത്.'), ('V', 'V', 'സ്നേഹേ, ഇത് പിന്നീട് പ്രശ്നമാകുമോ?'), ('A', 'A', 'വ്യത്യസ്ത അക്കൗണ്ട് വേണമെന്ന് വിദഗ്ധർ പറയുന്നു.'), ('V', 'wide', 'ടാക്സ് സമയത്ത് കണക്കുകൾ വ്യക്തമായിരിക്കും.')],
 'രണ്ട് അക്കൗണ്ട്\nകണക്കുകൾ ക്ലിയർ', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='ബിസിനസ് അക്കൗണ്ടും വ്യക്തിഗത അക്കൗണ്ടും വെവ്വേറെ സൂക്ഷിക്കുക. ടാക്സ് ഫയലിംഗിന് ഇത് സഹായിക്കും. കമന്റ് ചെയ്യൂ.',
 cap_en='Keep a separate business bank account. Comments below!',
 cap_mg='Business accountum personal accountum separate aakkuka. Comment your doubts.')

duo('hkd095', 'women_founder', 'B', 'home', 'പഴയ കസ്റ്റമേഴ്സിനെ നിലനിർത്താൻ\nശ്രദ്ധിക്കാറുണ്ടോ?', [('A', 'wide', 'അരുണേ, പുതിയ കസ്റ്റമേഴ്സിനെയാണ് ഞാൻ നോക്കാറുള്ളത്.'), ('V', 'V', 'സ്നേഹേ, പഴയവരെ നോക്കിയില്ലെങ്കിൽ എന്ത് സംഭവിക്കും?'), ('A', 'A', 'െയിൻ ആൻഡ് കമ്പനി പഠനം പറയുന്നത് കാണുക.'), ('V', 'wide', 'കസ്റ്റമർ നിലനിർത്തിയാൽ ലാഭം വർദ്ധിക്കും.')],
 'കസ്റ്റമർ ബന്ധം\nലാഭം തരും', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='കസ്റ്റമർ റിട്ടൻഷൻ ബിസിനസ് ലാഭം കൂട്ടാൻ സഹായിക്കും. ബെയ്ൻ ആൻഡ് കമ്പനി പഠനം ഇത് വ്യക്തമാക്കുന്നു. സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Increase customer retention to boost profits. What are your thoughts?',
 cap_mg='Customer retention mukhyamanu. Comment your thoughts.')
