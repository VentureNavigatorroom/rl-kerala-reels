# fssai: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk

duo('fsd135', 'cloud_kitchen', 'A', 'office', 'രണ്ട് കിച്ചൺ ഉണ്ടെങ്കിൽ\nഒരു FSSAI മതിയോ?', [('A', 'wide', 'രാഹുലേ, രണ്ടാമതൊരു കിച്ചൺ കൂടി തുറന്നു.'), ('V', 'V', 'നേഹ, പഴയ ലൈസൻസ് മതിയോ പുതിയതിന്?'), ('A', 'A', 'ഓരോ പ്രിമിസിസിനും വേണം ലൈസൻസ്.'), ('V', 'wide', 'വ്യത്യസ്ത യൂണിറ്റുകൾക്ക് ഒരെണ്ണം പോരാ.')],
 'ഓരോ യൂണിറ്റിനും വേണം\nസ്വന്തം ലൈസൻസ്.', topics.CTAS['fssai'][1], theme='faq',
 cap_ml='രണ്ട് സ്ഥലത്ത് യൂണിറ്റ് ഉണ്ടെങ്കിൽ FSSAI ലൈസൻസ് എങ്ങനെ എടുക്കണം? പുതിയ കിച്ചണിനായി FoSCoS പോർട്ടലിൽ അപേക്ഷിക്കുക. നിങ്ങളുടെ സംശയങ്ങൾ കമന്റ് ചെയ്യൂ.',
 cap_en='Running multiple kitchens? Each premises needs its own FSSAI registration or licence on FoSCoS. Drop your questions below.',
 cap_mg='Randu sthalathu unit undel FSSAI license engane edukkanam? Puthiya kitchen-ayi FoSCoS portalil application kodukkuka. Ningalude doubt comment cheyyoo.')

duo('fsd136', 'spice_exporter', 'B', 'rooftop', 'ലൈസൻസ് പുതുക്കൽ\nഇനി എപ്പോൾ?', [('A', 'wide', 'ശ്യാമേ, ഏപ്രിൽ ഒന്നിന് ശേഷമുള്ള ലൈസൻസുകൾ നോക്കൂ.'), ('V', 'V', 'ആര്യേ, ഇവയ്ക്ക് കാലാവധി തീരുന്നുണ്ടോ?'), ('A', 'A', 'ഇല്ല, ഇവയ്ക്ക് സ്ഥിരമായ കാലാവധിയാണ്.'), ('V', 'wide', 'റദ്ദാക്കുന്നത് വരെ ഇത് തുടരും.')],
 'പുതിയ ലൈസൻസുകൾക്ക്\nകാലാവധി ബാധകമല്ല.', topics.CTAS['fssai'][1], theme='new',
 cap_ml='ഏപ്രിൽ ഒന്നിന് ശേഷം എടുത്ത FSSAI ലൈസൻസിന് പുതുക്കൽ ആവശ്യമില്ല. സ്ഥിരമായ കാലാവധിയാണ് അവയ്ക്ക് ഉള്ളത്. വിശദമായി അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Licences issued after April 1 have perpetual validity with no renewal needed. Comment FOOD to know more.',
 cap_mg='April 1-nu sesham edutha FSSAI license-inu renewal thevakathilla. Sthiramaya kalavadhiyanu. Ariy1an FOOD enn comment cheyyoo.')

duo('fsd137', 'spice_exporter', 'B', 'metro', 'വാർഷിക റിട്ടേൺ\nആരെല്ലാം നൽകണം?', [('A', 'wide', 'കിരണേ, എല്ലാ കടക്കാരും റിട്ടേൺ നൽകേണ്ടതുണ്ടോ?'), ('V', 'V', 'അഞ്ജലീ, ചില്ലറ വിൽപ്പനക്കാർ ഫയൽ ചെയ്യണോ?'), ('A', 'A', 'നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരും മാത്രം.'), ('V', 'wide', 'മെയ് മുപ്പത്തിനകമാണ് അവസാന തീയതി.')],
 'ഫോം ഡി വൺ\nകൃത്യസമയത്ത് ഫയൽ ചെയ്യുക.', topics.CTAS['fssai'][1], theme='crm',
 cap_ml='ആരെല്ലാമാണ് FSSAI വാർഷിക റിട്ടേൺ നൽകേണ്ടത്? ലൈസൻസുള്ള നിർമ്മാതാക്കളും ഇറക്കുമതിക്കാരുമാണ് ഇത് നൽകേണ്ടത്. അറിയാൻ FOOD എന്ന് കമന്റ് ചെയ്യൂ.',
 cap_en='Who needs to file the FSSAI annual return Form D-1? Licensed manufacturers and importers. Comment FOOD.',
 cap_mg='Arellamanu FSSAI annual return nalkendathu? Licensed manufacturersum importersum ithu nalkanam. Ariyan FOOD enn comment cheyyoo.')

