# deck batch04.py (2 Dec, 12:17 slot): stage decks, cover email, problem, business model and market slides. Invented names and numbers. Never promise funding, selection, a grant or any result.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
CTA_PITCHDECK, CTA_DECK = topics.CTA_PITCHDECK, topics.CTA_DECK

duo('dkd110', 'first_raise_deck', 'A', 'library', 'ഒരു വർഷം മുമ്പത്തെ\nഡെക്ക് തന്നെ\nവീണ്ടും അയച്ചു', [('A', 'wide', 'അനൂപേ, കഴിഞ്ഞ വർഷത്തെ ഡെക്ക് തന്നെ ഈ റൗണ്ടിനും അയച്ചു. കുഴപ്പമുണ്ടോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, അന്ന് ഐഡിയയും ടീമുമായിരുന്നു. ഇന്ന് നിങ്ങൾക്ക് പണം തരുന്ന കസ്റ്റമർമാരുണ്ട്.'), ('A', 'A', 'അപ്പോൾ എന്ത് മാറണം?'), ('V', 'V', 'ആദ്യ ഘട്ടത്തിൽ പ്രശ്നവും ടീമും. പിന്നീട് വിൽപ്പന, തിരിച്ചുവരുന്ന കസ്റ്റമർ, പണത്തിന്റെ കണക്ക്.'), ('A', 'wide', 'അപ്പോൾ ഓരോ റൗണ്ടിലും വാഗ്ദാനത്തിന്റെ സ്ഥാനത്ത് തെളിവ്.'), ('V', 'wide', 'വളരുമ്പോൾ ഡെക്കും വളരണം.')],
 'വളരുമ്പോൾ\nഡെക്കും വളരണം', CTA_DECK, theme='faq',
 cap_ml='ആദ്യ ഘട്ടത്തിലെ ഡെക്ക് പ്രശ്നവും ടീമും ഐഡിയയും കാണിക്കും; പിന്നീടുള്ള റൗണ്ടുകളിൽ പണം തരുന്ന കസ്റ്റമർമാർ, വിൽപ്പന, തിരിച്ചുവരുന്നവർ പോലുള്ള തെളിവ് വേണം. പഴയ ഡെക്ക് അതേപടി അയക്കരുത്. നിങ്ങളുടെ ഡെക്ക് എന്ന് പുതുക്കി?',
 cap_en='An early-stage deck shows the problem, the team and the idea; later rounds need proof such as paying customers, sales and repeat buyers. Don’t resend last year’s deck as it is. When did you last update yours?',
 cap_mg='Aadya ghattatthile deck prashnavum teamum ideayum kaanikkum; pinneedulla roundukalil panam tharunna customermaar, vilppana, thiricchuvarunnavar polulla theliv venam. Pazhaya deck atheppadi ayakkaruthu. Ningalude deck ennu puthukki?')

duo('dkd114', 'first_raise_deck', 'A', 'beach', 'ഡെക്ക് അയച്ച മെയിലിൽ\nഫയൽ മാത്രം.\nഒരു വരി പോലുമില്ല', [('A', 'wide', 'നിഖിലേ, ഇൻവെസ്റ്റർക്ക് ഡെക്ക് അയച്ചു. മെയിലിൽ ഒന്നും എഴുതിയില്ല, ഫയൽ മാത്രം.'), ('V', 'V', 'ദിവ്യേ, ആ മെയിലാണ് ആദ്യം വായിക്കുന്നത്. അത് കണ്ടിട്ടാണ് ഫയൽ തുറക്കണോ എന്ന് തീരുമാനിക്കുന്നത്.'), ('A', 'A', 'എത്ര നീളം വേണം?'), ('V', 'V', 'അഞ്ച് വരി. നിങ്ങൾ ആര്, ഒരു വരിയിൽ ബിസിനസ്, ഇതുവരെയുള്ള ഒരു തെളിവ്, എന്ത് ചോദിക്കുന്നു, ഒരു മീറ്റിംഗ്.'), ('A', 'wide', 'ഫയലിന്റെ പേരിലും കമ്പനിയുടെ പേര് ഇടാം.'), ('V', 'wide', 'മെയിൽ തുറപ്പിക്കും, ഡെക്ക് പിടിച്ചുനിർത്തും.')],
 'മെയിൽ തുറപ്പിക്കും,\nഡെക്ക് പിടിച്ചുനിർത്തും', CTA_DECK, theme='faq',
 cap_ml='ഡെക്ക് അയക്കുന്ന മെയിലാണ് ആദ്യം വായിക്കുന്നത്: നിങ്ങൾ ആര്, ഒരു വരിയിൽ ബിസിനസ്, ഇതുവരെയുള്ള ഒരു തെളിവ്, എന്ത് ചോദിക്കുന്നു, ഒരു മീറ്റിംഗ് അഭ്യർത്ഥന. അഞ്ച് വരി മതി. നിങ്ങളുടെ മെയിലിൽ ഇതുണ്ടോ?',
 cap_en='The email that carries your deck is read first: who you are, the business in one line, one piece of proof so far, the ask and a request to meet. Five lines is enough. Does your email have these?',
 cap_mg='Deck ayakkunna mailaanu aadyam vaayikkunnathu: ningal aaru, oru variyil business, ithuvareyulla oru theliv, enthu chodikkunnu, oru meeting abhyarthana. Anchu vari mathi. Ningalude mailil ithundo?')

duo('dkd115', 'demo_day', 'B', 'gym', 'പ്രോബ്ലം സ്ലൈഡ്:\n"ഇന്ത്യയിലെ\nവ്യവസായം തകർന്നു"', [('A', 'wide', 'ജസ്റ്റിനേ, പ്രശ്നത്തിന്റെ സ്ലൈഡിൽ മുഴുവൻ വ്യവസായവും തകർന്നു എന്ന് എഴുതി.'), ('V', 'V', 'റിയേ, അത്ര വലുതായാൽ ആർക്കും തൊടാൻ പറ്റില്ല. ഒരാളുടെ ഒരു ദിവസം പറയൂ.'), ('A', 'A', 'ഉദാഹരണം?'), ('V', 'V', 'ഫിസിയോ ക്ലിനിക്കിലെ റിസപ്ഷനിസ്റ്റ് ദിവസവും നാൽപ്പത് കോൾ എടുത്ത് ബുക്കിംഗ് എഴുതുന്നു. അതാണ് വേദന.'), ('A', 'wide', 'അപ്പോൾ ഒരു മുഖം, ഒരു വേദന, പിന്നെ പരിഹാരം.'), ('V', 'wide', 'ഒരാളുടെ വേദന എല്ലാവർക്കും മനസ്സിലാകും.')],
 'ഒരാളുടെ വേദന\nഎല്ലാവർക്കും മനസ്സിലാകും', CTA_PITCHDECK, theme='new',
 cap_ml='പ്രശ്നത്തിന്റെ സ്ലൈഡിൽ "വ്യവസായം മുഴുവൻ തകർന്നു" പോലുള്ള വലിയ വാക്കുകളേക്കാൾ നല്ലത് ഒരു യഥാർത്ഥ ആളുടെ ഒരു ദിവസത്തെ പ്രശ്നമാണ്. കേൾക്കുന്നവർക്ക് ഉടനെ മനസ്സിലാകും. നിങ്ങളുടെ കസ്റ്റമറുടെ വേദന ഒരു വരിയിൽ എന്താണ്?',
 cap_en='On the problem slide, one real person’s daily pain works better than "the whole industry is broken". Listeners get it at once. What is your customer’s pain in one line?',
 cap_mg='Prashnatthinte slideil "vyavasaayam muzhuvan thakarnnu" polulla valiya vaakkukalekkaal nallathu oru yathaartha aalude oru divasatthe prashnamaanu. Kelkkunnavarkku udane manassilaakum. Ningalude customerude vedana oru variyil enthaanu?')

duo('dkd116', 'first_raise_deck', 'A', 'home', 'ഇൻവെസ്റ്റർ:\n"ആര്, എപ്പോൾ\nപണം തരും?"', [('A', 'wide', 'അരുണേ, ബിസിനസ് മോഡൽ സ്ലൈഡിൽ ആപ്പ് ഫ്രീ എന്ന് മാത്രം. ഇൻവെസ്റ്റർ ചോദിച്ചു, പണം എവിടെ നിന്ന്?'), ('V', 'V', 'സ്നേഹേ, ബിസിനസ് മോഡൽ എന്നാൽ പണം എങ്ങനെ വരുന്നു എന്ന്. മൂന്ന് ചോദ്യം.'), ('A', 'A', 'ഏതൊക്കെ?'), ('V', 'V', 'ആര് പണം തരും, എന്തിന്, എത്ര ഇടവിട്ട്. ഉപയോഗിക്കുന്നയാളും പണം തരുന്നയാളും വേറെയാകാം.'), ('A', 'wide', 'ഞങ്ങളുടെ കാര്യത്തിൽ പണം തരുന്നത് സ്കൂളുകളാണ്, കുട്ടികളല്ല.'), ('V', 'wide', 'ഉപയോഗിക്കുന്നവനല്ല, പണം തരുന്നവനാണ് മോഡൽ.')],
 'പണം തരുന്നവനാണ്\nമോഡൽ', CTA_DECK, theme='faq',
 cap_ml='ബിസിനസ് മോഡൽ സ്ലൈഡ് മൂന്ന് ചോദ്യങ്ങൾക്ക് ഉത്തരം നൽകണം: ആര് പണം തരും, എന്തിന്, എത്ര ഇടവിട്ട്. ഉപയോഗിക്കുന്നയാളും പണം തരുന്നയാളും വേറെയാകാം. നിങ്ങളുടെ ബിസിനസിൽ പണം തരുന്നത് ആരാണ്?',
 cap_en='The business model slide answers three questions: who pays, for what, and how often. The user and the payer can be different people. Who pays in your business?',
 cap_mg='Business model slide moonnu chodyangalkku uttharam nalkanam: aaru panam tharum, enthinu, ethra idavittu. Upayogikkunnayaalum panam tharunnayaalum vereyaakaam. Ningalude businessil panam tharunnathu aaraanu?')

duo('dkd117', 'first_raise_deck', 'B', 'metro', 'മാർക്കറ്റ് സ്ലൈഡിൽ\nഇന്റർനെറ്റിലെ\nഒരു വലിയ അക്കം', [('A', 'wide', 'കിരണേ, മാർക്കറ്റ് സ്ലൈഡിൽ നെറ്റിൽ കണ്ട ഒരു വലിയ അക്കം ഇട്ടു. ഇൻവെസ്റ്റർ ചിരിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, അത് മുകളിൽ നിന്ന് താഴേക്കുള്ള കണക്കാണ്. താഴെ നിന്ന് തുടങ്ങൂ.'), ('A', 'A', 'അതെങ്ങനെ?'), ('V', 'V', 'നിങ്ങൾക്ക് എത്താൻ പറ്റുന്ന കസ്റ്റമർമാർ എത്ര, ഓരോരുത്തരും ഒരു വർഷം എത്ര ചെലവാക്കും. ഗുണിക്കുക.'), ('A', 'wide', 'ജില്ലയിലെ ഡെന്റൽ ക്ലിനിക്കുകൾ എണ്ണി തുടങ്ങാം.'), ('V', 'wide', 'എണ്ണാവുന്ന മാർക്കറ്റാണ് വിശ്വസിക്കാവുന്നത്.')],
 'എണ്ണാവുന്ന മാർക്കറ്റാണ്\nവിശ്വസിക്കാവുന്നത്', CTA_PITCHDECK, theme='faq',
 cap_ml='മാർക്കറ്റ് സൈസ് താഴെ നിന്ന് കണക്കാക്കുക: നിങ്ങൾക്ക് എത്താൻ പറ്റുന്ന കസ്റ്റമർമാരുടെ എണ്ണം ഗുണിക്കണം ഓരോരുത്തരും ഒരു വർഷം ചെലവാക്കുന്നത്. ഇന്റർനെറ്റിലെ ഒരു വലിയ അക്കത്തേക്കാൾ വിശ്വസിക്കാവുന്നത് ഇതാണ്. നിങ്ങൾ എങ്ങനെയാണ് കണക്കാക്കിയത്?',
 cap_en='Work out market size bottom-up: the number of customers you can actually reach times what each spends a year. It is far more believable than a big number from the internet. How did you work out yours?',
 cap_mg='Market size thaazhe ninnu kanakkaakkuka: ningalkku etthaan pattunna customermaarude ennam gunikkanam oroorutharum oru varsham chelavaakkunnathu. Internetile oru valiya akkatthekkaal vishwasikkaavunnathu ithaanu. Ningal engane aanu kanakkaakkiyathu?')
