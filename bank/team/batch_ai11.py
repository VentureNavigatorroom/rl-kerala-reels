# team: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd073', 'hr_policy', 'A', 'office', '12 ജീവനക്കാർ. എഴുതിയ കരാർ ഒന്നും\nഇല്ല. പിന്നെ എന്ത് ചെയ്യും?', [('A', 'wide', 'രാഹുലേ, 12 ജീവനക്കാരുണ്ടെങ്കിലും എഴുതിയ കരാർ ഒന്നും ഇല്ല. പിന്നെ എന്ത് ചെയ്യും?'), ('V', 'V', 'നേഹ, അത് വലിയ പ്രശ്നമാണോ? മണിക്കൂറും ലീവും സ്പഷ്ടമായി പറഞ്ഞിട്ടുള്ളതല്ലേ?'), ('A', 'A', 'അല്ല, എഴുതിയില്ലെങ്കിൽ നിയമപരമായി പ്രശ്നം ഉണ്ടാകാം. സമയം, ലീവ്, കോണ്ടക്റ്റ് എല്ലാം എഴുതി വെക്കണം.'), ('V', 'wide', 'അതിനാൽ ഇന്ന് തന്നെ എഴുതി തുടങ്ങി. അപ്പോൾ മാത്രം സുരക്ഷിതം.')],
 'എഴുതിയില്ലെങ്കിൽ\nനിയമം കിട്ടില്ല', topics.CTAS['team'][0], theme='crm',
 cap_ml='IT സർവീസ് ഏജൻസിയുടെ ഉടമ 12 ജീവനക്കാരുണ്ട്. എഴുതിയ കരാർ ഒന്നും ഇല്ല. മണിക്കൂറും ലീവും വാക്കിൽ മാത്രമാണ്. ഇത് നിയമപരമായി സമ്മർദ്ദം ഉണ്ടാക്കും. എച്ച്ആർ പോളിസി എഴുതി വെക്കേണ്ടത് സുരക്ഷയ്ക്കാണ്. നിങ്ങളുടെ ടീമിനും എഴുതിയ പോളിസിയുണ്ടോ?',
 cap_en='An IT agency owner with 12 staff has no written appointment letters. Hours and leave are only verbal. This creates legal vulnerability. Written HR policies provide necessary protection. Does your team have written policies too?',
 cap_mg='IT service agentha 12 staff undu. Ezuthiya karar onnum illa. Hours maari leave vaakil thaaram. Legal pressure undu. HR policy ezhuthikkam surakshaykk. Neengude team-kum ezuthiya policy unda?')

duo('wxd076', 'final_settlement', 'A', 'beach', '5 വർഷം. ഗ്രാറ്റുവിറ്റി.\nഎല്ലാവർക്കും കിട്ടുമോ?', [('A', 'wide', 'നിഖിലേ, 5 വർഷം ഇവിടെ ജോലി ചെയ്തു. ഗ്രാറ്റുവിറ്റി എല്ലാവർക്കും കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, പെർമാനന്റ് ജീവനക്കാർക്ക് അതെ. 5 വർഷം തുടർച്ചയാണെങ്കിൽ.'), ('A', 'A', 'ഫിക്സ്ഡ് ടേമ് ജോലിക്കാർക്ക്? അതിന് വേറെ നിയമമുണ്ട്.'), ('V', 'wide', 'അതെ, ഫിക്സ്ഡ് ടേമിന് 1 വർഷം മാത്രം വേണം. തുടർച്ചയുള്ള സർവീസ് വേണം.')],
 '5 വർഷം പെർമാനന്റ്\n1 വർഷം ഫിക്സ്ഡ്', topics.CTAS['team'][1], theme='new',
 cap_ml='ഗ്രാറ്റുവിറ്റി എല്ലാവർക്കും കിട്ടുമോ? പെർമാനന്റ് ജീവനക്കാർക്ക് 5 വർഷം തുടർച്ചയുള്ള സർവീസ് വേണം. ഫിക്സ്ഡ് ടേമ് ജോലിക്കാർക്ക് 1 വർഷം മാത്രം വേണം. ഇത് നിയമപരമായ അവകാശമാണ്. നിങ്ങളുടെ ടീമിനെക്കുറിച്ച് ഇത് അറിയണോ?',
 cap_en='Does everyone get gratuity? Permanent employees need 5 years continuous service. Fixed-term employees need only 1 year. This is a legal right. Do you know this about your team?',
 cap_mg='Gratuity ellavarukkum kittum? Permanent staff 5 years continuous service. Fixed-term staff 1 year. Legal right. Ningalude team-kku idha artham unda?')

duo('wxt078', 'resignation', 'B', 'gym', '3 കാര്യം: മോണ്ട്ലി റിവ്യൂ.\nസ്റ്റാഫ് പോകുന്നത് തടയാം.', [('A', 'wide', 'ജസ്റ്റിനേ, 3 കാര്യം: മോണ്ട്ലി റിവ്യൂ. സ്റ്റാഫ് പോകുന്നത് തടയാം.'), ('V', 'V', 'റിയാ, എങ്ങനെ? ഓരോ മാസവും സംസാരിക്കണോ? സമയം കഴിക്കും.'), ('A', 'A', '10 മിനിറ്റ് മാത്രം. എന്ത് ബാഡ്, എന്ത് ഗുഡ്, എന്ത് സപ്പോർട്ട് വേണം എന്ന് ചോദിക്കൂ.'), ('V', 'wide', 'അതെ, ചെറിയ പ്രശ്നങ്ങൾ നേരത്തെ പരിഹരിക്കാൻ പറ്റും. ആളുകൾ പോകുന്നത് തടയാം.')],
 '10 മിനിറ്റ് ചാറ്റ്\nപ്രശ്നം നേരത്തെ', topics.CTAS['team'][1], theme='tip',
 cap_ml='സ്റ്റാഫ് പോകുന്നത് എങ്ങനെ തടയാം? മോണ്ട്ലി റിവ്യൂ വളരെ വലുതാക്കണോ? ഇല്ല, 10 മിനിറ്റ് മതി. എന്ത് ബാഡ്, എന്ത് ഗുഡ്, എന്ത് സപ്പോർട്ട് വേണം എന്ന് ചോദിക്കൂ. ചെറിയ പ്രശ്നങ്ങൾ നേരത്തെ പരിഹരിക്കാൻ പറ്റും. നിങ്ങളുടെ ടീമിനും ഇത് ചെയ്യുന്നുണ്ടോ? ഈ വീഡിയോ ടീം ലീഡർക്ക് അയയ്ക്കൂ.',
 cap_en='How to stop staff from leaving? Do you need a big monthly review? No, 10 minutes is enough. Ask what is bad, what is good, what support is needed. You can fix small issues early. Are you doing this with your team? Send this video to a team leader.',
 cap_mg='Staff pookuthu engane thadayaam? Monthly review vaduthaaykalkankanam? Illa, 10 minutes mathi. Bad, good, support choythichu. Small issues neralthe pariharikaan pattum. Ningalude team-kum idha cheyyunna unda? Ivide video team leader-ku ayakkum.')

