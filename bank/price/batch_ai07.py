# price: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('pzd054', 'service_pricing', 'B', 'office', 'സ്റ്റാഫ് ശമ്പളം കൂട്ടിയപ്പോൾ\nറസ്റ്റോറന്റിലെ വില കൂട്ടി.', [('A', 'wide', 'രാഹുലേ, ശമ്പളവും വാടകയും കൂടിയപ്പോൾ പഴയ വിലയിൽ വിറ്റാൽ നഷ്ടമല്ലേ?'), ('V', 'V', 'നേഹ, ഇനി എങ്ങനെ പുതിയ നിരക്ക് കണ്ടെത്തണം?'), ('A', 'A', 'എല്ലാ ചെലവുകളും കൂട്ടി പുതിയ മാർജിൻ വെച്ച് വില പുതുക്കണം.'), ('V', 'wide', 'ചെലവ് മാറുമ്പോൾ നിരക്ക് കൂട്ടിയില്ലെങ്കിൽ കച്ചവടം പൂട്ടേണ്ടി വരും.')],
 'ചെലവ് കൂടുമ്പോൾ\nവില കൂട്ടണം.', topics.CTAS['price'][1], theme='faq',
 cap_ml='സ്റ്റാഫുകളുടെ ശമ്പളവും മറ്റ് ചെലവുകളും കൂടിയപ്പോൾ ഉൽപ്പന്നങ്ങളുടെ വിലയും പുനഃപരിശോധിക്കേണ്ടി വന്നു. പുതിയ ചെലവുകൾ കൃത്യമായി കണക്കാക്കി എങ്ങനെ വില നിശ്ചയിക്കാം എന്ന് നോക്കാം.',
 cap_en='When staff salaries and other expenses increased, product prices also had to be reviewed. Let us see how to price accurately by calculating new costs.',
 cap_mg='Staff salariyum mattu chelavukalum koodiyappol vilayum parishodിക്കേണ്ടi vannu. Puthiya chelaukal kanakkakki eppadi vila nishchayikkam ennu nokkam.')

duo('pzd055', 'home_seller_price', 'A', 'home', 'വീട്ടിലുണ്ടാക്കുന്ന പലഹാരത്തിന്\nവിലയിടാൻ കണക്കില്ലേ?', [('A', 'wide', 'അരുണേ, സ്വന്തം സമയവും കറന്റ് ബില്ലും കൂട്ടാതെയാണ് പലരും വിലയിടുന്നത്.'), ('V', 'V', 'സ്നേഹേ, സാമഗ്രികൾക്ക് പുറമെ സ്വന്തം സമയത്തിന് എന്ത് വില?'), ('A', 'A', 'ഓരോ ഉൽപ്പന്നത്തിന്റെയും പാക്കിങ് ചെലവും ഡെലിവറി തുകയും കൂട്ടണം.'), ('V', 'wide', 'ശരിയായ കണക്കില്ലെങ്കിൽ കച്ചവടത്തിൽ ലാഭം കിട്ടില്ല.')],
 'ഓരോ ചെലവും\nകണക്കിൽ പെടുത്തൂ.', topics.CTAS['price'][0], theme='new',
 cap_ml='വീട്ടിൽ നിന്ന് പലഹാരങ്ങൾ ഉണ്ടാക്കി വിൽക്കുമ്പോൾ സ്വന്തം സമയവും പാക്കിങ് ചെലവും പലരും കണക്കാക്കാറില്ല. എല്ലാ ചെലവുകളും കൂട്ടി മാത്രം വില നിശ്ചയിക്കുക.',
 cap_en='When making and selling snacks from home, many forget to calculate their own time and packing costs. Always price after adding every expense.',
 cap_mg='Veettil ninnu palaharangal undakki vilkkumbol swantham samayavum packing chelavum kanakkakkarilla. Ella chelaukalum kootti vila nishchayikkuka.')

duo('pzd056', 'new_product_price', 'A', 'library', 'പുതിയ ഉൽപ്പന്നം ഇറക്കിയപ്പോൾ\nമാർജിൻ എത്ര കിട്ടും?', [('A', 'wide', 'അനൂപേ, വിപണിയിലെ വില കണ്ട് മാത്രം പുതിയ ഉൽപ്പന്നത്തിന് വിലയിട്ടു.'), ('V', 'V', 'ഗ്രീഷ്മേ, മത്സര വില മാത്രം നോക്കിയാൽ മതിയോ?'), ('A', 'A', 'മറ്റ് കടക്കാരുടെ വില ഒരു സൂചന മാത്രമാണ്, നമ്മുടെ യഥാർത്ഥ ചെലവല്ല.'), ('V', 'wide', 'സ്വന്തം ചെലവും ആവശ്യമായ ലാഭവും നോക്കിയേ വിലയിടാവൂ.')],
 'മത്സരമല്ല നോക്കേണ്ടത്\nസ്വന്തം ചെലവാണ്.', topics.CTAS['price'][1], theme='crm',
 cap_ml='മാർക്കറ്റിലെ വില കണ്ട് മാത്രം പുതിയ ഉൽപ്പന്നത്തിന് വിലയിടുന്നത് പലപ്പോഴും നഷ്ടത്തിന് കാരണമാകും. സ്വന്തം ഉത്പാദന ചെലവ് കണക്കാക്കി വേണം വില തീരുമാനിക്കാൻ.',
 cap_en='Pricing a new product just by looking at market rates often leads to losses. Decide the price after calculating your own production cost.',
 cap_mg='Marketile vila kandu matram puthiya ulppannathinu vilayidunnu. Swantham utpadana chelavu kanakkakki venam vila thirumanikkan.')

duo('pzt057', 'discount_trap', 'B', 'rooftop', '3 കാര്യം:\nഡിസ്കൗണ്ട് നൽകുമ്പോൾ\nശ്രദ്ധിക്കാൻ.', [('A', 'wide', 'ശ്യാമേ, എല്ലാ ദിവസവും ഡിസ്കൗണ്ട് കൊടുത്താൽ കടയുടെ അവസ്ഥ എന്താകും?'), ('V', 'V', 'ആര്യേ, വില കുറച്ചു വിറ്റാൽ കച്ചവടം കൂടുമെന്ന് തോന്നാമല്ലോ?'), ('A', 'A', 'ഡിസ്കൗണ്ട് നൽകിയാലും ഉൽപ്പന്നത്തിന്റെ യഥാർത്ഥ ചെലവിനേക്കാൾ താഴെ പോകരുത്.'), ('V', 'wide', 'കണക്കില്ലാത്ത ഇളവുകൾ വലിയ നഷ്ടത്തിലേക്ക് നയിക്കും.')],
 'ഡിസ്കൗണ്ടിന് പിന്നാലെ\nപോയാൽ തകർച്ച.', topics.CTAS['price'][0], theme='tip',
 cap_ml='തുടർച്ചയായി ഡിസ്കൗണ്ട് നൽകുന്നത് കച്ചവടത്തെ എങ്ങനെ ബാധിക്കുന്നു? ഇളവുകൾ നൽകുമ്പോൾ പാലിക്കേണ്ട ചില പ്രധാന കാര്യങ്ങൾ അറിയാം.',
 cap_en='How does continuous discounting affect business? Here are some important things to keep in mind while offering discounts.',
 cap_mg='Thudarchayayi discount nalkunnathu kachavadatthe engane badhikkunnu? Ilavukal nalkumbol palikkenda pradhana karyangal ariyam.')

duo('pzd058', 'price_raise', 'B', 'metro', 'വില കൂട്ടാൻ നോക്കുമ്പോൾ\nഉപഭോക്താക്കൾ പോകുമോ?', [('A', 'wide', 'കിരണേ, ചെലവ് കൂടിയതുകൊണ്ട് കടയിലെ എല്ലാ സാധനങ്ങളുടെയും വില കൂട്ടണം.'), ('V', 'V', 'അഞ്ജലീ, പെട്ടെന്ന് വില കൂട്ടിയാൽ ആളുകൾ മാറില്ലേ?'), ('A', 'A', 'നിരക്ക് കൂട്ടുന്നതിന് മുൻപ് കൃത്യമായ കാരണവും സമയവും നൽകണം.'), ('V', 'wide', 'കാര്യങ്ങൾ വ്യക്തമാക്കി മുന്നേറിയാൽ ഉപഭോക്താക്കൾ ഒപ്പം നിൽക്കും.')],
 'കാരണങ്ങൾ പറഞ്ഞ്\nവില പുതുക്കൂ.', topics.CTAS['price'][1], theme='faq',
 cap_ml='ഉൽപ്പന്നങ്ങളുടെ വില കൂട്ടേണ്ടി വരുമ്പോൾ ഉപഭോക്താക്കളെ എങ്ങനെ മുൻകൂട്ടി അറിയിക്കണം? കൃത്യമായ കാരണം ബോധ്യപ്പെടുത്തി വേണം വില വർദ്ധിപ്പിക്കാൻ.',
 cap_en='When product prices need to be increased, how to inform customers in advance? Price should be hiked by making the reason clear.',
 cap_mg='Ulppannangalude vila kootenda varumbol upabhokthakkalukku munkootti ariyikkakkanam. Karanam bodhyappaduthi venam vila vardhippikkan.')

duo('pzd059', 'service_pricing', 'B', 'beach', 'സേവനങ്ങൾ നൽകിയ ശേഷം\nപണം കിട്ടാൻ വൈകുന്നു.', [('A', 'wide', 'നിഖിലേ, ജോലി തീർന്നിട്ടും കൃത്യമായ തുക ചോദിക്കാൻ മടിയാണ്.'), ('V', 'V', 'ദിവ്യേ, എങ്ങനെയാണ് സേവനങ്ങൾക്കായി കൃത്യമായ നിരക്ക് ഈടാക്കേണ്ടത്?'), ('A', 'A', 'മണിക്കൂർ കണക്കാക്കിയോ അതോ ജോലി പൂർണ്ണമായി നോക്കിയോ വിലയിടാം.'), ('V', 'wide', 'ആദ്യം തന്നെ കൃത്യമായ ക്വട്ടേഷൻ നൽകിയാൽ തർക്കങ്ങൾ ഒഴിവാക്കാം.')],
 'തുടക്കത്തിൽ തന്നെ\nനിരക്ക് വ്യക്തമാക്കൂ.', topics.CTAS['price'][0], theme='crm',
 cap_ml='സേവനങ്ങൾ ചെയ്തു നൽകുമ്പോൾ കൃത്യമായ നിരക്ക് മുൻകൂട്ടി പറയാത്തത് പ്രശ്നങ്ങൾക്ക് കാരണമാകും. എങ്ങനെ വില നിശ്ചയിക്കണം എന്ന് നോക്കാം.',
 cap_en='Not stating rates in advance when providing services causes issues. Let us see how to fix prices properly.',
 cap_mg='Sevanangal cheythu nalkumbol thrithiyaya nirakku munkootti parayathathu prashnangalukku karanamaakum. Engane vila nishchayikkam ennu nokkam.')

duo('pzd060', 'new_product_price', 'A', 'classroom', 'പുതിയൊരു ഉൽപ്പന്നം വിപണിയിൽ\nഇറക്കുന്ന സുഹൃത്തിന് ഇത് അയച്ചു\nകൊടുക്കൂ.', [('A', 'wide', 'ആദർശേ, പുതിയ സാധനം ഇറക്കുമ്പോൾ വില എത്രയെന്ന് തീരുമാനിക്കാൻ ബുദ്ധിമുട്ടാണോ?'), ('V', 'V', 'നിമ്മീ, എല്ലാ ചെലവുകളും കൂട്ടി എങ്ങനെ വിലയിടണം എന്ന് അറിയാമോ?'), ('A', 'A', 'ചെലവും മാർജിനും കൃത്യമായി കണക്കാക്കിയാൽ നഷ്ടം ഒഴിവാക്കാം.'), ('V', 'wide', 'ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരം പങ്കുവെക്കൂ.')],
 'ഈ വിവരം കൂട്ടുകാരന്\nഅയച്ചു കൊടുക്കൂ.', topics.CTAS['price'][1], theme='new',
 cap_ml='പുതിയൊരു ഉൽപ്പന്നം വിപണിയിൽ ഇറക്കുന്ന സുഹൃത്തുക്കൾക്ക് ഈ വിവരങ്ങൾ ഉപകാരപ്പെടും. വില നിശ്ചയിക്കുന്നതിനുള്ള അടിസ്ഥാന കണക്കുകൾ അറിയാൻ ഇത് അയച്ചു കൊടുക്കൂ.',
 cap_en='This information will be helpful for friends launching a new product in the market. Send this to know the basic calculations for pricing.',
 cap_mg='Puthiyoru ulppannam marketil irakkunna suhruthukalkku ee vivarangal upakarappadum. Vila nishchayikkunna adisthana kanakkukal ariyandathu ithu ayachu kodukku.')

