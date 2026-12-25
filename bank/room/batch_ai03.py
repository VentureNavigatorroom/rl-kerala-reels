# room: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('rmd017', 'investor_ready', 'A', 'gym', 'ഷെയർ സർട്ടിഫിക്കറ്റ്\nകയ്യിലുണ്ടോ?', [('A', 'wide', 'ജസ്റ്റിനേ, ഇൻവെസ്റ്റർ ചോദിച്ച ഷെയർ സർട്ടിഫിക്കറ്റ് കയ്യിലില്ല, എവിടെയോ വെച്ച് മറന്നു.'), ('V', 'V', 'റിയാ, അത് ഉടനെ തന്നെ സംഘടിപ്പിക്കേണ്ടി വരുമല്ലോ?'), ('A', 'A', 'ഇതൊക്കെ ഓരോ സമയത്ത് തപ്പി നടക്കുന്നത് വലിയ തലവേദനയാണ്.'), ('V', 'wide', 'മാസം 199 രൂപയുടെ ഈ റൂമിൽ എല്ലാം റെഡിയായി വെക്കാം.')],
 'ഫയലുകൾ റെഡി\nതലവേദന ഒഴിവാക്കാം', topics.CTAS['room'][0], theme='crm',
 cap_ml='ഇൻവെസ്റ്റർമാർ ചോദിക്കുന്ന രേഖകൾ പെട്ടെന്ന് നൽകാൻ കഴിഞ്ഞില്ലെങ്കിൽ അത് ബിസിനസ്സിനെ ബാധിക്കും. നിങ്ങളുടെ എല്ലാ സർട്ടിഫിക്കറ്റുകളും ഒരിടത്ത് സുരക്ഷിതമാക്കൂ. നിങ്ങൾക്ക് ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en="If you can't provide the documents requested by investors quickly, it will affect the business. Secure all your certificates in one place. Do you want to know more about this?",
 cap_mg='Investormar chodhikkunna rekha pettannu nalkan kazhinjillenkil athu businessine baadhikkum. Ningalude ella certificatukalum oridathu surakshithamaakkoo. Ningalkku ithinekkurichu kooduthal ariyano?')
