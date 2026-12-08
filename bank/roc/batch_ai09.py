# roc: written by a free AI (gemini / gemini-3-flash-preview) via factory/ai_writer.py. Same rules as ops/scheduled_tasks/refill.md.
import importlib.util, os
_s = importlib.util.spec_from_file_location("h", os.path.join(os.path.dirname(__file__), "..", "_topic_helpers.py")); _h = importlib.util.module_from_spec(_s); _s.loader.exec_module(_h)
duo, toon, chat, lst, car, tip, quiz, contact, S, C, T, topics = _h.duo, _h.toon, _h.chat, _h.lst, _h.car, _h.tip, _h.quiz, _h.contact, _h.S, _h.C, _h.T, _h.topics

duo('rcd070', 'nri_director', 'B', 'home', 'ഗൾഫിലുള്ള ഡയറക്ടർമാർ ശ്രദ്ധിക്കാൻ\nഈ ഡേറ്റ് മറക്കരുത്', [('A', 'wide', 'അരുണേ, നാട്ടിലെ കമ്പനിയിൽ ഞാൻ ഡയറക്ടറാണ്. സെപ്റ്റംബറിൽ എന്തോ ചെയ്യാനുണ്ടോ?'), ('V', 'V', 'സ്നേഹേ, സെപ്റ്റംബർ 30-ന് മുമ്പ് DIR-3 KYC ചെയ്യണം.'), ('A', 'A', 'ഞാൻ നാട്ടിലില്ലാത്തത് കൊണ്ട് അത് മാറ്റിവെക്കാൻ പറ്റുമോ?'), ('V', 'wide', 'പറ്റില്ല. എല്ലാ ഡയറക്ടർമാരും എല്ലാ വർഷവും ഇത് ചെയ്യണം.')],
 'DIR-3 KYC സെപ്റ്റംബർ 30.\nഎല്ലാ ഡയറക്ടർമാരും ചെയ്യണം.', topics.CTAS['roc'][0], theme='crm',
 cap_ml='നാട്ടിലെ കമ്പനിയിൽ ഡയറക്ടറായ പ്രവാസികൾ സെപ്റ്റംബർ 30-ന് മുമ്പ് KYC പൂർത്തിയാക്കണം. ഇത് ചെയ്തില്ലെങ്കിൽ ഡയറക്ടർ ഐഡി ഡിസേബിൾ ആകും.',
 cap_en='NRI directors must complete their DIR-3 KYC by 30 September every year. Failure to do so will result in the disqualification of the DIN.',
 cap_mg='Nattile companyil director aaya pravasikal September 30nu munpu KYC cheyyanam. Ithu vaikiyal DIN disable aakan sadhyathayundu.')

duo('rcd072', 'llp_owner', 'A', 'classroom', 'LLP ഉള്ളവർ ഈ രണ്ട്\nഫോമുകൾ ശ്രദ്ധിക്കുക', [('A', 'wide', 'ആദർശേ, എന്റെ LLP-ക്ക് ഇൻകം ടാക്സ് ഫയൽ ചെയ്തു. ഇനി വേറെ ഒന്നും വേണ്ടല്ലോ?'), ('V', 'V', 'നിമ്മീ, പോരാ. ഫോം 11-ഉം ഫോം 8-ഉം ഫയൽ ചെയ്യാനുണ്ട്.'), ('A', 'A', 'ഇത് എപ്പോഴാണ് ചെയ്യേണ്ടത്?'), ('V', 'wide', 'ഫോം 11 മെയ് മാസത്തിലും ഫോം 8 ഒക്ടോബറിലും ചെയ്യണം.')],
 'LLP ഫോം 11 മെയ് 30.\nഫോം 8 ഒക്ടോബർ 30.', topics.CTAS['roc'][1], theme='new',
 cap_ml='LLP ഉടമകൾ പ്രധാനമായും രണ്ട് ഫോമുകളാണ് ഫയൽ ചെയ്യേണ്ടത്. മെയ് 30-ന് മുമ്പ് ഫോം 11-ഉം ഒക്ടോബർ 30-ന് മുമ്പ് ഫോം 8-ഉം സമർപ്പിക്കണം.',
 cap_en='LLP owners must file Form 11 by 30 May and Form 8 by 30 October. These are annual requirements separate from income tax filings.',
 cap_mg='LLP udamakal Form 11 May 30-num Form 8 October 30-num munpu file cheyyanam. Ithu Income Tax filing pole thanne pradhanamanu.')

duo('rcd073', 'new_company_roc', 'A', 'rooftop', 'കമ്പനി തുടങ്ങാൻ നിൽക്കുന്ന\nകൂട്ടുകാരന് ഇത് അയച്ചു കൊടുക്കൂ', [('A', 'wide', 'ശ്യാമേ, പുതിയ പ്രൈവറ്റ് ലിമിറ്റഡ് കമ്പനി തുടങ്ങി. ഇനി എന്തൊക്കെ ശ്രദ്ധിക്കണം?'), ('V', 'V', 'ആര്യേ, 180 ദിവസത്തിനുള്ളിൽ INC-20A ഫയൽ ചെയ്യണം.'), ('A', 'A', 'അതെന്തിനാണ്? ബിസിനസ് തുടങ്ങാൻ അനുവാദം കിട്ടാനാണോ?'), ('V', 'wide', 'അതെ. ബിസിനസ് തുടങ്ങുന്നതിന് മുമ്പ് ഈ ഫോം നിർബന്ധമാണ്.')],
 'INC-20A 180 ദിവസത്തിനുള്ളിൽ.\nഇത് നിന്റെ ആ കൂട്ടുകാരന് അയക്കൂ.', topics.CTAS['roc'][0], theme='crm',
 cap_ml='പുതിയ കമ്പനി തുടങ്ങിയവർ 180 ദിവസത്തിനുള്ളിൽ ബിസിനസ് തുടങ്ങുന്നതിനുള്ള അനുമതിക്കായി INC-20A ഫയൽ ചെയ്യണം. ഇത് പുതിയ ബിസിനസ് തുടങ്ങുന്ന സുഹൃത്തിന് അയച്ചു കൊടുക്കൂ.',
 cap_en='New companies must file INC-20A within 180 days of incorporation to commence business. Send this to a friend who is starting a company.',
 cap_mg='Puthiya company thudangiyavar 180 divasathinulla il INC-20A file cheyyanam. Ithu puthiya business thudangunna suhruthinu ayachu kodukkoo.')

duo('rct074', 'late_filer', 'B', 'gym', '3 കാര്യം: 3 വർഷം\nഫയലിംഗ് ചെയ്തില്ലെങ്കിൽ', [('A', 'wide', 'ജസ്റ്റിനേ, നമ്മുടെ കമ്പനി 3 വർഷമായി ഫയലിംഗ് ഒന്നും ചെയ്തിട്ടില്ല.'), ('V', 'V', 'റിയാ, അത് വലിയ കുഴപ്പമാണ്. കമ്പനി അപ്പോൾ തന്നെ സ്ട്രൈക്ക് ഓഫ് ചെയ്യും.'), ('A', 'A', 'ഡയറക്ടർമാർക്ക് എന്തെങ്കിലും പ്രശ്നം വരുമോ?'), ('V', 'wide', 'അഞ്ച് വർഷത്തേക്ക് ഡയറക്ടർ സ്ഥാനത്ത് നിന്ന് ഡിസ്ക്വാളിഫൈ ചെയ്യപ്പെടും.')],
 '3 വർഷം ഫയലിംഗ് ഇല്ലെങ്കിൽ\n5 വർഷം വിലക്ക് വരും.', topics.CTAS['roc'][1], theme='tip',
 cap_ml='തുടർച്ചയായി 3 വർഷം ഫയലിംഗ് ചെയ്തില്ലെങ്കിൽ കമ്പനി അടച്ചുപൂട്ടാൻ സർക്കാർ ഉത്തരവിടും. കൂടാതെ ഡയറക്ടർമാരെ 5 വർഷത്തേക്ക് അയോഗ്യരാക്കുകയും ചെയ്യും.',
 cap_en='Continuous non-filing for 3 years leads to the company being struck off. Directors can also be disqualified for 5 years from holding any directorship.',
 cap_mg='Thudarchayayi 3 varsham filing cheythillenkil company strike off aakum. Director-mare 5 varshathekku disqualify cheyyukayum cheyyum.')

