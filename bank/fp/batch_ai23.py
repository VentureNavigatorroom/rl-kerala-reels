# fp: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fpd102', 'bank_loan', 'B', 'library', 'ബാങ്കിൽ ലോണിന് പോയി പ്രൊജക്ഷൻ ഇല്ല', [('A', 'wide', 'അനൂപേ, ലോൺ അപേക്ഷിക്കാൻ ബാങ്കിൽ ചെന്നപ്പോൾ പ്രൊജക്ഷൻ ഇല്ലായിട്ട് തിരിച്ചുപോകേണ്ടി വന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, എനിക്ക് ഗ്വാരന്റി ഉണ്ട് എന്ന് പറഞ്ഞതല്ലേ?'), ('A', 'A', 'ബാങ്ക് മാനേജർ ചോദിക്കുന്നത് പ്രൊജക്റ്റ് റിപ്പോർട്ട് കൂടിയാണ്. അതിലാണ് നിങ്ങളുടെ ബിസിനസ് തെളിയിക്കുന്നത്.'), ('V', 'wide', 'ഗ്വാരന്റിയല്ല, ബിസിനസാണ് ലോൺ കിട്ടാൻ ഉപയോഗിക്കുന്നത്.')],
 'ഗ്വാരന്റി മാത്രം മതിയാകില്ല\nബിസിനസ് തെളിയിക്കണം', topics.CTAS['fp'][1], theme='new',
 cap_ml='ബാങ്ക് ലോൺ അപേക്ഷിക്കാൻ പോകുമ്പോൾ പലർക്കും അറിയില്ല ഒന്ന്: പ്രൊജക്റ്റ് റിപ്പോർട്ട് ആവശ്യമായി വരാം. ഇതിലാണ് നിങ്ങളുടെ ബിസിനസ് മോഡലും ലാഭപ്രതീക്ഷയും കാണിക്കുന്നത്. നിങ്ങൾക്ക് ഇത് തയ്യാറാക്കിയിട്ടുണ്ടോ?',
 cap_en="When applying for a bank loan, many don't know this: a project report may be required. This is where your business model and revenue expectations are shown. Have you prepared this?",
 cap_mg="When applying for a bank loan, many don't know this: a project report may be required. This is where your business model and revenue expectations are shown. Have you prepared this?")

duo('fpd103', 'grant_application', 'A', 'rooftop', 'ഗ്രാന്റ് അപേക്ഷയിൽ പ്രൊജക്ഷൻ വലിയ ഭാരം', [('A', 'wide', 'ശ്യാമേ, KSUM ഗ്രാന്റിന് അപേക്ഷിച്ചാൽ പ്രൊജക്ഷൻ ഇല്ലാതെ അപേക്ഷ സമർപ്പിക്കാൻ കഴിയില്ല.'), ('V', 'V', 'ആര്യേ, എനിക്ക് ഈ പണത്തിന് ഒരു പ്ലാൻ ഉണ്ട് അല്ലേ?'), ('A', 'A', 'പാനൽ അംഗങ്ങൾ നോക്കുന്നത് നിങ്ങളുടെ റവന്യൂ ഡ്രൈവറുകളും കോസ്റ്റ് ഘടനയും കൃത്യമായി എഴുതിയിട്ടുണ്ടോ എന്നാണ്.'), ('V', 'wide', 'അനുമാനങ്ങൾ എഴുതിയ കണക്കാണ് ഗ്രാന്റ് കിട്ടാൻ ആവശ്യം.')],
 'പ്ലാൻ മാത്രം മതിയാകില്ല\nകണക്കുകൾ കൃത്യമാകണം', topics.CTAS['fp'][0], theme='crm',
 cap_ml='KSUM ഗ്രാന്റ് അപേക്ഷിക്കുമ്പോൾ പ്രൊജക്ഷൻ ഒരു പ്രധാന ഭാഗമാണ്. നിങ്ങളുടെ വരുമാനം എങ്ങനെ വരും, ചെലവുകൾ എന്തൊക്കെ എന്നത് കൃത്യമായി എഴുതിയിരിക്കണം. നിങ്ങളുടെ അപേക്ഷയിലിത് ഉണ്ടോ?',
 cap_en='When applying for a KSUM grant, projections are a key part. You must clearly write how revenue will come and what the costs are. Is this in your application?',
 cap_mg='When applying for a KSUM grant, projections are a key part. You must clearly write how revenue will come and what the costs are. Is this in your application?')

duo('fpd104', 'early_revenue', 'B', 'home', 'ആദ്യ വർഷം മാസം തോറും കണക്ക് വേണം', [('A', 'wide', 'അരുണേ, ബിസിനസ് തുടങ്ങിയ ആദ്യ വർഷം ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ എങ്ങനെയാണ് ഉണ്ടാക്കേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, വർഷം മുഴുവൻ ഒരു അക്കം നൽകിയാൽ പോരാണോ?'), ('A', 'A', 'ആദ്യ വർഷം മാസം തോറുള്ള കണക്കാണ് ഇൻവെസ്റ്ററോടും ബാങ്കോടും പറയേണ്ടത്.'), ('V', 'wide', 'മാസം തോറുള്ള കൃത്യതയാണ് വിശ്വാസം ജനിക്കുന്നത്.')],
 'വർഷം മുഴുവൻ ഒരേ അക്കം\nപോരാ, മാസം തോറും', topics.CTAS['fp'][1], theme='faq',
 cap_ml='ബിസിനസിന്റെ ആദ്യ വർഷം ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ ഉണ്ടാക്കുമ്പോൾ മാസം തോറുള്ള കണക്കുകൾ ആവശ്യമാണ്. വർഷം മുഴുവൻ ഒരേ അക്കം നൽകിയാൽ മതിയെന്ന ആശയം തെറ്റാണ്. നിങ്ങൾക്ക് ഇത് ചെയ്യാൻ കഴിയുമോ?',
 cap_en='When creating financial projections for the first year of business, month-by-month figures are needed. The idea that one figure for the whole year is enough is wrong. Can you do this?',
 cap_mg='When creating financial projections for the first year of business, month-by-month figures are needed. The idea that one figure for the whole year is enough is wrong. Can you do this?')

duo('fpd106', 'early_revenue', 'A', 'office', 'ഈ പ്രൊജക്ഷൻ 3 വർഷത്തെ കണക്കാണ്', [('A', 'wide', 'രാഹുലേ, എന്റെ ബിസിനസിന്റെ 3 വർഷത്തെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കാനുള്ള സമയം വന്നു.'), ('V', 'V', 'നേഹ, ആദ്യ വർഷം മാസം തോറും, ബാക്കി വർഷങ്ങൾ വർഷം തോറും?'), ('A', 'A', 'അതെ, ആദ്യ വർഷം മാസം തോറുള്ള കൃത്യതയാണ് ഇൻവെസ്റ്റർമാർ ഉൾപ്പെടെ നോക്കുന്നത്.'), ('V', 'wide', 'കൃത്യമായ കണക്കാണ് ബിസിനസിന്റെ ഭാവി കാണിക്കുന്നത്.')],
 'ആദ്യ വർഷം മാസം തോറും\nകൃത്യത വേണം', topics.CTAS['fp'][1], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസിന്റെ 3 വർഷത്തെ ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കുമ്പോൾ ആദ്യ വർഷം മാസം തോറുള്ള കണക്കുകൾ അടങ്ങിയിരിക്കണം. ഇത് നിങ്ങളുടെ ബിസിനസിന്റെ ഭാവി എങ്ങനെയാണെന്ന് കാണിക്കുന്നു. നിങ്ങൾക്ക് ഇത് തയ്യാറാക്കിയിട്ടുണ്ടോ?',
 cap_en='When preparing a 3-year financial projection for your business, include month-by-month figures for the first year. This shows the future of your business. Have you prepared this?',
 cap_mg='When preparing a 3-year financial projection for your business, include month-by-month figures for the first year. This shows the future of your business. Have you prepared this?')

duo('fpt107', 'investor_pitch', 'B', 'rooftop', '3 കാര്യം: പ്രൊജക്ഷൻ എഴുതുമ്പോൾ', [('A', 'wide', 'ശ്യാമേ, ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ എഴുതുമ്പോൾ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ ഏതൊക്കെ?'), ('V', 'V', 'ആര്യേ, നമ്പറുകൾ കൊടുക്കുമ്പോൾ തെറ്റാകാൻ സാധ്യതയുണ്ട്.'), ('A', 'A', 'വരുമാന ഡ്രൈവറുകൾ, ചെലവുകൾ, തൊഴിലാളികൾ - ഇവ മൂന്ന് കൃത്യമായി എഴുതുക.'), ('V', 'wide', 'അനുമാനങ്ങൾ എഴുതിയ നമ്പറുകളാണ് വിശ്വാസം.')],
 'അനുമാനങ്ങൾ എഴുതുക\nകൃത്യത കാണിക്കുക', topics.CTAS['fp'][1], theme='tip',
 cap_ml='നിങ്ങളുടെ സഹോദരന് പുതിയ ബിസിനസ് തുടങ്ങാൻ പോകുന്നു. കൈയ്യിൽ പ്രൊജക്ഷൻ ഇല്ലാതെ പൈസ അപേക്ഷിക്കാൻ പോകുന്നില്ലേ? ഇത് അയാൾക്ക് അയയ്ക്കൂ. നിങ്ങൾക്ക് ഇത് അറിയാമായിരുന്നോ?',
 cap_en='Your brother is going to start a new business. Is he going to ask for money without a projection in hand? Send this to him. Did you know this?',
 cap_mg='Your brother is going to start a new business. Is he going to ask for money without a projection in hand? Send this to him. Did you know this?')

