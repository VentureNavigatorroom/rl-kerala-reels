# pod: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('syd020', 'first_time_founder', 'B', 'office', 'സ്റ്റാർട്ടപ്പ് കഥ പറയാൻ ആളുകൾ\nഅന്വേഷിക്കുന്നു', [('A', 'wide', 'രാഹുലേ, നിങ്ങളുടെ ബിസിനസ്സ് കഥ മറ്റുള്ളവരിലേക്ക് എത്തിക്കാൻ ആഗ്രഹമുണ്ടോ?'), ('V', 'V', 'നേഹ, ഇത് പറയാൻ എവിടെയാണ് അവസരം ലഭിക്കുക?'), ('A', 'A', 'ടീം ഓരോ കഥയും നേരിട്ട് വായിച്ച് മികച്ചവ തിരഞ്ഞെടുക്കുന്നു.'), ('V', 'wide', 'പോഡ്കാസ്റ്റിൽ നിങ്ങളുടെ സ്റ്റാർട്ടപ്പ് കഥയും അവതരിപ്പിക്കാം.')],
 'കഥ പങ്കിടാം\nവിജയം നേടാം', topics.CTAS['pod'][0], theme='crm',
 cap_ml='നിങ്ങളുടെ ബിസിനസ്സ് കഥ ഞങ്ങളുടെ പോഡ്കാസ്റ്റിലൂടെ പങ്കിടാം. വിശദാംശങ്ങൾ അയക്കൂ, മികച്ച സ്റ്റാർട്ടപ്പുകൾക്ക് അവസരം ലഭിക്കും. ഈ സംരംഭം ഇന്ന് തന്നെ തുടങ്ങാൻ ആരാണ് നിങ്ങളുടെ കൂടെയുള്ളത്?',
 cap_en='Share your startup story through our podcast platform. Send your details and get featured. Who is starting this journey with you?',
 cap_mg='Ningalude business katha podcast-il parayoo. Details aayakkuka, thiranj edukappettaal feature cheyyum. Aarude koodeyaanu ee sambhramam thudangunathu?')

duo('syd021', 'small_town_founder', 'A', 'library', 'പോഡ്കാസ്റ്റിൽ വരാൻ പൈസ\nനൽകേണ്ടതുണ്ടോ?', [('A', 'wide', 'അനൂപേ, പല പുതിയ സംരംഭകരുടെയും വലിയൊരു സംശയമാണിത്.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഈ സേവനത്തിന് യാതൊരുവിധ പണവും ഈടാക്കുന്നില്ല.'), ('A', 'A', 'ഇത് সম্পੂർണ്ണമായും സൗജന്യമായ ഒരു അവസരമാണ്.'), ('V', 'wide', 'താല്പര്യമുള്ളവർക്ക് വിവരങ്ങൾ അയച്ച് പങ്കെടുക്കാം.')],
 'സൗജന്യ അവസരം\nകഥ പങ്കിടാം', topics.CTAS['pod'][0], theme='new',
 cap_ml='പോഡ്കാസ്റ്റിൽ പങ്കെടുക്കാൻ പണം നൽകേണ്ടതില്ല. ഇത് പൂർണ്ണമായും സൗജന്യമാണ്. ഈ വിവരം ആർക്കാണ് അയച്ചുകൊടുക്കേണ്ടത്?',
 cap_en='No payment is needed to join our podcast. It is completely free. Who should you forward this message to?',
 cap_mg='Podcast-il varan panam nalkendathilla. Ithu mukshyamayum free aanu. Ee vivaram yaarukku aanu anuppuka?')

duo('syd023', 'first_time_founder', 'B', 'metro', 'ആരാണ് നിങ്ങളുടെ ബിസിനസ്സ് കഥ\nപരിശോധിക്കുന്നത്?', [('A', 'wide', 'കിരണേ, ഈ സംശയം പല പുതിയ സംരംഭകരുടെയും മനസ്സിലുണ്ട്.'), ('V', 'V', 'അഞ്ജലീ, ഞങ്ങളുടെ വിദഗ്ദ്ധ ടീം തന്നെയാണ് ഓരോ സന്ദേശവും പരിശോധിക്കുന്നത്.'), ('A', 'A', 'ഏറ്റവും കൗതുകകരമായ കഥകൾ കണ്ടെത്തി തിരഞ്ഞെടുക്കുന്നു.'), ('V', 'wide', 'നിങ്ങളുടെ കഠിനാധ്വാനം മറ്റുള്ളവരിലേക്ക് എത്തട്ടെ.')],
 'കഥകൾ അയക്കൂ\nവിജയം പങ്കിടൂ', topics.CTAS['pod'][0], theme='faq',
 cap_ml='ഞങ്ങളുടെ ടീം നിങ്ങളുടെ കഥകൾ നേരിട്ട് വിലയിരുത്തുന്നു. മികച്ച സംരംഭകർക്ക് പോഡ്കാസ്റ്റിൽ അവസരം ലഭിക്കും. ഈ സംരംഭക സുഹൃത്തിന് ഈ വീഡിയോ അയക്കൂ.',
 cap_en='Our team reviews your stories directly. Great founders get featured on the podcast. Send this to your entrepreneurial friend.',
 cap_mg='Njangalude team ningalude katha parishodikkunnu. Mitta sambhramakarkku opportunity kittum. Ee post friendinu anuppuka.')

duo('syd024', 'comeback_founder', 'A', 'home', 'ഏതൊക്കെ വിവരങ്ങൾ സന്ദേശത്തിൽ\nഉൾപ്പെടുത്തണം?', [('A', 'wide', 'അരുണേ, ബിസിനസ്സ് കഥ അയക്കുമ്പോൾ ചില കാര്യങ്ങൾ നിർബന്ധമാണ്.'), ('V', 'V', 'സ്നേഹേ, വാട്സാപ്പ് നമ്പറും ഇമെയിലും കൃത്യമായി നൽകുക.'), ('A', 'A', 'നിങ്ങൾ എന്താണ് നിർമ്മിക്കുന്നത് എന്ന് വ്യക്തമാക്കണം.'), ('V', 'wide', 'പഠിച്ച പാഠങ്ങളും കഠിനമായ നിമിഷങ്ങളും എഴുതുക.')],
 'വിവരങ്ങൾ നൽകൂ\nകഥ പറയൂ', topics.CTAS['pod'][0], theme='new',
 cap_ml='കഥ അയക്കുമ്പോൾ വാട്സാപ്പ് നമ്പറും മറ്റ് വിവരങ്ങളും ചേർക്കാൻ മറക്കരുത്. നിങ്ങളുടെ ബിസിനസ്സ് യാത്ര മറ്റുള്ളവർ അറിയട്ടെ. ഈ വിവരം ആർക്കാണ് അയക്കേണ്ടത്?',
 cap_en="Don't forget to include your WhatsApp number and details when sending the story. Let others know your journey. Who needs this?",
 cap_mg='Katha ayakkumbol WhatsApp numberum detailsum marakkathe cheyyuka. Ee vivaram aarkku aanu anuppuka?')
