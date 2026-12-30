# acc: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('act209', 'small_trader_acc', 'B', 'library', '3 കാര്യം: ബിസിനസ് അക്കൗണ്ടിൽ\nബില്ലുകൾ സൂക്ഷിക്കുമ്പോൾ', [('A', 'wide', 'അനൂപേ, കടയിലെ ചെറിയ ബില്ലുകൾ പോലും പിന്നീട് ചോദിച്ചാൽ കിട്ടാറില്ലേ?'), ('V', 'V', 'ഗ്രീഷ്മേ, എല്ലാ വരവും ചെലവും കൃത്യമായി കണക്കിൽ പെടുത്തണം.'), ('A', 'A', 'ഓരോ രസീതും കൃത്യമായി അക്കൗണ്ട് ബുക്കിൽ രേഖപ്പെടുത്തുക.'), ('V', 'wide', 'കൃത്യമായ സൂക്ഷ്മതയാണ് അക്കൗണ്ടിംഗിന്റെ അടിത്തറ.')],
 'എല്ലാ ബില്ലുകളും\nകണക്കിൽ വേണം', topics.CTAS['acc'][0], theme='tip',
 cap_ml='ബിസിനസ് അക്കൗണ്ടുകൾ സൂക്ഷിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട പ്രധാനപ്പെട്ട കാര്യങ്ങൾ എന്തൊക്കെയാണെന്ന് നോക്കാം.',
 cap_en="Let's check the important things to keep in mind while maintaining business accounts.",
 cap_mg='Business accounts suthikkumbol sradhikkenda karyangal enthenkilum anennu nokkam.')

duo('acd210', 'freelancer_itr', 'A', 'rooftop', 'ITR വൈകിയാൽ ചുമത്തുന്ന\nപിഴ എത്രയാണ്?', [('A', 'wide', 'ശ്യാമേ, വരുമാന കണക്കുകൾ വൈകി സമർപ്പിച്ചാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ആര്യേ, വൈകിയാൽ പിന്നെ പിഴ അടക്കേണ്ടി വരുമോ?'), ('A', 'A', 'വരുമാന പരിധിക്ക് അനുസരിച്ച് ആയിരം മുതൽ പിഴ വരാം.'), ('V', 'wide', 'കൃത്യസമയത്ത് റിട്ടേൺ നൽകി പിഴ ഒഴിവാക്കുക.')],
 'വൈകിയാൽ പിഴ\nനൽകേണ്ടി വരും', topics.CTAS['acc'][0], theme='faq',
 cap_ml='ഐടിആർ ഫയലിംഗ് വൈകിയാൽ എന്ത് സംഭവിക്കുമെന്ന് അറിയാമോ? ഈ വിവരങ്ങൾ ശ്രദ്ധിക്കൂ.',
 cap_en='Do you know what happens if ITR filing is delayed? Check out these details.',
 cap_mg='ITR filing vaikiyal enthu sambavikkumennu ariyamo? Ee vivarangal sradhicchu nokku.')

duo('acd214', 'nil_filer', 'B', 'beach', 'GST റിട്ടേൺ വൈകിയാൽ\nഅക്കൗണ്ട് പൂട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, റിട്ടേൺ മാസങ്ങളോളം വൈകിയാൽ എന്ത് സംഭവിക്കും?'), ('V', 'V', 'ദിവ്യേ, പോർട്ടൽ ബ്ലോക്ക് ആകാൻ സാധ്യതയുണ്ടോ?'), ('A', 'A', 'വർഷങ്ങളോളം റിട്ടേൺ വൈകിയാൽ പോർട്ടൽ നടപടികൾ തടയും.'), ('V', 'wide', 'കൃത്യസമയത്ത് റിട്ടേൺ നൽകി അത്തരം ബുദ്ധിമുട്ടുകൾ ഒഴിവാക്കൂ.')],
 'റിട്ടേൺ വൈകിയാൽ\nപോർട്ടൽ ബ്ലോക്ക് ആകും', topics.CTAS['acc'][1], theme='crm',
 cap_ml='ഈ വീഡിയോ കൂട്ടുകാരന് അയച്ചു കൊടുക്കൂ, പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് ഇത് ഉപകാരപ്പെടും.',
 cap_en='Send this video to your friend who is starting a new business, it will be helpful for them.',
 cap_mg='Ee video koottukaranu ayachu kodukku, puthiya business thudangunna suhruthukalkku ithu upakarappadum.')

