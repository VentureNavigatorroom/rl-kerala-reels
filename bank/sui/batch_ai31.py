# sui: written by a free AI (gemini / gemini-3.5-flash) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('ud220', 'tech_founder', 'B', 'office', 'DPIIT കിട്ടിയാൽ\nടാക്സ് ഇളവ്\nതനിയെ വരുമോ?', [('A', 'wide', 'രാഹുലേ, സ്റ്റാർട്ടപ്പ് ഇന്ത്യ DPIIT രജിസ്ട്രേഷൻ കിട്ടിയാൽ ടാക്സ് ഒഴിവ് തനിയെ കിട്ടില്ല.'), ('V', 'V', 'നേഹ, അതെന്താ അങ്ങനെ? അത് സർട്ടിഫിക്കറ്റിൽ ഉണ്ടാവില്ലേ?'), ('A', 'A', 'ഇൻകം ടാക്സ് ബോർഡിന്റെ പ്രത്യേക അനുമതി ഇതിനായി വേറെ അപേക്ഷിക്കണം.'), ('V', 'wide', 'രണ്ട് അപേക്ഷകളും തമ്മിൽ മാറിപ്പോകരുത്.')],
 'അപേക്ഷ രണ്ടാണ്\nതെറ്റിദ്ധരിക്കരുത്', topics.CTAS['sui'][1], theme='faq',
 cap_ml='DPIIT രജിസ്ട്രേഷൻ കിട്ടിയ ഉടൻ ടാക്സ് ഒഴിവ് ലഭിക്കില്ല. അതിനായി ഇൻകം ടാക്സ് അഥവാ ഐഎംബി വഴി വേറെ അപേക്ഷ സമർപ്പിക്കേണ്ടതുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ?',
 cap_en='DPIIT recognition does not automatically give tax exemption. You must apply separately for tax benefits. Have questions about startup registration?',
 cap_mg='DPIIT registration kittiyaal udan tax ilavu kittilla. Athinayi prathyeka apeksha nalkanam. Ningalude doubts commentil chothikkoo?')

duo('ud221', 'traditional_innovator', 'A', 'metro', 'DPIIT കിട്ടാൻ\nകമ്പനിക്ക് എത്ര\nപഴക്കമാകാം?', [('A', 'wide', 'കിരണേ, DPIIT സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തിന് കമ്പനി തുടങ്ങി 10 വർഷം വരെ സമയം കിട്ടും.'), ('V', 'V', 'അഞ്ജലീ, ഡീപ് ടെക് കമ്പനികൾക്ക് കൂടുതൽ സമയം ഉണ്ടോ?'), ('A', 'A', 'ഡീപ് ടെക് കമ്പനികൾക്ക് 20 വർഷം വരെ കാലാവധി ഉണ്ട്.'), ('V', 'wide', 'നിങ്ങളുടെ കമ്പനിയുടെ തരം കൃത്യമായി നോക്കൂ.')],
 'കമ്പനി തരം\nകൃത്യമായി മനസ്സിലാക്കൂ', topics.CTAS['sui'][1], theme='faq',
 cap_ml='കമ്പനി തുടങ്ങി പത്ത് വർഷം വരെ DPIIT അപേക്ഷിക്കാം. ഡീപ് ടെക് കമ്പനികൾക്ക് ഇരുപത് വർഷം വരെ കാലാവധിയുണ്ട്. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റിൽ ചോദിക്കൂ?',
 cap_en='Companies can apply for DPIIT recognition up to 10 years from incorporation. Deep tech firms get up to 20 years. What is your startup category?',
 cap_mg='Company thudangi 10 varsham vare DPIIT apekshikkam. Deep tech firmedkk 20 varsham undu. Ningalude doubts commentil chothikkoo?')

duo('ud223', 'investor_ready', 'B', 'rooftop', 'പേറ്റന്റും ട്രേഡ്മാർക്കും\nഎളുപ്പമാക്കാൻ ഒരു\nവഴി', [('A', 'wide', 'ശ്യാമേ, DPIIT അംഗീകാരം ഉണ്ടെങ്കിൽ പേറ്റന്റ് ട്രേഡ്മാർക്ക് ഇളവുകൾ ലഭിക്കും.'), ('V', 'V', 'ആര്യേ, എത്ര ശതമാനം വരെ ആനുകൂല്യം കിട്ടും?'), ('A', 'A', 'പേറ്റന്റിന് 80 ശതമാനവും ട്രേഡ്മാർക്കിന് 50 ശതമാനവും ഇളവ് ലഭിക്കും.'), ('V', 'wide', 'ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ ഇത് സഹായിക്കും.')],
 'ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ\nDPIIT എടുക്കൂ', topics.CTAS['sui'][1], theme='crm',
 cap_ml='DPIIT സർട്ടിഫിക്കറ്റ് ഉള്ളവർക്ക് പേറ്റന്റിനും ട്രേഡ്മാർക്കിനും വൻ ഇളവുകളും വേഗത്തിലുള്ള പരിശോധനയും ലഭിക്കും. നിങ്ങളുടെ ബ്രാൻഡ് സുരക്ഷിതമാക്കാൻ താല്പര്യമുണ്ടോ?',
 cap_en='DPIIT recognised startups get 80 percent rebate on patents and 50 percent on trademark filings. Want to secure your startup brand?',
 cap_mg='DPIIT recognition ullavarkku patent trademark filingil valiya ilavukal kittum. Brand secure aakkan ulla doubtukal chothikkoo?')

duo('ud224', 'grant_seeker', 'A', 'home', 'സാധാരണ ബിസിനസിന്\nDPIIT അംഗീകാരം\nകിട്ടുമോ?', [('A', 'wide', 'അരുണേ, DPIIT സ്റ്റാർട്ടപ്പ് രജിസ്ട്രേഷന് ഇന്നൊവേഷൻ അല്ലെങ്കിൽ സ്കേലബിലിറ്റി വേണം.'), ('V', 'V', 'സ്നേഹേ, സാധാ ബിസിനസ് ആണെങ്കിൽ അപേക്ഷിക്കാൻ പറ്റില്ലേ?'), ('A', 'A', 'ഉൽപ്പന്നത്തിലോ സേവനത്തിലോ പുതിയ മാറ്റം ഉണ്ടെങ്കിൽ അപേക്ഷിക്കാം.'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ് മോഡൽ കൃത്യമായി കാണിക്കുക.')],
 'ബിസിനസ് മോഡൽ\nവ്യക്തമായി കാണിക്കണം', topics.CTAS['sui'][0], theme='faq',
 cap_ml='കേവലം ബിസിനസ് തുടങ്ങിയതുകൊണ്ട് മാത്രം DPIIT കിട്ടില്ല. പുതിയ സാങ്കേതികവിദ്യയോ സ്കേലബിൾ ആയ ബിസിനസ് മോഡലോ ഉണ്ടാകണം. നിങ്ങളുടെ അപേക്ഷ നിരസിക്കപ്പെട്ടിട്ടുണ്ടോ?',
 cap_en='DPIIT recognition requires innovation or a scalable business model. Standard conventional businesses are not eligible. Has your startup applied yet?',
 cap_mg='DPIIT recognition kittan innovation allel scalability avashyam aanu. Ningalude business model clear aano?')

duo('ut225', 'tech_founder', 'A', 'office', '3 കാര്യം:\nDPIIT നൽകുന്ന\nപ്രധാന നേട്ടങ്ങൾ', [('A', 'wide', 'രാഹുലേ, DPIIT സ്റ്റാർട്ടപ്പ് അംഗീകാരത്തിന്റെ 3 പ്രധാന കാര്യങ്ങൾ അറിഞ്ഞിരിക്കണം.'), ('V', 'V', 'നേഹ, ഏതൊക്കെയാണ് ആ പ്രധാന കാര്യങ്ങൾ?'), ('A', 'A', 'IP ഇളവുകൾ, സ്വയം സാക്ഷ്യപ്പെടുത്തൽ, സർക്കാർ സ്കീമുകൾ എന്നിവ ലഭിക്കും.'), ('V', 'wide', 'നിങ്ങളുടെ ബിസിനസ് വളർത്താൻ ഇത് ഉപയോഗിക്കൂ.')],
 'നേട്ടങ്ങൾ മനസ്സിലാക്കി\nമുന്നോട്ട് പോകാം', topics.CTAS['sui'][1], theme='tip',
 cap_ml='DPIIT ലഭിച്ചാൽ ഐപി ഫയലിംഗ് ഇളവുകൾ, തൊഴിൽ നിയമങ്ങളിലെ സ്വയം സാക്ഷ്യപ്പെടുത്തൽ, സർക്കാർ സ്കീമുകളിലെ മുൻഗണന എന്നിവ ലഭിക്കും. ഇതിനെക്കുറിച്ച് കൂടുതൽ അറിയണോ?',
 cap_en='Top 3 benefits of DPIIT: IP rebates, self-certification under labor laws, and access to government tenders. Want to know how to apply?',
 cap_mg='DPIIT nalkunna 3 pradhana nettangal: IP ilavukal, self-certification, government schemes. Idheppatri kooduthal ariyanamo?')

