# gtm: written by a free AI (groq / qwen/qwen3.8-27b) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('jmd039', 'first_customers', 'A', 'home', 'ആദ്യ കസ്റ്റമർ ആരാ?', [('A', 'wide', 'അരുണേ, എല്ലാവർക്കും വിൽക്കാൻ പദ്ധതിയാണ്. ആരാണ് ആദ്യം വാങ്ങേണ്ടത്?'), ('V', 'V', 'സ്നേഹേ, ഒരു നിക്കേ വെറും ഒരു പ്രബ്ലം. അത് മാത്രം പരിഹരിക്കണം.'), ('A', 'A', 'ആദ്യം ഒരു നഗരം മാത്രം. ഒരു ചാനൽ മാത്രം പരീക്ഷിക്കണം.'), ('V', 'wide', 'വിപണി മുഴുവൻ ഒരേസമയം ആളില്ല. ചെറുതാകണം.')],
 'ഒരു നിക്കേ. \nഒരു പ്രശ്നം.', topics.CTAS['gtm'][0], theme='crm',
 cap_ml="പലർക്കും ആദ്യത്തെ പിഴവ് 'എല്ലാവർക്കും വിൽക്കാം' എന്ന ചിന്തയാണ്. ഒരു സ്പെസിഫിക് ആൾ, ഒരു പ്രശ്നം, ഒരു സ്ഥലം മാത്രം മതി. നിങ്ങളുടെ ആദ്യ കസ്റ്റമർ ആര്?",
 cap_en='Most fail by trying to sell to everyone first. Pick one specific person, one problem, and one place. Who is your first customer?',
 cap_mg='Madhyan pizha ellavarukkum vilakkanum. One niche, one problem, one city. Ningen auruk customer aar?')

duo('jmt041', 'first_customers', 'B', 'gym', '3 കാര്യം: ആദ്യ വിൽപ്പന', [('A', 'wide', 'ജസ്റ്റിനേ, 1. ആദ്യം ഫൗണ്ടർ സ്വയം വിൽക്കണം. സാഫ്റ്റ് ചെയ്യാൻ പഠിക്കണം.'), ('V', 'V', 'റിയാ, 2. കസ്റ്റമർ ചോദിക്കുന്ന ചോദ്യങ്ങൾ എഴുതി വെക്കണം.'), ('A', 'A', '3. അത് ഇഴച്ച് ഒരു സെയിൽസ് സ്ക്രിപ്റ്റ് ഉണ്ടാക്കണം.'), ('V', 'wide', 'അതിന് ശേഷം മാത്രം ടീമിനെ സെയിൽസിന് അയയ്ക്കണം.')],
 'ഫൗണ്ടർ വിൽക്കണം. \nഅതിലുള്ള പാഠം.', topics.CTAS['gtm'][0], theme='tip',
 cap_ml='ആദ്യ വിൽപ്പനകൾ ഫൗണ്ടർ സ്വയം ചെയ്യണം. കസ്റ്റമർ ചോദ്യങ്ങൾ ശേഖരിച്ച് സ്ക്രിപ്റ്റ് തയ്യാറാക്കിയാൽ മാത്രം ടീം കാര്യക്ഷമമായി വിൽക്കാൻ സാധിക്കും. നിങ്ങളുടെ ആദ്യ സെയിൽസ് കോൾ എങ്ങനെ മതി?',
 cap_en='Founders should make the first sales. Record customer questions to build a script. How did your first call go?',
 cap_mg='Founder first sales cheyyan. Customer questions ezhuthi shakrichu script teyaraakku. Ningen first sale call engane?')

duo('jmd042', 'd2c_launch', 'B', 'beach', 'ഈ വീഡിയോ അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'നിഖിലേ, അവൻ സ്വന്തം കട തുറക്കാൻ ഒരുങ്ങുന്നു. പക്ഷേ ആരെയും അറിയില്ല.'), ('V', 'V', 'ദിവ്യേ, ആദ്യം ഒരു ചാനൽ മാത്രം. അതിൽ ശ്രദ്ധ കെന്ദ്രീകരിക്കണം.'), ('A', 'A', 'എല്ലാ ചാനലും ഒരേസമയം. ഫോക്കസ് ഇല്ലാതെ ഫേൽ ചെയ്യും.'), ('V', 'wide', 'ഒരു സ്പോട്ടിൽ വണക്കമില്ലാതെ വിജയിക്കില്ല.')],
 'കട തുറക്കുന്ന \nസഹോദരനേ, അയക്കൂ.', topics.CTAS['gtm'][1], theme='crm',
 cap_ml='ഒരു സ്ഥലത്ത് തുടങ്ങി ആദ്യം വിജയിച്ചാൽ മാത്രം വലുതാകാം. എല്ലാ ചാനലിൽ ഒരേസമയം ശ്രദ്ധിച്ചാൽ ഫയലും. നിങ്ങളുടെ കട തുറക്കുന്ന സഹോദരനോട് ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='Start in one place to win first. Spreading thin across channels leads to failure. Send this to your brother who is opening a shop.',
 cap_mg='One place-il start cheythu win cheyyan. Channel all spread cheyuth fail. Ningalude kad thurakkaan brother-odu ith ayachu koduku.')

