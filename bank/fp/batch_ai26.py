# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd120', 'investor_pitch', 'B', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ചു:\nആദ്യ വർഷത്തെ കണക്ക്\nഎവിടെ?', [('A', 'wide', 'രാഹുലേ, ആദ്യ വർഷം മൂന്ന് വർഷത്തെ കണക്ക് ചോദിച്ചു.'), ('V', 'V', 'നേഹ, പ്രൊജക്ഷൻ അല്ലേ അത്?'), ('A', 'A', 'ആദ്യ വർഷം മാസം തോറും കണക്കുകൾ വേണം.'), ('V', 'wide', 'ട്രെൻഡിന് അനുസരിച്ച് കണക്കുകൾ തയ്യാറാക്കുക.')],
 'കൃത്യമായ കണക്കുകൾ\nവിശ്വാസം തരും', topics.CTAS['fp'][0], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ അവതരിപ്പിക്കുമ്പോൾ കണക്കുകൾ എങ്ങനെ തയ്യാറാക്കണം എന്ന് നോക്കാം. ആദ്യ വർഷം മാസം തോറുമുള്ള കണക്കുകൾ വളരെ പ്രധാനമാണ്. ഈ വിവരങ്ങൾ ഉപകാരപ്പെടുമെന്ന് കരുതുന്നു.',
 cap_en='Understand how to present financial projections to investors with month-wise details for the first year. Hope this helps you plan better.',
 cap_mg='Investorsinu munnil avatharippikkumbol kanakkukal engane thayyaaraakkanam ennu nokkaam. Aadhya varsham maasam thorulla kanakkukal valare pradhaanam aanu.')

duo('fpt123', 'early_revenue', 'B', 'classroom', '3 കാര്യം:\nവരുമാനവും ചെലവും\nകണക്കാക്കാൻ', [('A', 'wide', 'ആദർശേ, വരുമാനവും ചെലവും എങ്ങനെ കൃത്യമായി കണക്കാക്കാം?'), ('V', 'V', 'നിമ്മീ, ഉപഭോക്താക്കളുടെ എണ്ണവും വിലയും നോക്കണം.'), ('A', 'A', 'ശമ്പളവും മറ്റ് ചെലവുകളും ഉൾപ്പെടുത്തുക.'), ('V', 'wide', 'കൃത്യമായ കണക്കുകൾ ബിസിനസിന് കരുത്താണ്.')],
 'കണക്കുകൾ കൃത്യമായാൽ\nവളർച്ച എളുപ്പമാകും', topics.CTAS['fp'][1], theme='tip',
 cap_ml='ബിസിനസിലെ വരുമാനവും ചെലവുകളും എങ്ങനെ കൃത്യമായി കണക്കാക്കാം എന്ന് ഈ ടിപ്പിലൂടെ മനസ്സിലാക്കാം. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Learn how to calculate revenue and expenses accurately for your business with this tip. Share this information with others.',
 cap_mg='Businessile varumaanavum chelavukalum engane krithyamaayi kanakkaam ennu ee tipiloode manassilaakkaam. Ee vivaram mattullavarilekku ethikkoo.')

duo('fpd126', 'bank_loan', 'B', 'office', 'മാസം തോറുമുള്ള\nകണക്കുകൾ\nബാങ്കിന് വേണം', [('A', 'wide', 'രാഹുലേ, ലോണിനായി അപേക്ഷിച്ചപ്പോൾ ആദ്യ വർഷത്തെ മാസം തോറുമുള്ള കണക്ക് ചോദിച്ചു.'), ('V', 'V', 'നേഹ, എല്ലാ മാസത്തെയും കണക്ക് നൽകണോ?'), ('A', 'A', 'ആദ്യ വർഷം ഓരോ മാസത്തെയും വരവും ചെലവും കാണിക്കണം.'), ('V', 'wide', 'പ്രോഫിറ്റ് ആൻഡ് ലോസ് സ്റ്റേറ്റ്മെന്റ് തയ്യാറാക്കണം.')],
 'മാസക്കണക്കുകൾ\nലോണിന് ആവശ്യം', topics.CTAS['fp'][0], theme='new',
 cap_ml='ബാങ്ക് ലോണുകൾക്കായി അപേക്ഷിക്കുമ്പോൾ ആദ്യ വർഷത്തെ മാസം തോറുമുള്ള കണക്കുകൾ എങ്ങനെ നൽകണം എന്ന് അറിയാൻ ഈ വിവരങ്ങൾ പങ്കുവെക്കൂ.',
 cap_en='Share this information to know how to provide month-wise financials for the first year when applying for bank loans.',
 cap_mg='Bank loanukaakkaayi abeshikkumbol aadhya varshathe maasam thorulla kanakkukal engane nalkanam ennu ariyaan ee vivarangal pankuvekkoo.')

desk('fpk003', 'investor_pitch', 'A', 'ഇൻവെസ്റ്റർ ചോദിച്ചു,\nആദ്യ വർഷം ഇത്രയും നഷ്ടമോ?', [('W', 'wide', 'ആഷിക്, ഇൻവെസ്റ്റർ മുന്നിൽ ഇരിക്കുമ്പോൾ ആദ്യത്തെ വർഷത്തെ നഷ്ടം കണ്ടു ചോദിച്ചാൽ ഞാൻ എന്ത് പറയും?'), ('K', 'react:shock', 'ഭയപ്പെടേണ്ട. നീ തന്നെ കാര്യം വ്യക്തമായി പറയണം.'), ('W', 'close', 'കണക്കുകൾ കണ്ടാല്\u200d അവർ പിന്നെ പണം തരില്ലല്ലോ.'), ('K', 'panel:growth', 'ആഷിക് ആദ്യ വർഷത്തെ കണക്കുകൾ മാസങ്ങൾ തിരിച്ച് കൃത്യമായി തയ്യാറാക്കുകയാണ് ചെയ്തത്.'), ('K', 'panel:tick', 'വരുമാനവും ചിലവുകളും കൃത്യമായ ധാരണയോടെയാണ് അവൻ കാണിച്ചത്.'), ('W', 'think:scale', 'അപ്പോള്\u200d യാഥാർത്ഥ്യബോധമുള്ള കണക്കുകളാണോ അവർക്ക് വേണ്ടത്?'), ('K', 'panel:shield', 'തീർച്ചയായും. കൂട്ടിക്കെട്ടിയ വലിയ നമ്പറുകൾ നൽകിയാൽ വിശ്വാസ്യത നഷ്ടപ്പെടും.'), ('K', 'wide', 'ആദ്യ വർഷം ഓരോ മാസത്തെയും കണക്കുകൾ മൂന്ന് വർഷത്തേക്ക് കൃത്യമായി നൽകുക.'), ('W', 'gag:papers', 'ഈ കണക്കുകൾ കണ്ട് അവർ പേടിയ്ക്കുമോ എന്തോ!'), ('K', 'react:laugh', 'വിശ്വാസ്യതയാണ് പ്രധാനം, കള്ളക്കണക്കുകളല്ല.'), ('W', 'close', 'ശരി, ഇനിമുതൽ കണക്കുകൾ കൃത്യമായി വെയ്ക്കാം.')],
 'വരുമാന ഡ്രൈവറുകൾ ഉറപ്പിക്കൂ,\nവിശ്വാസ്യത നേടൂ', topics.CTAS['fp'][1], example='ആഷിക്', theme='faq', opener='laptop',
 cap_ml='ഇൻവെസ്റ്റർമാരുടെ മുന്നിൽ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ അവതരിപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ എന്തൊക്കെയാണ്? മൂന്ന് വർഷത്തെ കണക്കുകൾ എങ്ങനെ തയ്യാറാക്കാം എന്ന് നോക്കാം.\nനിങ്ങൾക്ക് ഇതിൽ എന്ത് സംശയമാണ്? കമന്റ് ചെയ്യൂ, നല്ല ചോദ്യങ്ങൾക്ക് ഞങ്ങൾ reel ചെയ്യും.',
 cap_en='How to present financial projections to investors realistically. Month-by-month planning for year one and three-year forecasts explained simply.',
 cap_mg='financial projections, investor pitch, startup funding, business plan')

