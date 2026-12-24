# team: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('wxd045', 'warning_process', 'A', 'classroom', 'പെട്ടെന്ന് പിരിച്ചുവിട്ടാൽ നിയമപ്രശ്നം', [('A', 'wide', 'ആദർശേ, ഒരാളെ കോപ്പിയിട്ട് ചോദിക്കാതെ പിരിച്ചുവിട്ടു. ഇത് തെറ്റാണ്.'), ('V', 'V', 'നിമ്മീ, എന്തുകൊണ്ടാണ് ഇത് അപകടകരം?'), ('A', 'A', 'പ്രശ്നം പറഞ്ഞ്, വിശദീകരിക്കാൻ അവസരം നൽകണം. എഴുതിയ മുന്നറിയിപ്പ് വേണം.'), ('V', 'wide', 'നീതിപൂർവ്വമായ പ്രക്രിയ മാത്രം സുരക്ഷിതം.')],
 'വായ്മിനാൽ പോരാ\nഎഴുതിയ തെളിവ്', topics.CTAS['team'][0], theme='crm',
 cap_ml='ഒരാളെ ജോലിയിൽ നിന്ന് നീക്കുന്നതിന് മുൻപ് പ്രശ്നം വ്യക്തമായി പറയണം. വിശദീകരിക്കാൻ അവസരം നൽകണം. ഓരോ മുന്നറിയിപ്പും എഴുതി ശേഖരിക്ക வேண்டும். നിങ്ങളുടെ ടീമിൽ ഇത് ചെയ്യുന്നുണ്ടോ?',
 cap_en='Before removing someone from a job, clearly state the issue. Give them a chance to explain. Document every warning in writing. Are you doing this in your team?',
 cap_mg='Before removal, state the issue clearly. Give them a chance to explain. Document every warning in writing. Are you doing this in your team?')

duo('wxd047', 'final_settlement', 'B', 'rooftop', 'ഗ്രാറ്റുവിറ്റി 1 വർഷം മാത്രം', [('A', 'wide', 'ശ്യാമേ, ഫിക്സഡ് ടേം ജോലിയിൽ 5 വർഷം കാത്തിരിക്കേണ്ടേ?'), ('V', 'V', 'ആര്യേ, ഇല്ല. ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് വ്യത്യസ്തം.'), ('A', 'A', 'ഫിക്സഡ് ടേം ജോലിയിൽ 1 വർഷം പൂർത്തിയാക്കിയാൽ ഗ്രാറ്റുവിറ്റി.'), ('V', 'wide', 'പെർമാനന്റ് ജീവനക്കാർക്ക് 5 വർഷം വേണം.')],
 'ഫിക്സഡ് ടേം\n1 വർഷം', topics.CTAS['team'][0], theme='new',
 cap_ml='ഗ്രാറ്റുവിറ്റിക്ക് പെർമാനന്റ് ജീവനക്കാർക്ക് 5 വർഷം സർവീസ് വേണം. ഫിക്സഡ് ടേം ജീവനക്കാർക്ക് 1 വർഷം മാത്രം വേണം. നിങ്ങളുടെ ടീമിൽ ഫിക്സഡ് ടേം ജീവനക്കാരുണ്ടോ?',
 cap_en='Permanent employees need 5 years of service for gratuity. Fixed-term employees need only 1 year. Do you have fixed-term employees in your team?',
 cap_mg='Permanent staff: 5 years for gratuity. Fixed-term staff: only 1 year. Do you have fixed-term employees in your team?')

duo('wxt048', 'hr_policy', 'A', 'office', '3 കാര്യം: എച്ച്ആർ ഫയൽ', [('A', 'wide', 'രാഹുലേ, ഓരോ ജീവനക്കാരനും ഒരു ഫയൽ തുടങ്ങൂ.'), ('V', 'V', 'നേഹ, എന്തെല്ലാം ആവശ്യമാണ്?'), ('A', 'A', 'എപ്പോയിന്റ് ലെറ്റർ, മുന്നറിയിപ്പുകൾ, ലീവ് റേകങ്ങൾ - എല്ലാം അവിടെ.'), ('V', 'wide', 'ഒരു സ്ഥലത്ത് എല്ലാം. തർക്കം വന്നാൽ ഉടനടി കിട്ടും.')],
 'ഒരു ഫയൽ\nഎല്ലാം അവിടെ', topics.CTAS['team'][0], theme='tip',
 cap_ml='ഓരോ ജീവനക്കാരനും ഒരു സ്വന്തം ഫയൽ ഉണ്ടാക്കൂ. എപ്പോയിന്റ് ലെറ്റർ, മുന്നറിയിപ്പുകൾ, ലീവ് റേകങ്ങൾ എന്നിവ എല്ലാം അതിൽ സേവ് ചെയ്യൂ. തർക്കം വന്നാൽ ഉടനടി തെളിവ് കിട്ടും. നിങ്ങൾ ഫയലുകൾ നോക്കുന്നുണ്ടോ?',
 cap_en='Create a separate file for every employee. Save appointment letters, warnings, and leave records there. If a dispute arises, you get proof instantly. Are you maintaining these files?',
 cap_mg='Create a separate file for every employee. Save appointment letters, warnings, leave records there. If a dispute arises, you get proof instantly. Are you maintaining these files?')
