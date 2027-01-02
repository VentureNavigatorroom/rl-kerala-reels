# iec: written by a free AI (gemini / gemini-3.5-flash-lite) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics
desk = _h.desk
screen = _h.screen

duo('ied332', 'first_exporter', 'B', 'office', 'ആദ്യം കയറ്റുമതി.\nബാങ്ക് പണം തടഞ്ഞു', [('A', 'wide', 'രാഹുലേ, ആദ്യമായി വിദേശത്തേക്ക് സാധനം അയച്ചപ്പോൾ ബാങ്ക് പണം തടഞ്ഞു.'), ('V', 'V', 'നേഹ, കൈയിൽ ഐഇസി ഇല്ലേ?'), ('A', 'A', 'പാൻ കാർഡുമായി ബന്ധിപ്പിച്ച പത്ത് അക്ക നമ്പർ ഡയറക്ടറേറ്റ് ജനറൽ ഓഫ് ഫോറിൻ ട്രേഡിൽ നിന്ന് എടുക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഐഇസി ഇല്ലാതെ\nകയറ്റുമതി നടക്കില്ല', topics.CTAS['iec'][0], theme='crm',
 cap_ml='കയറ്റുമതി ചെയ്യുമ്പോൾ ഐഇസി നമ്പർ നിർബന്ധമാണ്.',
 cap_en='IEC is mandatory for exports.',
 cap_mg='Export cheyyubol IEC number nirbandamanu.')

duo('ied333', 'importer', 'A', 'home', 'പുതിയ പാന്\u200d കാര്\u200dഡ്.\nപഴയ ഐഇസി മതിയോ?', [('A', 'wide', 'അരുണേ, കമ്പനിയുടെ പാൻ മാറ്റിയിട്ടും പഴയ ഐഇസി തന്നെ ഉപയോഗിച്ചു.'), ('V', 'V', 'സ്നേഹേ, അത് എങ്ങനെ ശരിയാകും?'), ('A', 'A', 'ഒരു പാൻ കാർഡിന് ഒരു ഐഇസി മാത്രമേ ഉണ്ടാകാൻ പാടുള്ളൂ.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഓരോ പാനും\nപുതിയ ഐഇസി', topics.CTAS['iec'][0], theme='faq',
 cap_ml='ഓരോ പാൻ കാർഡിനും പ്രത്യേക ഐഇസി വേണം.',
 cap_en='Each PAN needs its own IEC.',
 cap_mg='Oru PAN cardinum separate IEC venam.')

duo('ied334', 'first_import', 'A', 'rooftop', 'ഐഇസി എടുത്തു.\nചരക്ക് കസ്റ്റംസിൽ കുടുങ്ങി', [('A', 'wide', 'ശ്യാമേ, ഐഇസി എടുത്തു ചൈനയിൽ നിന്ന് സാധനം ഇറക്കുമതി ചെയ്തു, പക്ഷേ കസ്റ്റംസ് തടഞ്ഞു.'), ('V', 'V', 'ആര്യേ, എച്ച്എസ് കോഡ് നോക്കിയോ?'), ('A', 'A', 'ഐഇസി മാത്രമല്ല, ശരിയായ എച്ച്എസ് കോഡും മൊത്തത്തിലുള്ള ചെലവും നോക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഐഇസി മാത്രമല്ല\nകസ്റ്റംസ് ക്ലിയറൻസ് വേണം', topics.CTAS['iec'][0], theme='new',
 cap_ml='ഇറക്കുമതി ചെയ്യുമ്പോൾ പല കാര്യങ്ങളും നോക്കേണ്ടതുണ്ട്.',
 cap_en='Imports need proper customs clearance steps.',
 cap_mg='Import cheyyubol pala karyangalum nokkanam.')

duo('ied335', 'spice_trade', 'B', 'library', 'ഓഗസ്റ്റ് മാസം.\nഐഇസി ഡീആക്റ്റിവേറ്റ്', [('A', 'wide', 'അനൂപേ, ഒരു ഷിപ്പ്മെന്റും ചെയ്യാത്തതുകൊണ്ട് ഐഇസി അപ്ഡേറ്റ് ചെയ്യാൻ മറന്നു.'), ('V', 'V', 'ഗ്രീഷ്മേ, ഇപ്പോൾ എന്ത് ചെയ്യും?'), ('A', 'A', 'ഓപ്\u200cലൈൻ വഴി എല്ലാ വർഷവും ഏപ്രിൽ മുതൽ ജൂൺ വരെയുള്ള സമയത്ത് അപ്ഡേറ്റ് ചെയ്യണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'ഐഇസി ഓരോ വർഷവും\nതീർച്ചയായും അപ്ഡേറ്റ് ചെയ്യുക', topics.CTAS['iec'][0], theme='crm',
 cap_ml='ഐഇസി ഓൺലൈൻ വഴി കൃത്യമായി അപ്ഡേറ്റ് ചെയ്യണം.',
 cap_en='IEC must be updated online every year.',
 cap_mg='IEC online vazhi update cheyyunathu nallathanu.')

duo('ied336', 'handicraft_export', 'A', 'metro', 'വ്യക്തിപരമായ ഇറക്കുമതി.\nഐഇസി വേണോ?', [('A', 'wide', 'കിരണേ, സ്വന്തം ആവശ്യത്തിനായി വിദേശത്തുനിന്ന് സാധനം വരുത്തി, കസ്റ്റംസ് ഐഇസി ചോദിച്ചു.'), ('V', 'V', 'അഞ്ജലീ, വ്യക്തിപരമായ ആവശ്യത്തിനല്ലേ?'), ('A', 'A', 'വ്യക്തിപരമായ ആവശ്യത്തിനുള്ള ഇറക്കുമതിക്ക് ഐഇസി ആവശ്യമില്ല.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'വ്യക്തിപരമായ ആവശ്യത്തിന്\nഐഇസി ആവശ്യമില്ല', topics.CTAS['iec'][0], theme='faq',
 cap_ml='വ്യക്തിപരമായ ആവശ്യത്തിന് ഐഇസി വേണ്ട.',
 cap_en='IEC is not needed for personal use.',
 cap_mg='Personal use-inu IEC avashyamilla.')

duo('ied337', 'service_export', 'A', 'hospital', 'വിദേശ സേവനം.\nഐഇസി എടുത്തില്ല', [('A', 'wide', 'ജോസഫേ, വിദേശത്തുള്ള ക്ലയന്റിന് സേവനം നൽകി ബില്ല് അയച്ചു, പക്ഷേ ഐഇസി ഇല്ലായിരുന്നു.'), ('V', 'V', 'ലക്ഷ്മീ, ആനുകൂല്യങ്ങൾ കിട്ടുമോ?'), ('A', 'A', 'ആനുകൂല്യങ്ങൾക്കായി സേവനം നൽകുന്ന തീയതിക്ക് മുൻപ് തന്നെ ഐഇസി എടുക്കണം.'), ('V', 'wide', 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ? ഇതിന് ഞങ്ങൾ സഹായിക്കാം.')],
 'സേവന കയറ്റുമതിക്കും\nഐഇസി മുൻകൂട്ടി എടുക്കുക', topics.CTAS['iec'][1], theme='crm',
 cap_ml='സേവന കയറ്റുമതിക്ക് മുൻപ് ഐഇസി എടുക്കണം.',
 cap_en='Get IEC before exporting services for benefits.',
 cap_mg='Service export-inu munpu IEC edukkanam.')

screen('ies001', 'importer', 'A', 'ചൈനയിൽ നിന്ന് ഇറക്കുമതി,\nപക്ഷേ കസ്റ്റംസ് ഹോൾഡ്', [({'t': 'notify', 'title': 'Cargo Arrival', 'items': [['Customs', 'Extra Duty', 'Check'], ['Storage', 'Demurrage', 'High']]}, 'ഐഇസി ഉണ്ടെങ്കിലും ഇറക്കുമതിയിൽ പല കടമ്പകളുണ്ട്.'), ({'t': 'sheet', 'title': 'Cost Sheet', 'cols': ['Item', 'Duty', 'Total'], 'rows': [['BCD', '10%', 'Paid'], ['IGST', '18%', 'Due'], ['Surcharge', '10%', 'Extra']], 'mark': 2, 'empty': []}, 'ആടുകൂടി വരുന്ന ഡ്യൂട്ടികളും ചാർജുകളും അറിഞ്ഞിരിക്കണം.'), ({'t': 'docs', 'title': 'Clearance Docs', 'items': ['HS Code', 'Bill of Entry', 'ICEGATE'], 'who': ['Broker', 'Port', 'System'], 'q': 'All checks ready?'}, 'എച്ച്എസ് കോഡും അനുബന്ധ തീരുവകളും മുൻകൂട്ടി നോക്കണം.'), ({'t': 'chat', 'name': 'Port Office', 'msgs': [[1, 'Clearance delayed'], [0, 'Why extra charges?']]}, 'ഇത് നിങ്ങൾ നേരിട്ടിട്ടുണ്ടോ?'), ({'t': 'title', 'text': 'ഇതിന് ഞങ്ങളുടെ\nകയ്യിൽ പരിഹാരമുണ്ട്'}, 'ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്')],
 'വിളിക്കൂ, അല്ലെങ്കിൽ\nവാട്സാപ്പ് ചെയ്യൂ', topics.CTAS['iec'][1], theme='crm',
 cap_ml='ഇറക്കുമതി ചെയ്ത സാധനങ്ങൾ കസ്റ്റംസിൽ കുടുങ്ങിയോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ, അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.',
 cap_en='Imported goods stuck at customs? We have a solution for this. Call or WhatsApp us.',
 cap_mg='ഇറക്കുമതിയിൽ അപ്രതീക്ഷിത തടസ്സങ്ങൾ നേരിട്ടോ? ഇതിന് ഞങ്ങളുടെ കയ്യിൽ പരിഹാരമുണ്ട്. വിളിക്കൂ, അല്ലെങ്കിൽ വാട്സാപ്പ് ചെയ്യൂ.')

