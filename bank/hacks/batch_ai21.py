# hacks: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('hkt083', 'student_founder', 'B', 'rooftop', 'കയ്യിൽ ആവശ്യത്തിന് ക്യാഷ് ബഫർ ഉണ്ടോ?', [('A', 'wide', 'ശ്യാമേ, തുടക്കത്തിൽ പണം തീർന്നുപോകുന്നത് സാധാരണമാണ്.'), ('V', 'V', 'ആര്യേ, ഇത് എങ്ങനെ ഒഴിവാക്കാൻ കഴിയും?'), ('A', 'A', 'പഠനങ്ങൾ പറയുന്നത് ചെറിയ ബിസിനസുകൾക്ക് ബഫർ കുറവാണ്.'), ('V', 'wide', 'ഓരോ ആഴ്ചയും ക്യാഷ് ഫ്ലോ നിരീക്ഷിക്കുക.')],
 'ക്യാഷ് ബഫർ സൂക്ഷിക്കുക\nബിസിനസ് വളർത്തുക', topics.CTAS['hacks'][0], theme='tip',
 cap_ml='ചെറിയ ബിസിനസുകൾ ക്യാഷ് ബഫർ കരുതേണ്ടത് അത്യാവശ്യമാണ്. ജെപി മോർഗൻ പഠനം ഇത് ചൂണ്ടിക്കാണിക്കുന്നു. ടിപ്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Small businesses need a cash buffer. JPMorgan Chase Institute study shows median small businesses hold limited cash. Comment TIPS.',
 cap_mg='Small businesses cash buffer karuthendathu athyavashyamanu. JPMorgan Chase study ithu soodikkannikkunnu. TIPS ennu comment cheyyoo.')

duo('hkd085', 'returnee', 'A', 'metro', 'എൻക്വയറി വരുമ്പോൾ മറുപടി നൽകാൻ\nവൈകാറുണ്ടോ?', [('A', 'wide', 'കിരണേ, മെസ്സേജുകൾ വന്ന് കിടക്കുന്നത് പലരും ശ്രദ്ധിക്കാറില്ല.'), ('V', 'V', 'അഞ്ജലീ, അതുകൊണ്ട് എന്ത് നഷ്ടമാണ് വരുന്നത്?'), ('A', 'A', 'ഹാർവാർഡ് ബിസിനസ് റിവ്യൂ പഠനം ഇക്കാര്യം വ്യക്തമാക്കുന്നു.'), ('V', 'wide', 'പെട്ടെന്ന് മറുപടി നൽകിയാൽ വിജയം ഇരട്ടിക്കും.')],
 'പെട്ടെന്ന് മറുപടി നൽകുക\nഅവസരങ്ങൾ നേടുക', topics.CTAS['hacks'][0], theme='faq',
 cap_ml='എൻക്വയറിക്ക് ഉടൻ മറുപടി നൽകുന്നത് കസ്റ്റമർമാരെ കിട്ടാനുള്ള സാധ്യത കൂട്ടും. ഹാർവാർഡ് പഠനം ഇത് പറയുന്നു. ടിപ്സ് എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Responding to enquiries quickly increases lead qualification chances as per Harvard Business Review study. Comment TIPS.',
 cap_mg='Enquirykku udan marupadi nalkunnathu lead qualification sadhyatha koottum. Harvard study ithu parayunnu. TIPS ennu comment cheyyoo.')
