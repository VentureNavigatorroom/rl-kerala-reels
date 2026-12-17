# nri: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pvd140', 'gulf_returnee', 'A', 'beach', 'രണ്ട് വർഷം വിദേശത്ത്\nജോലി കഴിഞ്ഞു വന്നവർക്ക്\nഒരു ബിസിനസ് ലോൺ', [('A', 'wide', 'നിഖിലേ, രണ്ട് വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്ത് മടങ്ങി വന്നവർക്ക് NDPREM ലോൺ കിട്ടുമോ?'), ('V', 'V', 'ദിവ്യേ, അതിന് ഗൾഫിൽ നിന്ന് പാസ്പോർട്ടിൽ എക്സിറ്റ് അടിച്ച് വന്നവരാകണം എന്നുണ്ടോ?'), ('A', 'A', 'അതെ, വിദേശത്ത് നിന്ന് എന്നെന്നേക്കുമായി മടങ്ങി വന്നവർക്ക് ബാങ്കുകൾ വഴി ലോൺ നൽകുന്ന സ്കീമാണിത്.'), ('V', 'wide', 'കൃത്യമായി തിരിച്ചടയ്ക്കുന്നവർക്ക് പലിശ സബ്സിഡിയും ഇതിൽ കിട്ടാൻ സാധ്യതയുണ്ട്.')],
 'വിദേശത്ത് നിന്ന് മടങ്ങിയവർക്ക്\nഈ ലോൺ സഹായമാകും', topics.CTAS['nri'][1], theme='faq',
 cap_ml='രണ്ട് വർഷമെങ്കിലും വിദേശത്ത് ജോലി ചെയ്ത് സ്ഥിരമായി നാട്ടിൽ തിരിച്ചെത്തിയവർക്ക് NDPREM വഴി ലോൺ അപേക്ഷിക്കാം. ബാങ്കുകൾ വഴിയാണ് ഈ തുക നൽകുന്നത്. കൂടുതൽ അറിയണോ?',
 cap_en='Keralites who returned for good after at least 2 years abroad can apply for NDPREM loans through partner banks. Interest subsidies are available for timely repayment. Want to know more?',
 cap_mg='Randu varshamengilum videshath joli cheyth thirichu vannavarkku NDPREM vazhi loan edukkaam. Bankukal vazhiyaanu ithu nalkunnath. Kooduthal ariyanamo?')

duo('pvd141', 'returnee_loan', 'B', 'office', 'PMEGP ലോണും NORKA\nസബ്സിഡിയും ഒന്നിച്ച്\nകിട്ടുമോ?', [('A', 'wide', 'രാഹുലേ, പുതിയ കട തുടങ്ങാൻ PMEGP ലോണും NORKA സബ്സിഡിയും ഒന്നിച്ച് കിട്ടുമോ?'), ('V', 'V', 'നേഹ, ഇല്ല, ഒരു ബിസിനസ് യൂണിറ്റിന് ഒരു സർക്കാർ സബ്സിഡി മാത്രമേ കിട്ടുകയുള്ളൂ.'), ('A', 'A', 'അതായത് PMEGP എടുത്താൽ പിന്നെ മറ്റൊരു സ്കീമിൽ നിന്ന് ആനുകൂല്യം കിട്ടില്ല.'), ('V', 'wide', 'ഏത് സ്കീമാണ് നിങ്ങളുടെ ബിസിനസിന് ലാഭകരം എന്ന് ആദ്യം തന്നെ നോക്കണം.')],
 'ഒരു ബിസിനസിന്\nഒരു സബ്സിഡി മാത്രം', topics.CTAS['nri'][1], theme='crm',
 cap_ml='പുതിയ ബിസിനസ് തുടങ്ങുമ്പോൾ പലർക്കുമുള്ള സംശയമാണിത്. ഒരു യൂണിറ്റിന് ഒരു സർക്കാർ സബ്സിഡി മാത്രമേ ലഭിക്കൂ. ഏതാണ് നിങ്ങൾക്ക് അനുയോജ്യം എന്ന് പരിശോധിക്കൂ.',
 cap_en='You cannot claim two government subsidies for the same business unit. Choose between PMEGP or other schemes like NDPREM based on your project needs. Do you have questions?',
 cap_mg='Oru business unitinu oru sarkar subsidy mathrame kittu. PMEGP nallathano atho NORKA aano ennu aadyame theerumanikkuka. Ningalkku samshayam undo?')

duo('pvd142', 'nri_investing', 'B', 'rooftop', 'വിദേശത്തുള്ള സുഹൃത്ത്\nനിങ്ങളുടെ കമ്പനിയിൽ\nപണം മുടക്കിയാൽ', [('A', 'wide', 'ശ്യാമേ, നാട്ടിലെ കമ്പനിയിൽ ഷെയർ കൊടുത്ത് വിദേശത്ത് നിന്ന് ഫണ്ട് വാങ്ങിയാൽ RBI അറിയിക്കണോ?'), ('V', 'V', 'ആര്യേ, അതെ, FC-GPR എന്ന ഫോം വഴി ഷെയർ ഇഷ്യൂ ചെയ്ത് 30 ദിവസത്തിനുള്ളിൽ അറിയിക്കണം.'), ('A', 'A', 'ഇതൊക്കെ ചെയ്യാതിരുന്നാൽ പിന്നീട് വലിയ പിഴ അടയ്ക്കേണ്ടി വരുമെന്ന് കേട്ടിട്ടുണ്ട്.'), ('V', 'wide', 'FEMA നിയമങ്ങൾ കൃത്യമായി പാലിച്ചില്ലെങ്കിൽ കമ്പനിയുടെ ഭാവിയിൽ അത് തടസ്സമാകും.')],
 'വിദേശ ഫണ്ട് കിട്ടിയാൽ\nFC-GPR മറക്കരുത്', topics.CTAS['nri'][0], theme='new',
 cap_ml='നിങ്ങളുടെ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനിയിൽ വിദേശത്തുള്ള ഒരാൾ നിക്ഷേപം നടത്തിയാൽ 30 ദിവസത്തിനുള്ളിൽ FC-GPR ഫയൽ ചെയ്യണം. ഇത് FEMA നിയമങ്ങളുടെ ഭാഗമാണ്. നിങ്ങളുടെ കമ്പനിയിൽ NRI ഇൻവെസ്റ്റർ ഉണ്ടോ?',
 cap_en='If a non-resident invests in your company, you must file FC-GPR within 30 days of issuing shares. Compliance with FEMA is mandatory for foreign investments. Does your company have NRI investors?',
 cap_mg='Companyil videsha nikshepam vannal 30 divasathinnullil FC-GPR file cheyyannam. Ithu FEMA niyamaprakaram nirbandhamanu. Ningalkku NRI investor undo?')

duo('pvd143', 'family_business_nri', 'A', 'home', 'ഗൾഫിലുള്ള സഹോദരന്\nനാട്ടിലെ കമ്പനിയിലെ ഷെയർ\nവിൽക്കാൻ പറ്റുമോ?', [('A', 'wide', 'അരുണേ, നാട്ടിലെ കമ്പനിയിലെ എന്റെ ഷെയർ ദുബായിലുള്ള സഹോദരന് വിൽക്കാൻ പറ്റുമോ?'), ('V', 'V', 'സ്നേഹേ, വിൽക്കാം, പക്ഷേ ഷെയർ ട്രാൻസ്ഫർ കഴിഞ്ഞ് 60 ദിവസത്തിനുള്ളിൽ FC-TRS ഫയൽ ചെയ്യണം.'), ('A', 'A', 'ഇതിന് ബാങ്ക് വഴിയാണോ റിപ്പോർട്ട് ചെയ്യേണ്ടത് അതോ നേരിട്ടാണോ?'), ('V', 'wide', 'ബാങ്ക് വഴി RBI പോർട്ടലിലാണ് ഈ റിപ്പോർട്ട് നൽകേണ്ടത്, ഇത് കൃത്യസമയത്ത് ചെയ്യണം.')],
 'ഷെയർ കൈമാറ്റത്തിന്\nFC-TRS നിർബന്ധം', topics.CTAS['nri'][0], theme='faq',
 cap_ml='നിങ്ങളുടെ കമ്പനിയിലെ ഓഹരികൾ ഒരു വിദേശ മലയാളിക്ക് കൈമാറുകയാണെങ്കിൽ 60 ദിവസത്തിനുള്ളിൽ FC-TRS ഫയൽ ചെയ്തിരിക്കണം. ഇത് റിപ്പോർട്ട് ചെയ്യാൻ വൈകരുത്. ഈ വിവരം മറ്റുള്ളവരിലേക്ക് എത്തിക്കൂ.',
 cap_en='Transferring shares to a non-resident requires filing FC-TRS within 60 days. This must be reported through your bank to the RBI portal. Please share this with someone starting a business.',
 cap_mg='Share transfer cheythal 60 divasathinnullil FC-TRS file cheyyannam. Ithu bank vazhi RBI-ye ariyikkenda kaaryamanu. Share this with your friends.')

duo('pvd145', 'gulf_returnee', 'B', 'library', 'നാട്ടിൽ നിർമ്മാണ യൂണിറ്റ്\nതുടങ്ങാൻ PMEGP\nസഹായം കിട്ടുമോ?', [('A', 'wide', 'അനൂപേ, നാട്ടിൽ ഒരു മാനുഫാക്ചറിംഗ് യൂണിറ്റ് തുടങ്ങാൻ PMEGP വഴി ലോൺ കിട്ടുമോ?'), ('V', 'V', 'ഗ്രീഷ്മേ, പുതിയ യൂണിറ്റുകൾക്ക് മാത്രമേ PMEGP സബ്സിഡി കിട്ടുകയുള്ളൂ, പഴയതിന് കിട്ടില്ല.'), ('A', 'A', 'ഇതിന് വിദ്യാഭ്യാസ യോഗ്യത വല്ലതും മാനദണ്ഡമായി ഉണ്ടോ?'), ('V', 'wide', '10 ലക്ഷത്തിന് മുകളിലുള്ള പ്രോജക്ട് ആണെങ്കിൽ എട്ടാം ക്ലാസ് പാസായിരിക്കണം.')],
 'പുതിയ ബിസിനസിന്\nPMEGP സബ്സിഡി', topics.CTAS['nri'][0], theme='new',
 cap_ml='പുതിയ നിർമ്മാണ യൂണിറ്റുകൾ തുടങ്ങുന്നവർക്ക് PMEGP വഴി സബ്സിഡിക്ക് അർഹതയുണ്ട്. 10 ലക്ഷത്തിന് മുകളിലുള്ള പ്രോജക്റ്റുകൾക്ക് എട്ടാം ക്ലാസ് വിദ്യാഭ്യാസം നിർബന്ധമാണ്. നിങ്ങൾ പുതിയ ബിസിനസ് തുടങ്ങുകയാണോ?',
 cap_en='PMEGP offers subsidies for setting up new manufacturing units. For projects above 10 lakhs, passing class 8 is a mandatory requirement. Are you starting a new manufacturing unit?',
 cap_mg='Puthiya manufacturing unit thudangan PMEGP sahayikkum. 10 lakshathinu mukalilulla projectinu 8-am clash passayirikkanam. Ningal puthiya business thudangan povanu?')

duo('pvt146', 'nri_investing', 'A', 'beach', '3 കാര്യം:\nവിദേശ നിക്ഷേപമുള്ള\nകമ്പനികൾ ശ്രദ്ധിക്കാൻ', [('A', 'wide', 'നിഖിലേ, വിദേശത്തുള്ളവർക്ക് ഷെയർ കൊടുത്താൽ ശ്രദ്ധിക്കേണ്ട 3 കാര്യങ്ങൾ എന്തൊക്കെയാണ്?'), ('V', 'V', 'ദിവ്യേ, ആദ്യത്തേത് ഷെയർ ഇഷ്യൂ ചെയ്താൽ 30 ദിവസത്തിനുള്ളിൽ FC-GPR ഫയൽ ചെയ്യണം.'), ('A', 'A', 'രണ്ടാമത് ഷെയർ കൈമാറ്റം നടന്നാൽ 60 ദിവസത്തിനുള്ളിൽ FC-TRS ചെയ്യണം.'), ('V', 'wide', 'മൂന്നാമതായി എല്ലാ വർഷവും ജൂലൈ 15-നകം FLA റിട്ടേൺ സമർപ്പിക്കണം.')],
 'FEMA നിയമങ്ങൾ\nതെറ്റിക്കാതെ നോക്കാം', topics.CTAS['nri'][0], theme='tip',
 cap_ml='വിദേശ നിക്ഷേപമുള്ള കമ്പനികൾ FC-GPR, FC-TRS, FLA എന്നീ മൂന്ന് റിപ്പോർട്ടുകൾ കൃത്യസമയത്ത് നൽകണം. ഇത് വൈകിയാൽ വലിയ പിഴ വരാൻ സാധ്യതയുണ്ട്. നിങ്ങളുടെ കമ്പനിയിൽ ഈ ഫയലിംഗുകൾ നടക്കുന്നുണ്ടോ?',
 cap_en='Companies with foreign investment must track three key filings: FC-GPR, FC-TRS, and the annual FLA return. Missing these deadlines can lead to heavy penalties. Is your company compliant?',
 cap_mg='Videsha nikshepamulla companykal FC-GPR, FC-TRS, FLA ennee filings krithyamayi cheyyannam. Ithu vaikiyal pizha varan sadhyathayundu. Ningalude companyil ithu cheyyunnundo?')

