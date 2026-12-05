# fp: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('fpd016', 'investor_pitch', 'A', 'office', 'ഇൻവെസ്റ്റർ ചോദിച്ചു:\nഗ്രോത്ത് എങ്ങനെ?\nഎക്സലിൽ മറുപടിയില്ല!', [('A', 'wide', 'രാഹുലേ, വരുമാനം കൂടും എന്ന് പിച്ചിൽ പറഞ്ഞു, ഇൻവെസ്റ്റർ തെളിവ് ചോദിച്ചു.'), ('V', 'V', 'നേഹ, കസ്റ്റമർ എണ്ണം കൂട്ടാതെ എങ്ങനെ വരുമാനം കൂടും?'), ('A', 'A', 'വരുമാനത്തിന്റെ ഉറവിടവും ഗ്രോത്ത് നിരക്കും കൃത്യമായി കാണിക്കണം.'), ('V', 'wide', 'സിമ്പിൾ ലോജിക് ഇല്ലാതെ നമ്പറുകൾ ഇട്ടാൽ ഇൻവെസ്റ്റർ മടങ്ങും.')],
 'വരുമാന കണക്കിൽ\nലോജിക് വേണം', topics.CTAS['fp'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാർ വരുമാനത്തിന്റെ കണക്ക് വെറുതെ വിശ്വസിക്കില്ല. ഉപഭോക്താക്കളുടെ എണ്ണവും അവരുടെ വളർച്ചയും കണക്കിൽ കാണിക്കണം. നിങ്ങളുടെ പ്രൊജക്ഷൻ തയ്യാറാണോ?',
 cap_en="Investors look for logic behind your revenue growth assumptions. Plain numbers without customer growth metrics won't work. Are your financial projections realistic?",
 cap_mg='Investors revenue growth-ne pattiyulla logical numbers maathrame vishwasikkoo. Ningalude financial projections ready aano?')

duo('fpd017', 'pre_revenue', 'B', 'classroom', 'ബിസിനസ് തുടങ്ങിയില്ല,\nപ്രൊജക്ഷൻ എങ്ങനെ\nഎഴുതും?', [('A', 'wide', 'ആദർശേ, തുടങ്ങാത്ത ബിസിനസിന് ഭാവിയിലെ കണക്ക് എങ്ങനെ എഴുതും?'), ('V', 'V', 'നിമ്മീ, അനുമാനങ്ങൾ മാത്രം വച്ച് എഴുതാൻ പറ്റുമോ?'), ('A', 'A', 'മാർക്കറ്റ് പഠിച്ച് എടുത്ത അനുമാനങ്ങൾ അടിസ്ഥാനമാക്കാം.'), ('V', 'wide', 'വ്യക്തമായ അസംപ്ഷനുകൾ ഉണ്ടെങ്കിൽ കണക്കുകൾ വിശ്വസനീയമാകും.')],
 'അനുമാനങ്ങൾ\nവ്യക്തമായിരിക്കണം', topics.CTAS['fp'][0], theme='faq',
 cap_ml='പ്രീ-റവന്യൂ സ്റ്റാറ്റസിലുള്ള ബിസിനസുകൾക്ക് മാർക്കറ്റ് ഡാറ്റ ഉപയോഗിച്ച് ഫിനാൻഷ്യൽ പ്രൊജക്ഷൻ തയ്യാറാക്കാം. വ്യക്തമായ അനുമാനങ്ങൾ ഇതിനായി എഴുതി വയ്ക്കണം. കൂടുതൽ വിവരങ്ങൾക്ക് താഴെ കമന്റ് ചെയ്യൂ.',
 cap_en='Pre-revenue startups can base projections on written assumptions and market study data. Documenting these rationale builds credibility with investors. Need help drafting them?',
 cap_mg='Pre-revenue business-ukalkku market research vazhi projections tayyaaraakkaam. Ningalude documentation tayyaraano?')

duo('fpd018', 'investor_pitch', 'B', 'beach', 'ജീവനക്കാരുടെ ചെലവ്\nമാസം തോറും\nമാറുന്നുണ്ടോ?', [('A', 'wide', 'നിഖിലേ, വളർച്ച കൂട്ടാൻ ആളുകളെ എടുക്കണം എന്ന് ഇൻവെസ്റ്റർ പറഞ്ഞു.'), ('V', 'V', 'ദിവ്യേ, പ്രൊജക്ഷനിൽ മാസം തോറുമുള്ള ചെലവ് കാണിച്ചിട്ടുണ്ടോ?'), ('A', 'A', 'ആദ്യ വർഷം മാസം തോറുമുള്ള ടീം ചെലവ് വ്യക്തമാക്കണം.'), ('V', 'wide', 'ടീം വിപുലീകരണവും ഫിനാൻഷ്യൽ പ്ലാനും ഒത്തുപോകണം.')],
 'സ്റ്റാഫിങ് പ്ലാൻ\nകണക്കിൽ വേണം', topics.CTAS['fp'][1], theme='new',
 cap_ml='വളർച്ചയ്ക്ക് അനുസരിച്ച് ജീവനക്കാരുടെ എണ്ണവും ചിലവും പ്രൊജക്ഷനിൽ മാറണം. ആദ്യ വർഷത്തെ മാസം തോറുമുള്ള ടീം ചെലവുകൾ പ്രത്യേകം കണക്കാക്കണം. നിങ്ങളുടെ ഫിനാൻഷ്യൽ പ്ലാൻ റെഡിയാണോ?',
 cap_en='Hiring plans must directly align with your financial projections for year one month-by-month expenses. Unaccounted team costs will hurt your margins. Is your budget set?',
 cap_mg='Hiring plans financial projections-umayi maatch aakanam. Ningalude staffing budget ready aano?')

toon('fpx12', 'investor_pitch', 'B', {'A': 'കിരൺ', 'B': 'അമ്മൂമ്മ', 'C': 'അനഘ'}, 'മൂന്ന് വർഷ കണക്ക്.\nആദ്യ വർഷം മാസം തോറും\nഎഴുതണം.', [('A', 'അമ്മൂമ്മേ, ഇൻവെസ്റ്റർ ചോദിക്കുന്നു\nമൂന്ന് വർഷത്തെ കണക്കുകൾ.'), ('B', 'ആദ്യ വർഷം മാസം തോറും\nകണക്ക് വ്യക്തമായി എഴുതണം കിരണാ.'), ('A', 'അടുത്ത രണ്ട് വർഷമോ?'), ('B', 'അത് വർഷം തോറുമുള്ള കണക്കായി\nകൊടുത്താൽ മതിയാകും.')],
 {'title': 'കണക്ക് പ്രൊജക്ഷൻ', 'rows': [('കാലം', 'മൂന്ന് വർഷം'), ('ആദ്യ വർഷം', 'മാസം തോറും'), ('മറ്റ് വർഷങ്ങൾ', 'വർഷം തോറും')], 'total': ('ലക്ഷ്യം', 'വ്യക്തത')},
 ['ആദ്യ വർഷം മാസം തോറും കണക്ക് എഴുതുക.', 'അടുത്ത രണ്ട് വർഷം വർഷം തോറും കണക്ക് നൽകുക.'],
 'കണക്കുകൾ കൃത്യമായി നൽകിയാൽ\nവിശ്വാസ്യത കൂടും.', topics.CTAS['fp'][0], mentor='B', series='കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര', ep=12, next='അടുത്ത എപ്പിസോഡിൽ കാണാം', scene='home', theme='new',
 cap_ml='കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര, എപ്പിസോഡ് 12: കണക്കുകൾ നൽകേണ്ട വിധം. ഇൻവെസ്റ്ററുടെ മുന്നിൽ കണക്കുകൾ അവതരിപ്പിക്കുമ്പോൾ ശ്രദ്ധിക്കേണ്ട കാര്യങ്ങൾ. PROJECTION എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Kiran's funding journey, episode 12: How to present financial numbers. Key tips for investor presentations. Comment PROJECTION.",
 cap_mg="Kiran's funding journey, episode 12. Financiyude kanakkukal engane kodukkanamennu ariyu. Comment PROJECTION.")

toon('fpx13', 'bank_loan', 'B', {'A': 'കിരൺ', 'B': 'അമ്മൂമ്മ', 'C': 'അനഘ'}, 'വരുമാനവും ചെലവും\nകൃത്യമായി വേണം.\nഅമ്മൂമ്മ പറഞ്ഞു.', [('A', 'അമ്മൂമ്മേ, വരുമാന ഡ്രൈവർമാരും\nചെലവുകളും എങ്ങനെ കാണിക്കും?'), ('B', 'കസ്റ്റമർ വളർച്ചയും വിലയും\nഅതുപോലെ ചെലവുകളും ചേർക്കണം.'), ('A', 'ഇത് ബാങ്ക് ലോണിനും മതിയോ?'), ('B', 'ബാങ്കുകൾക്കും ഗ്രാന്റ് പാനലുകൾക്കും\nഇത് നിർബന്ധമാണ്.')],
 {'title': 'വരുമാനവും ചെലവും', 'rows': [('വരുമാനം', 'കസ്റ്റമർ ഡ്രൈവർ'), ('ചെലവ്', 'ശമ്പളവും മറ്റ് ചെലവും'), ('ഉദ്ദേശ്യം', 'ലോണും ഗ്രാന്റും')], 'total': ('ശ്രദ്ധ', 'കൃത്യത')},
 ['വരുമാന ഡ്രൈവർമാരും ചെലവുകളും വ്യക്തമാക്കുക.', 'ബാങ്കുകൾക്കും ഗ്രാന്റ് പാനലുകൾക്കും ഇത് നൽകുക.'],
 'കൃത്യമായ കണക്കുകൾ ഉണ്ടെങ്കിൽ\nഎല്ലാം എളുപ്പമാകും.', topics.CTAS['fp'][1], mentor='B', series='കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര', ep=13, next='അടുത്ത സീസൺ', scene='home', theme='new',
 cap_ml='കിരണിന്റെ ഫണ്ടിംഗ് യാത്ര, എപ്പിസോഡ് 13: വരുമാനവും ചെലവും. ബാങ്ക് ലോണിനും ഗ്രാന്റിനും വേണ്ട പ്രൊജക്ഷൻ തയ്യാറാക്കുന്ന വഴി. FORECAST എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en="Kiran's funding journey, episode 13: Revenue and costs. How to prepare projections for loans and grants. Comment FORECAST.",
 cap_mg="Kiran's funding journey, episode 13. Varumanavum selavum engane kanikkanamennu ariyu. Comment FORECAST.")

