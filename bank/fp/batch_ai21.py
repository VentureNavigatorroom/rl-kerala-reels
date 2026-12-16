# fp: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd096', 'investor_pitch', 'A', 'office', 'ഇൻവെസ്റ്റർ പിിച്ചിന്\nഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ\nഎത്ര വർഷത്തേക്ക് വേണം?', [('A', 'wide', 'രാഹുലേ, ഇൻവെസ്റ്റർ പിിച്ചിനായി ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കുകയാണ്.'), ('V', 'V', 'നേഹ, എത്ര വർഷത്തെ കണക്കുകളാണ് സാധാരണ ചോദിക്കാറുള്ളത്?'), ('A', 'A', 'മൂന്ന് വർഷത്തെ പ്രൊജക്ഷനും ആദ്യ വർഷത്തെ പ്രതിമാസ കണക്കും വേണം.'), ('V', 'wide', 'വളർച്ചാ നിരക്കും ചെലവുകളും വ്യക്തമായി രേഖപ്പെടുത്തണം.')],
 'വ്യക്തമായ കണക്ക്\nഇൻവെസ്റ്ററെ ആകർഷിക്കും', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ഇൻവെസ്റ്റർമാർക്ക് മുന്നിൽ പിച്ച് ചെയ്യുമ്പോൾ 3 വർഷത്തെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ആവശ്യമാണ്. ഇതിൽ ആദ്യ വർഷത്തെ മാസം തോറുമുള്ള വരവുചെലവുകൾ അടങ്ങിയിരിക്കണം. നിങ്ങളുടെ ഫിനാൻഷ്യൽ ഫോർകാസ്റ്റ് തയ്യാറാണോ?',
 cap_en='Investors usually expect a 3-year financial projection, with year one detailed month by month. Clear assumptions build trust during pitches. Have you prepared your financial forecast?',
 cap_mg='Investor pitch-inu 3 varshaththe financial projection kaanikkanam. Aadhya varsham maasam thorumulla kanakku vyakthamayi undakanam. Ningalute forecast thayyaaraano?')

duo('fpd097', 'early_revenue', 'B', 'office', 'വരുമാനം വന്നു തുടങ്ങിയോ?\nഎന്നാലും പ്രൊജക്ഷൻ\nആവശ്യമാണ്', [('A', 'wide', 'രാഹുലേ, വരുമാനം കിട്ടി തുടങ്ങിയ സ്ഥിതിക്ക് ഇനി പ്രൊജക്ഷന്റെ ആവശ്യമുണ്ടോ?'), ('V', 'V', 'നേഹ, ഭാവിയിലെ വികസനത്തിനും ബാങ്ക് ആവശ്യങ്ങൾക്കും ഇത് വേണം.'), ('A', 'A', 'നിലവിലെ ഉപഭോക്താക്കളുടെ കണക്ക് വെച്ച് അടുത്ത ഘട്ടം പ്ലാൻ ചെയ്യാം.'), ('V', 'wide', 'കൃത്യമായ പ്ലാനിംഗ് ബിസിനസ്സ് വളർച്ച വേഗത്തിലാക്കും.')],
 'വരുമാനത്തിനൊപ്പം\nകൃത്യമായ പ്ലാനിംഗും വേണം', topics.CTAS['fp'][1], theme='crm',
 cap_ml='ബിസിനസ്സിൽ വരുമാനം ലഭിച്ചു തുടങ്ങിയാലും ഭാവിയിലെ വളർച്ചയ്ക്കും ബാങ്ക് വായ്പകൾക്കും കൃത്യമായ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ആവശ്യമാണ്. ഉപഭോക്താക്കളുടെ എണ്ണവും വളർച്ച നിരക്കും അടിസ്ഥാനമാക്കി ഇത് പ്ലാൻ ചെയ്യാം. നിങ്ങളുടെ ഭാവി പ്ലാൻ എന്താണ്?',
 cap_en='Even with early revenue, financial projections are essential for expansion and scaling. Basing projections on actual customer traction increases reliability. How are you planning your next financial stage?',
 cap_mg='Varumaanam vannu thudangiyaalum financial projection aavashyamaanu. Actual growth data vechu naaleyathe kaaryangal plan cheyyu. Ningalute plan thayyaaraano?')

duo('fpd098', 'pre_revenue', 'B', 'office', 'വരുമാനം ഇല്ലാത്ത സ്റ്റാർട്ടപ്പിന്\nഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ\nഎങ്ങനെ ഉണ്ടാക്കും?', [('A', 'wide', 'രാഹുലേ, പ്രൊഡക്റ്റ് ഇറങ്ങിയിട്ടില്ല, പിന്നെങ്ങനെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ഉണ്ടാക്കും?'), ('V', 'V', 'നേഹ, വിപണി പഠനവും പ്രതീക്ഷിക്കുന്ന ചെലവുകളും വച്ചാണ് ഫോർകാസ്റ്റ് ചെയ്യുന്നത്.'), ('A', 'A', 'ജീവനക്കാരുടെ ശമ്പളവും മറ്റ് ചെലവുകളും ആദ്യമേ കണക്കാക്കാം.'), ('V', 'wide', 'കൃത്യമായ അനുമാനങ്ങൾ നിക്ഷേപകരുടെ ആത്മവിശ്വാസം കൂട്ടും.')],
 'കൃത്യമായ ഫോർകാസ്റ്റ്\nവളർച്ചയ്ക്ക് അടിത്തറ', topics.CTAS['fp'][0], theme='faq',
 cap_ml='വരുമാനം തുടങ്ങാത്ത ഘട്ടത്തിലും ബിസിനസ്സ് ആരംഭിക്കാനുള്ള ചെലവുകളും പ്രതീക്ഷിക്കുന്ന വരുമാനവും അടിസ്ഥാനമാക്കി ഫിനാൻഷ്യൽ ഫോർകാസ്റ്റ് തയ്യാറാക്കാം. നിക്ഷേപകർക്കും ബാങ്കുകൾക്കും ഇത് അത്യാവശ്യമാണ്. നിങ്ങളുടെ ഫോർകാസ്റ്റ് തയ്യാറാക്കിയോ?',
 cap_en='Pre-revenue startups can build projections based on market research, hiring plans, and operational costs. Realistic assumptions help secure early investment. Have you estimated your startup costs?',
 cap_mg='Varumaanam thudangaatha pre-revenue stage-ilum financial forecast thayyaaraakkaam. Market research, expenses ithokke vechanu forecast undakkunnath. Ningalude forecast thayyaaraano?')
