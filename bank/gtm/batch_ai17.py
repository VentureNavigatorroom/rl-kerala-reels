# gtm: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd113', 'first_customers', 'B', 'home', 'കച്ചവടത്തിന്\nആളെ വച്ചോ?', [('A', 'wide', 'അരുണേ, ആദ്യത്തെ ബിസിനസ് വിൽപ്പന സ്ഥാപകൻ തന്നെ നേരിട്ട് ചെയ്യണം.'), ('V', 'V', 'സ്നേഹേ, എന്തുകൊണ്ടാണ് ഓണർ തന്നെ ആദ്യം വിൽക്കുന്നത്?'), ('A', 'A', 'കസ്റ്റമറുടെ സംശയങ്ങൾ കേട്ട് മനസ്സിലാക്കി സ്ക്രിപ്റ്റ് ഉണ്ടാക്കാൻ.'), ('V', 'wide', 'അതിന് ശേഷമേ ടീമിനെ ഏൽപ്പിക്കാവൂ!')],
 'ആദ്യം നിങ്ങൾ വിൽക്കൂ\nപിന്നെ ടീമിനെ വയ്ക്കൂ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ആദ്യത്തെ കുറച്ച് വിൽപ്പനകൾ ഫൗണ്ടർ തന്നെ നേരിട്ട് ചെയ്യുന്നത് കസ്റ്റമറെ മനസ്സിലാക്കാൻ സഹായിക്കും. പിന്നീട് ഒരു സെയിൽസ് സ്ക്രിപ്റ്റ് ഉണ്ടാക്കി ടീമിനെ ഏൽപ്പിക്കാം. നിങ്ങളുടെ ആദ്യ കസ്റ്റമറെ എങ്ങനെ കിട്ടി?',
 cap_en='Founders should handle the first sales directly to understand customer objections. Then create a script and hire a team. How did you get your first customer?',
 cap_mg='Aadyathe kurachu vilppanakal founder thanne nerittu cheyyunnathu customerne manassilakkan sahayikkum. Pinnidu sales script undakki teame elppikkam. Ningalude aadya customerne engane kitti?')

duo('jmd114', 'd2c_launch', 'B', 'metro', 'എല്ലാ ചാനലിലും\nപരസ്യം വേണോ?', [('A', 'wide', 'കിരണേ, പുതിയ ഉൽപ്പന്നത്തിന്റെ വിപണനത്തിന് ഒരു ചാനൽ ആദ്യം ടെസ്റ്റ് ചെയ്യാം.'), ('V', 'V', 'അഞ്ജലീ, വാട്സാപ്പും ഇൻസ്റ്റാഗ്രാമും ഒരുമിച്ച് വേണ്ടേ?'), ('A', 'A', 'ഏതാണോ കൂടുതൽ അനുയോജ്യം അത് ആദ്യം ഉപയോഗിച്ച് നോക്കാം.'), ('V', 'wide', 'വിജയിക്കുന്ന വഴിയിൽ മാത്രം ശ്രദ്ധിക്കൂ!')],
 'ഒരു വഴിയിൽ തുടങ്ങൂ\nതുടർന്ന് വളരൂ', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='എല്ലാ വിപണന വഴികളിലും ഒരേസമയം പണം മുടക്കാതിരിക്കുക. ഒരു പ്രധാന ചാനൽ ടെസ്റ്റ് ചെയ്ത് വിജയിച്ച ശേഷം അടുത്തതിലേക്ക് കടക്കുക. നിങ്ങളുടെ പ്രധാന മാർക്കറ്റിംഗ് ചാനൽ ഏതാണ്?',
 cap_en='Test one marketing channel first before spending on all channels at once. Focus on what works and then scale. Which is your main marketing channel?',
 cap_mg='Ella marketing vazhikalilum oresamayam panam mudakkathirikkuka. Oru pradhana channel test cheythu vijayicha shesham aduthathilekku kadakkuka. Ningalude pradhana marketing channel ethanu?')

duo('jmd116', 'first_customers', 'B', 'beach', 'ലാഭമില്ലാത്ത\nവിപണന രീതികൾ', [('A', 'wide', 'നിഖിലേ, പുതിയ കസ്റ്റമറെ പിടിക്കാൻ ചെലവാക്കുന്ന തുക ട്രാക്ക് ചെയ്യുന്നുണ്ടോ?'), ('V', 'V', 'ദിവ്യേ, കിട്ടുന്ന വരുമാനത്തേക്കാൾ കൂടുതലായാൽ എന്ത് ചെയ്യണം?'), ('A', 'A', 'ലാഭം തരാത്ത വിപണന വഴികൾ ഉടൻ തന്നെ നിർത്തണം.'), ('V', 'wide', 'കൃത്യമായ കണക്ക് ബിസിനസിനെ രക്ഷിക്കും!')],
 'കണക്കുകൾ നോക്കൂ\nനഷ്ടം ഒഴിവാക്കൂ', topics.CTAS['gtm'][1], theme='new',
 cap_ml='ഓരോ കസ്റ്റമറെയും നേടാൻ ചെലവാക്കുന്ന തുകയും അവരിൽ നിന്ന് ലഭിക്കുന്ന ലാഭവും ട്രാക്ക് ചെയ്യുക. നഷ്ടമുണ്ടാക്കുന്ന പരസ്യ വഴികൾ ഒഴിവാക്കാം. വിപണന ചെലവുകൾ നിങ്ങൾ പരിശോധിക്കാറുണ്ടോ?',
 cap_en="Track customer acquisition costs against customer lifetime value. Stop channels that don't pay back. Do you audit your marketing channels regularly?",
 cap_mg='Oro customerneyum nedan chelavaakkunna thukayum avaril ninnoo labhavum track cheyyuka. Nashtamundakkunna ad vazhikal ozhivakkam. Marketing chelavukal ningal parishodikkarundo?')

