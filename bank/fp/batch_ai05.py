# fp: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd037', 'investor_pitch', 'B', 'office', '3 വർഷത്തെ പ്രൊജക്ഷൻ ചോദിച്ചു', [('A', 'wide', 'രാഹുലേ, ആദ്യത്തെ വർഷം മാസം തോറും കണക്ക് കൊടുക്കണം.'), ('V', 'V', 'നേഹ, എല്ലാ മാസവും ഒരേ വരുമാനമാണോ എഴുതേണ്ടത്?'), ('A', 'A', 'ഓരോ മാസത്തെയും ചെലവും വളർച്ചയും മാറ്റി നൽകണം.'), ('V', 'wide', 'യഥാർത്ഥ കണക്കുകൾ നൽകിയാൽ മാത്രമേ വിശ്വാസം കിട്ടൂ.')],
 'കൃത്യമായ കണക്കുകൾ\nവിശ്വാസം നൽകും', topics.CTAS['fp'][0], theme='crm',
 cap_ml='ബിസിനസ് പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ആദ്യ വർഷം മാസം തോറും ഉള്ള കണക്കുകൾ നൽകണം. ഇത് ഇൻവെസ്റ്റർമാരുടെയും ബാങ്കുകളുടെയും വിശ്വാസം നേടാൻ സഹായിക്കും.',
 cap_en='When preparing business projections for the first year, provide month-by-month numbers. This helps build trust with investors and banks.',
 cap_mg='Business projection undakkuppoza first year month by month numbers kodukkanam. Ithu investors and banksinte vishwasam nedan sahajikkum.')

duo('fpd038', 'bank_loan', 'B', 'library', 'ലോണിന് പ്രൊജക്ഷൻ ചോദിച്ചു', [('A', 'wide', 'അനൂപേ, ബാങ്കിൽ ലോണിന് അപേക്ഷിക്കുമ്പോൾ പ്രൊജക്ഷൻ വേണം.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇത് എത്ര വർഷത്തേക്കാണ് നൽകേണ്ടത്?'), ('A', 'A', 'സാധാരണയായി മൂന്ന് വർഷത്തെ കണക്കുകളാണ് ചോദിക്കുന്നത്.'), ('V', 'wide', 'ഒപ്പം ഒരു പ്രൊജക്റ്റ് റിപ്പോർട്ടും കൂടി നൽകേണ്ടി വരും.')],
 'ശരിയായ കണക്കുകൾ\nലോൺ എളുപ്പമാക്കും', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ബാങ്ക് ലോണിനായി പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ മൂന്ന് വർഷത്തെ കണക്കുകൾ നൽകേണ്ടതുണ്ട്. ബാങ്കുകൾ ചിലപ്പോൾ പ്രൊജക്റ്റ് റിപ്പോർട്ടും ആവശ്യപ്പെടാം.',
 cap_en='When preparing projections for a bank loan, you need to provide three-year numbers. Banks may also ask for a project report.',
 cap_mg='Bank loaninayi projection undakkuppoza moonu varshathe kanakkukal kodukkanam. Banks chilappoza project reportum avashyappettennu varam.')

duo('fpd040', 'early_revenue', 'B', 'metro', 'വരുമാനമില്ലാത്ത ആദ്യ നാളുകൾ', [('A', 'wide', 'കിരണേ, തുടക്കത്തിൽ വരുമാനം കുറവായതുകൊണ്ട് കണക്കുകൾ തെറ്റింది.'), ('V', 'V', 'അഞ്ജലീ, ഇത് ഇൻവെസ്റ്റർമാരെ ബാധിക്കുമോ?'), ('A', 'A', 'വളർച്ചയ്ക്ക് അനുസരിച്ചുള്ള കണക്കുകൾ നൽകുക.'), ('V', 'wide', 'കൂടുതൽ പറഞ്ഞാൽ വിശ്വാസ്യത നഷ്ടപ്പെടും.')],
 'യഥാർത്ഥ കണക്കുകൾ\nഎല്ലായ്പ്പോഴും സുരക്ഷിതം', topics.CTAS['fp'][1], theme='crm',
 cap_ml='തുടക്കത്തിൽ വരുമാനം കുറവാണെങ്കിലും യാഥാർത്ഥ്യവുമായി പൊരുത്തപ്പെടുന്ന കണക്കുകൾ നൽകുക. അതിശയകരമായ നമ്പറുകൾ കാണിച്ചാൽ വിശ്വാസ്യത നഷ്ടപ്പെടും.',
 cap_en='Even if revenue is low initially, provide realistic numbers tied to traction. Inflated numbers lose trust.',
 cap_mg='Thudakkathil varumanam kuravanengilum realistic aaya numbers kodukkanam. Oorppicha numbers kanichal vishwasayatha nashtappetum.')

duo('fpd041', 'pre_revenue', 'B', 'home', 'റവന്യൂ ഇല്ലാത്ത സ്റ്റാർട്ടപ്പ്', [('A', 'wide', 'അരുണേ, ഇതുവരെ വരുമാനമൊന്നും വന്നിട്ടില്ല.'), ('V', 'V', 'സ്നേഹേ, പിന്നെ എന്തിനാണ് പ്രൊജക്ഷൻ?'), ('A', 'A', 'ഭാവിയിലെ ചെലവുകളും വളർച്ചയും കാണിക്കാൻ.'), ('V', 'wide', 'ബേക്ക് ഈവൻ എപ്പോഴാകും എന്ന് അറിയാൻ ഇത് വേണം.')],
 'ഭാവി കണക്കുകൾ\nവളർച്ചയ്ക്ക് വഴി', topics.CTAS['fp'][0], theme='faq',
 cap_ml='വരുമാനം വന്നിട്ടില്ലെങ്കിലും ഭാവിയിലെ ചെലവുകൾ, പണം വന്നുപോകുന്ന വഴി, ബേക്ക് ഈവൻ എന്നിവ മനസ്സിലാക്കാൻ പ്രൊജക്ഷൻ സഹായിക്കും.',
 cap_en='Even without revenue yet, projections help show future costs, cash flow, and when you will reach break-even.',
 cap_mg='Varumanam vannittillengilum future costs, cash flow, break-even enniwa manassilakkan projection sahajikkum.')
